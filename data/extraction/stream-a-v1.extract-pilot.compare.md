# Extraction prompt test on the 8 pilot studies: runs against H1's pilot coding

Date: 19.11.2026. Prompt `extract-A-v1` (draft, SHA-256 `8ed786c1af83c8eb829d3c0ed8d3ab84c4283173a7f64687a84daba59252d8bc`), model `claude-opus-5-5`, Claude Code 2.1.328, two runs, all 16 answers valid on the first attempt. Run report: `code/data/reports/stream-a-v1.extract-pilot.md`. H1 coding: `stream-a-v1.extraction.pilot.csv` (codebook v1). Row-level sheet with every difference: `stream-a-v1.extract-pilot.compare.csv` (44 rows, columns `h1_final` and `h1_note` for H1).

The 8 pilot studies are the studies the codebook was revised on. The figures below test the prompt; they are not the agreement figure of the paper (that comes from the blind samples).

## 1. Agreement per field (out of 8 studies)

| Field | H1 = run 1 | H1 = run 2 | run 1 = run 2 |
|---|---|---|---|
| `review_type` | 8 | 8 | 8 |
| `scope` | 8 | 8 | 8 |
| `privacy_subject` | 8 | 8 | 8 |
| `evidence_critique` | 8 | 8 | 8 |
| `generalizability` | 8 | 8 | 8 |
| `defense_coverage` | 8 | 8 | 8 |
| `method_transparency` | 8 | 7 | 7 |
| `sec_priv_separation` | 7 | 8 | 7 |
| `privacy_definition` | 7 | 7 | 8 |
| `threat_model` | 7 | 7 | 8 |
| `empirical_evidence` | 7 | 7 | 8 |
| `n_primary` | 7 | 6 | 7 |
| `attack_surfaces` | 6 | 6 | 8 |
| `objectives_covered` | 5 | 6 | 6 |
| `objectives_depth` | 5 | 6 | 5 |
| `temporal_resolution` | 5 | 5 | 8 |
| `defense_validation` | 5 | 5 | 8 |
| `defense_classes` | 5 | 4 | 5 |
| `utility_tradeoff` | 3 | 3 | 8 |
| `analytical_perspective` (as a set) | 2 | 1 | 6 |
| `grid_applications` | 2 | 1 | 6 |
| **All 168 values** | **129 (77 %)** | **127 (76 %)** | **151 (90 %)** |

Dominant perspective (first value of `analytical_perspective`): H1 and both runs agree in 6 of 8 studies; they differ for 218 (H1 `ml-centric`, runs `cryptographic`) and 1354 (H1 `data-centric`, runs `cryptographic`).

## 2. Pattern of the 44 differences

| Pattern | Rows |
|---|---|
| Both runs agree with each other and differ from H1 | 29 |
| One run agrees with H1 | 8 |
| All three differ | 7 |

The 29 rows of the first pattern are the informative ones: the two runs are independent and reach the same value. They fall into two groups.

**a. The runs apply a v1 rule that the pilot coding does not yet follow (13 rows).** `utility_tradeoff` (5), `defense_validation` (3), `temporal_resolution` (3), and `privacy_definition`, `empirical_evidence` with one each. Example: `utility_tradeoff` is `use-case` in H1's coding for 1469, 1557 and 1690; both runs give `generic` because no passage ties the loss to a named application, which is the v1 rule. For these rows H1 rechecks the own value. One of them goes the other way: for 1557 both runs code `empirical_evidence = reported` for a result quoted without any figure, against the v1 rule; the prompt is sharpened there.

**b. The rule itself is not clear enough (16 rows).** `grid_applications` (5), `analytical_perspective` (5), `attack_surfaces` (2), and one each for `defense_classes`, `objectives_covered`, `threat_model`, `n_primary`. These need a ruling before the prompt is frozen (§3).

## 3. Rule questions for H1

| | Question | Recommendation |
|---|---|---|
| G | `grid_applications`: applications the review relates **privacy** to (text of v1, reading of the runs), or every application the review discusses (reading of the pilot coding)? For 1557, H1 lists five applications and both runs give `none`. | The literal reading: only applications that a passage relates to privacy. That is what the field is for (trade-off by use case, C4). |
| P | `analytical_perspective`: when does a secondary perspective count? H1 lists up to four; the runs list fewer. Is `ml-centric` meant for reviews of privacy-preserving machine learning (H1 for 218), or only where models are attack tool or attack surface (text of v1)? | A perspective counts when it carries a section or subsection of the privacy treatment. `ml-centric` as written in v1. The dominant perspective is the value used in the analysis. |
| D | `defense_classes`: (1) a class with single sentences only; (2) noise addition that the paper does not call differential privacy (1690: both runs code `differential-privacy`); (3) regulation named only as future work. | (1) not counted, as in the general threshold; (2) `differential-privacy` only when the paper names it or its guarantee, otherwise `obfuscation-load-shaping`; (3) not counted. |
| O | `objectives_covered`: one sentence that names a specific inference target as a privacy risk and points to a section where such studies are reviewed as applications (1557). | Counts as `mentioned`: the target is specific and the sentence frames it as a privacy risk. A general "readings reveal habits" stays below the threshold. |

## 4. Limits of the LLM run seen in the test

- **Figures are invisible.** The model reads the text layer only. For 2636 the number of included studies (87) and the counts of the flow diagram are in Figure 1; both runs give `n_primary = not reported`, and the runs split on `method_transparency`. H1 verifies such values in the PDF. The prompt gets a flag for "count probably in a figure".
- **Two-column text.** 40 of 449 quotes were not found by the automatic check, 39 of them in 1051 and 1690. I examined 18 of these 39: in each, every word of the quote is on the cited page, but the extracted text interleaves the two columns line by line, so the exact string does not occur. These quotes are genuine. The one remaining case (218, run 1) matches the page for 22 of its 27 words in sequence, so the model deviated slightly from the text there. The check needs a second, tolerant test, and the two PDFs a cleaner text extraction.
- **Run-to-run stability.** 13 of 21 fields are identical in both runs for all 8 studies. The multi-value fields are the unstable ones (`defense_classes`, `objectives_depth` 5 of 8).
