#!/usr/bin/env python3
"""LLM data extraction (Stream A codebook) through Claude Code print mode.

Same call setup as run_llm_fulltext.py and run_llm_screen.py (helpers imported from them
unchanged): one `claude -p` call per paper, each a new session in a new empty temporary
folder, no tools, no MCP servers, safe mode. The user message is the prompt's USER template
with the title, year and the per-page text from ft_extract_text.py.

The answer is checked against the allowed values of the codebook, which are held in the
table ALLOWED below (never taken from the model). An invalid answer is retried once and
then stored with "valid": false and the list of problems. Every quote is checked against
the page it cites; the check is recorded only. Standard library only.

Example (from the project root):
    python code/screening/run_llm_extract.py \
        --input code/data/extraction/stream-a-v1.extract-pilot.input.csv \
        --text-dir code/data/fulltext/text \
        --prompt code/prompts/extract-A-v1.md \
        --model claude-opus-5-5 --run 1 \
        --out code/data/extraction/llm/stream-a-v1.extract-pilot.extract-A-v1.run1.jsonl
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from run_llm_fulltext import load_input, load_prompt, normalize, split_pages
from run_llm_screen import (CONTEXT_ADDITIONS, build_args, call_claude, claude_version, done_ids,
                            loggable_args, strip_fence)

# Allowed values per field, in the codebook's listed order (extract-A-v1.md, copied from
# docs/extraction_codebook_stream_a.md §3.2-3.6). "unclear" is allowed for every coded
# field as a sole value (general coding rule), except n_primary and objectives_depth.
ALLOWED: dict[str, tuple[str, ...]] = {
    "review_type": ("systematic", "scoping-mapping", "bibliometric", "narrative", "tutorial-overview"),
    "method_transparency": ("none", "partial", "full"),
    "n_primary": (),  # integer or "not reported", checked separately
    "scope": ("smart-meter", "consumer-side", "smart-grid"),
    "sec_priv_separation": ("mixed", "separated", "privacy-only"),
    "privacy_definition": ("none", "cited", "own"),
    "analytical_perspective": ("system-security", "cryptographic", "data-centric", "ml-centric", "non-technical"),
    "temporal_resolution": ("not addressed", "mentioned", "differentiated"),
    "attack_surfaces": ("data", "aggregate", "model", "none"),
    # nilm-activity: recorded with the objectives (codebook §3.4); placed after the six canonical labels.
    "objectives_covered": ("re-identification-linkage", "attribute-inference", "property-inference",
                           "membership-participation", "reconstruction-inversion", "representation-leakage",
                           "nilm-activity", "none"),
    "objectives_depth": (),  # checked against objectives_covered
    "threat_model": ("none", "informal", "explicit"),
    "privacy_subject": ("individual-household", "group-collective", "not stated"),
    "empirical_evidence": ("none", "reported", "compared"),
    "evidence_critique": ("none", "some", "systematic"),
    "generalizability": ("not addressed", "mentioned", "analysed"),
    "defense_coverage": ("none", "listed", "mapped"),
    "defense_classes": ("differential-privacy", "aggregation-secure-computation", "federated-learning",
                        "synthetic-data", "obfuscation-load-shaping", "encryption", "anonymization",
                        "policy-regulatory", "none"),
    "defense_validation": ("not addressed", "mentioned", "analysed"),
    "utility_tradeoff": ("not addressed", "generic", "use-case"),
    "grid_applications": ("billing", "grid-operation", "demand-response-flexibility", "value-added-services",
                          "planning", "none"),
}
FIELDS = tuple(ALLOWED)
MULTI = ("analytical_perspective", "attack_surfaces", "objectives_covered", "privacy_subject",
         "defense_classes", "grid_applications")
FREE_ORDER = {"analytical_perspective"}
UNCLEAR = "unclear"
# Silent values: no quote expected (prompt "How to code"); "not stated" is privacy_subject's silent value.
SILENT = {"none", "not addressed", "not reported", "not stated", ""}
# Values that must stand alone in a multi-value field.
EXCLUSIVE = {"none", "not stated", UNCLEAR}
DEPTHS = ("mentioned", "reviewed")
CONFIDENCE = {"high", "medium", "low"}
VALID_FLAGS = {"text_incomplete", "columns_interleaved"}


def split_multi(value: str) -> list[str]:
    return [v.strip() for v in value.split(";") if v.strip()]


def parse_depth(value: str) -> tuple[list[tuple[str, str]], list[str]]:
    """'a:reviewed; b:mentioned' -> ([(a, reviewed), (b, mentioned)], problems)."""
    pairs, problems = [], []
    for item in split_multi(value):
        obj, sep, depth = item.partition(":")
        if not sep:
            problems.append(f"objectives_depth item {item!r} has no ':'")
            continue
        pairs.append((obj.strip(), depth.strip()))
    return pairs, problems


def is_int(v) -> bool:
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return v >= 0
    return isinstance(v, str) and re.fullmatch(r"\d+", v.strip()) is not None


def check_page(field: str, page, problems: list[str], where: str = "") -> None:
    if page is not None and (not isinstance(page, int) or isinstance(page, bool)):
        problems.append(f"{field}{where} page {page!r}")


def validate(obj: dict) -> list[str]:
    """Return the list of problems of a parsed answer (empty when valid)."""
    problems: list[str] = []
    fields = obj.get("fields")
    if not isinstance(fields, dict):
        return ["fields is not an object"]
    missing = [f for f in FIELDS if f not in fields]
    extra = [f for f in fields if f not in ALLOWED]
    if missing:
        problems.append(f"missing fields {missing}")
    if extra:
        problems.append(f"unknown fields {extra}")

    for name in FIELDS:
        rec = fields.get(name)
        if name not in fields:
            continue
        if not isinstance(rec, dict):
            problems.append(f"{name} is not an object")
            continue
        value = rec.get("value")
        if rec.get("confidence") not in CONFIDENCE:
            problems.append(f"{name} confidence {rec.get('confidence')!r}")
        if not isinstance(rec.get("basis"), str):
            problems.append(f"{name} basis is not a string")

        if name in MULTI:
            support = rec.get("support")
            if not isinstance(support, list) or not all(isinstance(s, dict) for s in support):
                problems.append(f"{name} support is not a list of objects")
                support = None
            else:
                for i, s in enumerate(support):
                    if not isinstance(s.get("quote"), str):
                        problems.append(f"{name} support[{i}] quote is not a string")
                    check_page(name, s.get("page"), problems, f" support[{i}]")
            if not isinstance(value, str) or not split_multi(value):
                problems.append(f"{name} value {value!r}")
                continue
            vals = split_multi(value)
            allowed = ALLOWED[name] + (UNCLEAR,)
            bad = [v for v in vals if v not in allowed]
            if bad:
                problems.append(f"{name} has invalid values {bad}")
                continue
            if len(set(vals)) != len(vals):
                problems.append(f"{name} has repeated values {vals}")
            if len(vals) > 1 and any(v in EXCLUSIVE for v in vals):
                problems.append(f"{name} combines {[v for v in vals if v in EXCLUSIVE]} with other values")
            if name not in FREE_ORDER:
                order = [ALLOWED[name].index(v) for v in vals if v in ALLOWED[name]]
                if order != sorted(order):
                    problems.append(f"{name} values not in listed order: {value!r}")
            if support is not None:
                sup_vals = [s.get("value") for s in support]
                lacking = [v for v in vals if v not in SILENT and v not in sup_vals]
                if lacking:
                    problems.append(f"{name} support lacks values {lacking}")
                foreign = [v for v in sup_vals if v not in vals]
                if foreign:
                    problems.append(f"{name} support has values not in value {foreign}")
            continue

        if not isinstance(rec.get("quote"), str):
            problems.append(f"{name} quote is not a string")
        check_page(name, rec.get("page"), problems)
        if name == "n_primary":
            if not (is_int(value) or value == "not reported"):
                problems.append(f"n_primary value {value!r} is neither an integer nor 'not reported'")
        elif name == "objectives_depth":
            pass  # checked below, against objectives_covered
        elif value not in ALLOWED[name] + (UNCLEAR,):
            problems.append(f"{name} value {value!r}")

    problems += validate_depth(fields)

    gaps = obj.get("stated_gaps")
    if not isinstance(gaps, list) or not all(isinstance(g, dict) and isinstance(g.get("gap"), str) for g in gaps):
        problems.append("stated_gaps is not a list of {gap, page}")
    flags = obj.get("flags")
    if not isinstance(flags, list):
        problems.append("flags is not a list")
    elif any(f not in VALID_FLAGS for f in flags):
        problems.append(f"flags has invalid values {[f for f in flags if f not in VALID_FLAGS]}")
    if not isinstance(obj.get("note"), str):
        problems.append("note is not a string")
    return problems


def validate_depth(fields: dict) -> list[str]:
    cov_rec, dep_rec = fields.get("objectives_covered"), fields.get("objectives_depth")
    if not isinstance(cov_rec, dict) or not isinstance(dep_rec, dict):
        return []
    cov, dep = cov_rec.get("value"), dep_rec.get("value")
    if not isinstance(dep, str):
        return [f"objectives_depth value {dep!r} is not a string"]
    if not isinstance(cov, str):
        return []
    covered = split_multi(cov)
    if covered == ["none"]:
        return [] if dep.strip() == "" else [f"objectives_depth {dep!r} not empty while objectives_covered is none"]
    if covered == [UNCLEAR]:
        return [] if dep.strip() in ("", UNCLEAR) else [f"objectives_depth {dep!r} while objectives_covered is unclear"]
    pairs, problems = parse_depth(dep)
    names = [o for o, _ in pairs]
    bad_depth = [f"{o}:{d}" for o, d in pairs if d not in DEPTHS]
    if bad_depth:
        problems.append(f"objectives_depth has invalid depths {bad_depth}")
    if len(set(names)) != len(names):
        problems.append(f"objectives_depth repeats objectives {names}")
    if set(names) != set(covered):
        problems.append(f"objectives_depth names {sorted(set(names))} but objectives_covered is {sorted(set(covered))}")
    return problems


def find_quote(quote: str, page, norm_pages: dict[int, str]) -> tuple[str, list[int]]:
    """Return (status, pages where the normalised quote occurs)."""
    q = normalize(quote or "")
    if not q:
        return "empty", []
    found = [n for n, t in sorted(norm_pages.items()) if q in t]
    if page in found:
        return "on_page", found
    if found:
        return "other_page", found
    return "not_found", []


def _entry(value, quote, page, norm_pages) -> dict:
    status, found = find_quote(quote if isinstance(quote, str) else "", page, norm_pages)
    positive = isinstance(value, (str, int)) and str(value).strip() not in SILENT
    if status == "empty" and positive:
        status = "missing_quote"
    entry = {"value": value, "page": page, "status": status,
             "quote_words": len(quote.split()) if isinstance(quote, str) else 0}
    if status == "other_page":
        entry["found_pages"] = found
    return entry


def check_quotes(parsed: dict, pages: dict[int, str]) -> dict[str, list[dict]]:
    """Per field a list of quote checks: one entry for a single-value field, one per support
    entry for a multi-value field, plus a missing_quote entry for each positive value that has
    no support entry."""
    norm_pages = {n: normalize(t) for n, t in pages.items()}
    out: dict[str, list[dict]] = {}
    for name in FIELDS:
        rec = (parsed.get("fields") or {}).get(name)
        if not isinstance(rec, dict):
            continue
        value = rec.get("value")
        if name in MULTI:
            support = rec.get("support") if isinstance(rec.get("support"), list) else []
            entries = [_entry(s.get("value"), s.get("quote"), s.get("page"), norm_pages)
                       for s in support if isinstance(s, dict)]
            supported = {s.get("value") for s in support if isinstance(s, dict)}
            for v in split_multi(value) if isinstance(value, str) else []:
                if v not in SILENT and v not in supported:
                    entries.append({"value": v, "page": None, "status": "missing_quote", "quote_words": 0})
            out[name] = entries
        else:
            out[name] = [_entry(value, rec.get("quote"), rec.get("page"), norm_pages)]
    return out


def parse_answer(text: str) -> tuple[dict | None, list[str]]:
    try:
        obj = json.loads(strip_fence(text))
    except json.JSONDecodeError as e:
        return None, [f"invalid JSON: {e}"]
    if not isinstance(obj, dict):
        return None, ["answer is not a JSON object"]
    return obj, validate(obj)


def extract_one(args: list[str], message: str) -> dict:
    """One attempt: call, extract answer text, parse and validate."""
    cli, err = call_claude(args, message)
    raw = cli.get("result") if isinstance(cli, dict) else None
    parsed, problems = None, []
    if err is None:
        parsed, problems = parse_answer(raw if isinstance(raw, str) else "")
    else:
        problems = [err]
    usage = {k: v for k, v in cli.items() if k != "result"} if isinstance(cli, dict) else None
    model_reported = sorted((cli or {}).get("modelUsage", {}) or {}) if isinstance(cli, dict) else []
    return {"raw_text": raw, "parsed": parsed, "problems": problems, "cli_error": err,
            "usage": usage, "model_reported": model_reported}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--input", type=Path, required=True, help="CSV with n, record_id, title, year, filename")
    ap.add_argument("--text-dir", type=Path, required=True)
    ap.add_argument("--prompt", type=Path, required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--run", type=int, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--limit", type=int, help="extract only the first N papers (smoke tests)")
    a = ap.parse_args(argv)

    claude = shutil.which("claude")
    if not claude:
        sys.exit("claude executable not found on PATH")
    system, template, prompt_sha = load_prompt(a.prompt)
    prompt_version = a.prompt.stem
    rows = load_input(a.input)[: a.limit] if a.limit else load_input(a.input)
    missing = [r["filename"] for r in rows if not (a.text_dir / f"{Path(r['filename']).stem}.txt").exists()]
    if missing:
        sys.exit(f"text files missing for: {missing}")

    args = build_args(claude, a.model, system)
    version = claude_version(claude)
    skip = done_ids(a.out)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    todo = [r for r in rows if r["record_id"] not in skip]
    print(f"run {a.run}: {len(todo)} to extract, {len(rows) - len(todo)} already in {a.out}", flush=True)

    with a.out.open("a", encoding="utf-8", newline="\n") as fh:
        for k, row in enumerate(todo, 1):
            text_file = a.text_dir / f"{Path(row['filename']).stem}.txt"
            data = text_file.read_bytes()
            fulltext = data.decode("utf-8")
            pages = split_pages(fulltext)
            message = (template.replace("{title}", row["title"].strip())
                       .replace("{year}", row["year"].strip())
                       .replace("{fulltext}", fulltext))
            res = extract_one(args, message)
            retried = bool(res["problems"])
            first_problems = res["problems"]
            if retried:
                res = extract_one(args, message)
            valid = not res["problems"]
            line = {
                "n": int(row["n"]),
                "record_id": row["record_id"],
                "run": a.run,
                "prompt_version": prompt_version,
                "prompt_sha256": prompt_sha,
                "model_requested": a.model,
                "model_reported": res["model_reported"],
                "claude_code_version": version,
                "cli_args": loggable_args(args),
                "context_additions": CONTEXT_ADDITIONS,
                "extracted_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                "status": "error" if res["cli_error"] or res["parsed"] is None else "ok",
                "valid": valid,
                "problems": res["problems"],
                "raw_text": res["raw_text"],
                "parsed": res["parsed"],
                "retried": retried,
                "first_attempt_problems": first_problems,
                "usage": res["usage"],
                "text_file": text_file.as_posix(),
                "text_sha256": hashlib.sha256(data).hexdigest(),
                "pages_used": f"{min(pages)}-{max(pages)}" if pages else "",
                "quote_checks": check_quotes(res["parsed"], pages) if isinstance(res["parsed"], dict) else None,
            }
            fh.write(json.dumps(line, ensure_ascii=False) + "\n")
            fh.flush()
            state = "valid" if valid else f"INVALID ({len(res['problems'])} problems)"
            print(f"[{k}/{len(todo)}] {row['record_id']}: {state}{' (retried)' if retried else ''}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
