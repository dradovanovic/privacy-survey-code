"""Validation and quote check of screening/run_llm_extract.py (no model call; invented data)."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "screening"))
import run_llm_extract as rx  # noqa: E402

PAGES = {
    1: "Smart meters reveal daily habits.\nWe searched IEEE Xplore and Scopus for 2010-2020.",
    2: "Load profiles allow attribute infer-\nence of occupancy. Differential privacy adds noise.",
    3: "An adversary with access to aggregates may re‑identify households. The ﬁnal set had 42 papers.",
}


def _single(value, quote="", page=None):
    return {"value": value, "quote": quote, "page": page, "basis": "b", "confidence": "high"}


def _multi(value, support):
    return {"value": value, "support": [{"value": v, "quote": q, "page": p} for v, q, p in support],
            "basis": "b", "confidence": "medium"}


def answer():
    f = {name: _single("none") for name in rx.FIELDS if name not in rx.MULTI}
    f.update({
        "review_type": _single("systematic", "We searched IEEE Xplore and Scopus", 1),
        "method_transparency": _single("partial", "We searched IEEE Xplore and Scopus for 2010-2020.", 1),
        "n_primary": _single("42", "The final set had 42 papers.", 3),
        "scope": _single("smart-meter", "Smart meters reveal daily habits.", 1),
        "sec_priv_separation": _single("privacy-only", "Smart meters reveal daily habits.", 1),
        "temporal_resolution": _single("not addressed"),
        "objectives_depth": _single("attribute-inference:reviewed", "attribute inference of occupancy", 2),
        "generalizability": _single("not addressed"),
        "defense_validation": _single("not addressed"),
        "utility_tradeoff": _single("not addressed"),
        "analytical_perspective": _multi("data-centric;cryptographic", [
            ("data-centric", "Load profiles allow attribute inference", 2),
            ("cryptographic", "Differential privacy adds noise.", 2)]),
        "attack_surfaces": _multi("data;aggregate", [
            ("data", "Smart meters reveal daily habits.", 1),
            ("aggregate", "access to aggregates", 3)]),
        "objectives_covered": _multi("attribute-inference", [("attribute-inference", "of occupancy", 2)]),
        "privacy_subject": _multi("individual-household", [("individual-household", "households", 3)]),
        "defense_classes": _multi("differential-privacy", [("differential-privacy", "Differential privacy", 2)]),
        "grid_applications": _multi("none", []),
    })
    return {"fields": f, "stated_gaps": [{"gap": "g", "page": 3}], "flags": [], "note": ""}


def test_valid_answer_has_no_problems():
    assert len(rx.FIELDS) == 21
    assert rx.validate(answer()) == []
    obj, problems = rx.parse_answer("```json\n" + json.dumps(answer()) + "\n```")
    assert obj is not None and problems == []


def test_invalid_json():
    obj, problems = rx.parse_answer("not json")
    assert obj is None and problems[0].startswith("invalid JSON")


def test_missing_and_unknown_field():
    a = answer()
    del a["fields"]["scope"]
    a["fields"]["extra"] = _single("x")
    p = rx.validate(a)
    assert any("missing fields ['scope']" in x for x in p)
    assert any("unknown fields ['extra']" in x for x in p)


@pytest.mark.parametrize("field,value", [
    ("review_type", "systematic-review"),
    ("temporal_resolution", "none"),          # silent value of another field
    ("threat_model", "Informal"),
])
def test_value_not_allowed(field, value):
    a = answer()
    a["fields"][field]["value"] = value
    assert any(field in x for x in rx.validate(a))


def test_unclear_allowed_as_single_value():
    a = answer()
    a["fields"]["threat_model"]["value"] = "unclear"
    assert rx.validate(a) == []


def test_multi_value_order():
    a = answer()
    a["fields"]["attack_surfaces"]["value"] = "aggregate;data"
    assert any("not in listed order" in x for x in rx.validate(a))
    # analytical_perspective is free in order (dominant first)
    a = answer()
    a["fields"]["analytical_perspective"]["value"] = "cryptographic; data-centric"
    assert rx.validate(a) == []


def test_multi_value_invalid_repeated_and_exclusive():
    a = answer()
    a["fields"]["defense_classes"]["value"] = "differential-privacy;homomorphic"
    assert any("invalid values ['homomorphic']" in x for x in rx.validate(a))
    a = answer()
    a["fields"]["attack_surfaces"]["value"] = "data;data;aggregate"
    assert any("repeated" in x for x in rx.validate(a))
    a = answer()
    a["fields"]["grid_applications"]["value"] = "billing;none"
    a["fields"]["grid_applications"]["support"] = [{"value": "billing", "quote": "q", "page": 1}]
    assert any("combines" in x for x in rx.validate(a))


def test_support_must_match_values():
    a = answer()
    a["fields"]["attack_surfaces"]["support"].pop()
    assert any("support lacks values ['aggregate']" in x for x in rx.validate(a))
    a = answer()
    a["fields"]["defense_classes"]["support"].append({"value": "encryption", "quote": "q", "page": 1})
    assert any("not in value ['encryption']" in x for x in rx.validate(a))


@pytest.mark.parametrize("value,ok", [("42", True), (42, True), ("not reported", True),
                                      ("about 40", False), ("none", False), (-1, False), (True, False)])
def test_n_primary(value, ok):
    a = answer()
    a["fields"]["n_primary"]["value"] = value
    assert (rx.validate(a) == []) is ok


def test_objectives_depth():
    a = answer()
    a["fields"]["objectives_depth"]["value"] = "attribute-inference:deep"
    assert any("invalid depths" in x for x in rx.validate(a))
    a = answer()
    a["fields"]["objectives_depth"]["value"] = "attribute-inference:reviewed; property-inference:mentioned"
    assert any("objectives_depth names" in x for x in rx.validate(a))
    a = answer()
    a["fields"]["objectives_depth"]["value"] = ""
    assert any("objectives_depth names" in x for x in rx.validate(a))
    # none -> empty depth required
    a = answer()
    a["fields"]["objectives_covered"] = _multi("none", [])
    a["fields"]["objectives_depth"] = _single("")
    assert rx.validate(a) == []
    a["fields"]["objectives_depth"] = _single("attribute-inference:mentioned", "x", 1)
    assert any("not empty" in x for x in rx.validate(a))
    # two objectives incl. nilm-activity, any order in the depth string
    a = answer()
    a["fields"]["objectives_covered"] = _multi("attribute-inference;nilm-activity", [
        ("attribute-inference", "q", 2), ("nilm-activity", "q", 2)])
    a["fields"]["objectives_depth"]["value"] = "nilm-activity:mentioned; attribute-inference:reviewed"
    assert rx.validate(a) == []


def test_flags_and_structure():
    a = answer()
    a["flags"] = ["nilm_only"]
    assert any("flags" in x for x in rx.validate(a))
    a = answer()
    a["fields"]["scope"]["confidence"] = "very"
    a["fields"]["scope"]["page"] = "3"
    p = rx.validate(a)
    assert any("scope confidence" in x for x in p) and any("scope page" in x for x in p)


def _status(checks, field, i=0):
    return checks[field][i]["status"]


def test_quote_checks():
    a = answer()
    a["fields"]["scope"] = _single("smart-meter", "Smart meters reveal daily habits.", 2)   # cited wrong page
    a["fields"]["threat_model"] = _single("informal", "", None)                            # positive, no quote
    a["fields"]["privacy_definition"] = _single("cited", "a sentence that is not there", 1)
    a["fields"]["attack_surfaces"]["support"].pop()                                       # aggregate unsupported
    c = rx.check_quotes(a, PAGES)
    assert set(c) == set(rx.FIELDS)
    assert _status(c, "review_type") == "on_page"
    assert _status(c, "scope") == "other_page" and c["scope"][0]["found_pages"] == [1]
    assert _status(c, "threat_model") == "missing_quote"
    assert _status(c, "privacy_definition") == "not_found"
    assert _status(c, "temporal_resolution") == "empty"          # silent value, no quote
    assert c["grid_applications"] == []                          # none, no support
    assert [e["status"] for e in c["attack_surfaces"]] == ["on_page", "missing_quote"]
    assert c["attack_surfaces"][1]["value"] == "aggregate"


def test_quote_normalisation():
    c = rx.check_quotes(answer(), PAGES)
    # hyphenation across a line break ("infer-\nence") on page 2
    assert _status(c, "objectives_depth") == "on_page"
    # ligature "ﬁ" (fi) on page 3 matches plain "final"
    assert _status(c, "n_primary") == "on_page"
    # whitespace differences
    a = copy.deepcopy(answer())
    a["fields"]["scope"]["quote"] = "Smart   meters\nreveal daily habits."
    assert _status(rx.check_quotes(a, PAGES), "scope") == "on_page"
