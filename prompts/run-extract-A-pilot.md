# Instruction for Claude Code: Stream A extraction, step 1 (script and test run of extract-A-v1 on the 8 pilot studies)

Purpose: before the prompt `extract-A-v1` is frozen, it is tested on the 8 pilot studies that H1 has already coded with codebook v1 (D25). Step 1 builds the run script and runs the 8 papers twice. The comparison with H1's coding is done afterwards by the reviewer, not by Claude Code.
H1 chose LLM-proposed extraction of all fields on 19.11.2026 (D26). Paste everything below the line into Claude Code, started in `D:\02_Projects\privacy-survey`.

---

Build a run script for the extraction prompt `code/prompts/extract-A-v1.md` and run it on the 8 pilot studies.

**Hard rule: blinding.** Never open, read or reference any of these files or their backups (anything under an `_archive/` folder, any `*.before-*` file): `code/data/extraction/stream-a-v1.extraction.csv`, `code/data/extraction/stream-a-v1.extraction.pilot.csv`, `code/data/extraction/stream-a-v1.extraction.pilot.review.md`, `code/data/extraction/stream-a-v1.extraction.blind.csv`, `code/data/extraction/stream-a-v1.extraction.blind2.csv`, any `*.compare.*` file, and every sheet under `code/data/screening/` that holds H1 decisions (`stream-a-v1.fulltext.csv`, `stream-a-v1.h1.csv`, every `stream-a-v1.snowball.*` and `stream-a-v1.snowball-r2.*` sheet). The only input you read is `code/data/extraction/stream-a-v1.extract-pilot.input.csv` (columns `n, record_id, title, year, filename`; no codings), the prompt, and the extracted texts. If a test needs example data, invent it.

**Other rules.** Do not edit the prompt `extract-A-v1.md`, the codebook, or the existing scripts `ft_extract_text.py`, `run_llm_fulltext.py`, `run_llm_screen.py`. Never `git add` anything under `code/data/fulltext/`. Never print or commit an API key. Commit nothing; I commit.

1. Print the SHA-256 of `code/prompts/extract-A-v1.md` and of `docs/extraction_codebook_stream_a.md`. Do not change either file.
2. Write `code/screening/run_llm_extract.py`, modelled on `run_llm_fulltext.py` (same way of calling Claude Code in print mode, same retry and resume behaviour, same jsonl layout with `parsed`, `raw`, `usage`, `model`, `prompt_version`, `prompt_sha256`, `run`, timestamp). Arguments: `--input`, `--text-dir`, `--prompt`, `--model`, `--run`, `--out`. Differences to the full-text script:
   - The text file of a paper is `<text-dir>/<filename without .pdf>.txt`.
   - Validate the model's JSON: all 21 field keys present; every `value` is an allowed value of the codebook (read the allowed values from a table in the script, not from the model); multi-value fields are in the listed order, except `analytical_perspective`, which is free in order; `n_primary` is an integer or `not reported`; `objectives_depth` names exactly the objectives of `objectives_covered`, each with `mentioned` or `reviewed`, and is empty when that is `none`. An invalid answer is retried once, then stored with `"valid": false` and the list of problems.
   - Quote check for every quote (single quotes and every entry of `support`): status `on_page`, `other_page` (with the pages), `not_found`, or `empty`, using the same normalisation as the full-text script (ligatures, hyphenation, whitespace). A positive value with an empty quote is reported as `missing_quote`. Store the result as `quote_checks` per field.
3. Add `tests/test_run_llm_extract.py` for the validation and the quote check (no model call) and run the test suite.
4. Check that all 8 texts exist under `code/data/fulltext/text/`; if one is missing, create it with `ft_extract_text.py` (unchanged) and show the manifest line.
5. Run 1, then run 2, on the 8 papers with `--input code/data/extraction/stream-a-v1.extract-pilot.input.csv`, `--text-dir code/data/fulltext/text`, `--prompt code/prompts/extract-A-v1.md`, `--model claude-opus-5-5`, `--run 1` (then `--run 2`), `--out code/data/extraction/llm/stream-a-v1.extract-pilot.extract-A-v1.run1.jsonl` (then `run2`). The two runs must be separate calls that do not see each other's output.
6. Write `code/data/reports/stream-a-v1.extract-pilot.md`: per run the number of valid answers, quote-check counts per status, every quote that is not `on_page` (paper, field, status); per field the number of papers where run 1 and run 2 give the same value (out of 8); errors, retries, model reported, Claude Code version, token usage. No comparison with any human coding.
7. Then stop. Do not touch any other file.
