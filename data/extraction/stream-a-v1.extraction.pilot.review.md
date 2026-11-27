# Review of the pilot extraction sheet (Stream A, codebook v0.2)

Date: 19.11.2026. Reviewed file: `stream-a-v1.extraction.pilot.csv` (8 rows, 56 columns) as saved on 19.11.2026, 06:54. Nothing in the sheet was changed. Checked against `docs/extraction_codebook_stream_a.md` v0.2 and against the extracted texts in `code/data/fulltext/text/`.

## 1. State of the sheet

| Part | State |
|---|---|
| File format (';', BOM, 56 columns, 8 rows) | intact |
| Six factual fields (`review_type`, `method_transparency`, `n_primary`, `scope`, `defense_classes`, `grid_applications`) | filled in all 8 rows, all values are allowed codebook values |
| Sixteen judgment fields (`sec_priv_separation` to `utility_tradeoff`) | **value empty in all 8 rows**; only the `ev_` column is filled |
| `venue_type` | empty in all 8 rows |
| `ev_` columns | filled for every field in every row |
| `extracted_by` | `Dejan` (18, 218), `LLM-proposal` (1051, 1354, 1469, 1557, 1690, 2636) |

Consequence: the pilot has so far tested only the six factual fields. The categories of the sixteen judgment fields are untested, and these are the fields the pilot exists for.

## 2. Evidence columns

Checked: every quoted passage in the `ev_` columns that is in the text layer (11 quotes) is on the cited PDF page. Spot checks of section and page references in rows 18, 1354, 1469, 1557 and 2636 were correct (for example row 18: Table II p. 8, Table III p. 9, attacker models p. 4; row 2636: no quality appraisal, pp. 4 and 27).

Not checkable from the text: row 2636, `n_primary` = 87 is cited from Figure 1 (PDF p. 4). The number 87 does not occur in the text layer, so it is in the figure image only. To be verified in the PDF.

Points against the codebook:

1. **Most evidence entries carry no quote.** Codebook §1.2: a value without a verified quote is not used. Only 12 of the 48 evidence entries of the factual fields contain a quote; rows 18, 218 and 1690 contain none.
2. **The evidence texts of the judgment fields already contain the judgment.** Examples: "no systematic risk comparison across sampling intervals", "no uniform adversarial benchmark", "not systematic inference-attack results". In the six `LLM-proposal` rows this is in effect an LLM proposal for judgment fields, which the ruling of 16.11.2026 (codebook §6, point 5) excludes. The texts of rows 18 and 218 have the same style.
3. Evidence for absence is given as a page range of the whole paper ("PDF pp. 1–16"). That is acceptable for a silent value, but it is not a verification.

## 3. Factual values that need a second look

| n | Field | Entered | Finding |
|---|---|---|---|
| 2636 | `defense_classes` | `policy-regulatory;federated-learning;aggregation-secure-computation;anonymization;synthetic-data;encryption` | Not in the fixed order. Fixed order: `aggregation-secure-computation;federated-learning;synthetic-data;encryption;anonymization;policy-regulatory`. Format only. |
| 2636 | `method_transparency` | `partial` | The paper reports sources, a query, the period, eligibility criteria and a flow diagram. By the v0.2 rule this is `full`. Row 1469 is coded `full` with less (one search string, counts 424, 103, 38, no flow diagram). The two rows are not coded by the same rule. |
| 1557 | `method_transparency` | `partial` | The Web of Science query (PDF p. 2) feeds the publication-count figure, not the selection of the reviewed literature. By the definition ("selection of the reviewed literature") this is `none`. |
| 218 | `review_type` | `narrative` | v0.2 defines `narrative` as "no stated search or selection method", but the paper states a search (PDF p. 3). The value is reasonable; the definition does not cover it. |
| 1354 | `n_primary` | `244` | 244 documents were the input of a topic model, not studies that were read and synthesised. The definition does not say whether that counts. |
| 2636 | `n_primary` | `87` | Includes legal and policy sources. Same question. |
| 18 | `defense_classes` | no `policy-regulatory` | The abstract names privacy legislation as a topic of the review. Rows 1354 and 1690 received `policy-regulatory` for comparable content. Threshold not uniform. |
| 2636 | `defense_classes` | `synthetic-data`, `encryption` | Both rest on one sentence (PDF p. 15). Codebook §2: a single mention is not coverage. |
| 1051 | `grid_applications` | `billing;grid-operation` | Forecasting and state estimation appear as future work only (PDF p. 11). Whether an outlook counts is not defined. |
| 1469 | `grid_applications` | `billing;grid-operation` | `grid-operation` rests on load prediction in the introduction (PDF p. 1). Same threshold question. |

No factual value was found to be wrong against the paper.

## 4. Input for the single codebook revision (v0.2 to v1)

1. `review_type`: redefine `narrative` as "no reproducible selection method (a search may be mentioned)"; state that `scoping-mapping` needs the search and the mapping, not the authors' label alone.
2. `method_transparency`: state that only the method that selects the reviewed literature counts (not a side analysis such as a publication count), and that `full` needs each of the five elements to be present, however briefly.
3. `n_primary`: state what is counted (documents the review analyses, of any kind) and add a note when the corpus is mixed or machine-analysed.
4. `defense_classes` and `grid_applications`: state the threshold (own passage, table row or taxonomy branch; one sentence or an outlook does not count) and say when regulation counts as `policy-regulatory`.
5. Evidence format: fix the form `section, PDF p. n: "quote"` and require a quote for every positive value.
6. Add a rule on who writes the evidence text of judgment fields.

Points 1 to 4 come from the factual fields only. The judgment fields will add to this list once they are coded.

---

# Second review (sheet as saved 19.11.2026, 08:42)

Nothing in the sheet was changed by me.

## 5. State

| Part | State |
|---|---|
| Format (';', BOM, CRLF, 56 columns, 8 rows) | intact |
| Judgment fields | filled in all 8 rows; every value is an allowed codebook value |
| `venue_type` | filled (6 journal, 2 conference) |
| `defense_classes`, row 2636 | now in the fixed order |
| `note` | hard fields named in every row (useful, see §7) |
| Evidence columns | **rewritten and shortened in all rows; the sheet no longer contains a single quote** (the first version had 12) |
| `extracted_at` | rows 1690 and 2636 changed from 19.11.2026 to 16.11.2026 |
| `objectives_depth` | separator `;` without a space; the codebook example has `; `. Row 2636 is empty where `objectives_covered` is `none`. Format only. |
| Open from the first review | `method_transparency` 1557 and 2636 unchanged (both `partial`); `n_primary` = 87 (2636) not confirmed against the figure |

Process point: 128 judgment values, new evidence texts and notes for 8 papers arrived within 16 minutes of the coding key. If an LLM proposed the judgment values, that is against the ruling of 16.11.2026 (codebook §6, point 5) and must either be undone or the ruling changed and documented. This needs a clear statement from H1 before v1 is frozen, because the method section will describe who coded what.

## 6. Values that do not match the codebook rule or each other

Checked against the texts where a page is given.

| n | Field | Entered | Finding | By the v0.2 rule |
|---|---|---|---|---|
| 18 | `empirical_evidence` | `reported` | PDF p. 3 only states that the TV channel can be estimated at 0.5 s sampling; no dataset, no accuracy. `reported` needs quoted results. | `none` |
| 1354 | `objectives_covered` | `attribute-inference` | PDF p. 2 has one clause in a sentence on a defence paper ("measurements that are utilized to identify the consumer's habits"). No attack is described with its target. Row 2636 was coded `none` for the same kind of mention. | `none` |
| 1690 | `privacy_definition` | `own` | PDF p. 11 describes why metering is privacy invasive and lists techniques; it does not say what privacy means. Row 1557 was coded `none` for the same situation. | `none` |
| 1354 | `privacy_definition` | `cited` | Rests on a footnote explaining differential privacy as a mechanism. That is not the review's notion of privacy. | `none` |
| 218 | `privacy_definition` | `cited` | Evidence names no definition or framework that the review refers to. | `none` |
| 1469 | `defense_validation` | `analysed` | Evidence: leakage and estimation measures of battery schemes, "attacks mainly theoretical". The same row says under `empirical_evidence` that defence leakage metrics do not count. | `mentioned` |
| 1557 | `defense_validation` | `analysed` | Two primary studies are reported with attack success probability and NILM F-score (PDF p. 17). The review reports them, it does not analyse validation. Row 1690 has `mentioned` for the same kind of content. | `mentioned` |
| 18, 2636 | `generalizability` | `mentioned` | 18: transfer of a state-estimation result to other network topologies. 2636: limits of the review's own conclusions. Neither is transfer of privacy findings. Rows 218, 1051 and 1690 were coded `not addressed` for comparable content (scalability, architectures). | `not addressed` |
| 1690 | `defense_coverage` | `mapped` | Mapped to security goals, as the evidence says. Row 18 (Table II maps by grid application) is `listed`. | open, see §7 |
| 1557 | `objectives_covered` / `objectives_depth` | `attribute-inference:reviewed` | Section IV reviews sociodemographic profiling as an analytics application. As a privacy risk it appears in one sentence (PDF p. 16). | open, see §7 |
| 1557 | `temporal_resolution` | `differentiated` | The clustering evidence (PDF p. 7) is not about privacy. The privacy evidence is one study on NILM edge detection (PDF p. 17). | `mentioned` is closer |
| 2636 | `utility_tradeoff` | `use-case` | One sentence on accuracy loss through minimisation (PDF p. 15). | `generic` |

The recommendations in the last column are mine. The values are H1's to decide.

## 7. What the pilot shows about the codebook

Three fields do not discriminate in the pilot, which points at the definition, not at the papers:

- `evidence_critique` is `some` in 8 of 8 rows. The evidence is in most rows about limitations of defences or of the review itself (1354, 2636), not about the quality of attack evidence, which is what the field asks.
- `utility_tradeoff` is `use-case` in 7 of 8 rows.
- `privacy_subject` is `individual-household` in 8 of 8 rows. This one may be a real finding; it should be checked against the full corpus and not be read as more than "not treated in these eight".

Fields named as hard in the notes, and the revision each one needs:

| Field | Rows | Proposed sharpening for v1 |
|---|---|---|
| `threat_model` | 18, 1051, 1690 | State whether cryptographic behaviour models (semi-honest, malicious, collusion) alone are `informal`, and that `explicit` needs all three: adversary, artifact accessed, knowledge. As coded, 18 and 1051 are `explicit` and 1469 is `informal` on the same kind of content. |
| `defense_validation` | 218, 1051, 1469, 1557 | v0.2 gives no definition of `mentioned` and `analysed`. Proposed: `mentioned` = reports for single studies that a defence was tested against an attack; `analysed` = assesses across studies whether defences were tested; proofs and leakage metrics without an attack do not count. |
| `generalizability` | 2636 (and 18) | Same gap: no definition of the three levels. State that the object is transfer of privacy findings, not scalability and not limits of the review. |
| `evidence_critique` | all | State that the object is the evidence on attacks (and, if wanted, on defences as a separate value); limitations of the review itself do not count. |
| `utility_tradeoff` | 218, 1051 | `use-case` needs a passage that ties a privacy mechanism to the loss in a named application; cost and overhead are not utility. |
| `sec_priv_separation` | 218, 1354, 1690 | Add what to code for a review that is not a security review (1557: analytics). |
| `privacy_definition` | 1354, 1469, 1690 | A definition of a mechanism (differential privacy as a technique) is not a definition of privacy; a description of risks is not a definition. |
| `objectives_covered` | 1557, 2636 | Decide whether inference reviewed as an application counts, or only inference treated as a privacy risk. State the threshold with an example of a mention that does not count. |
| `defense_coverage` | 18, 1690 | State that `mapped` means mapped to privacy attacks or objectives; mapping to security goals or applications is `listed`, with a note. |
| `temporal_resolution` | 18, 1557 | `differentiated` needs at least two resolutions with different privacy risk or evidence; resolution effects on analytics do not count. |
| `attack_surfaces` | 218, 1051, 1354 | State whether a defence for aggregates (differential privacy on a published sum) implies that leakage from aggregates is discussed. |

Evidence format: v1 should require `section, PDF p. n: "quote"` for every positive value; the present texts are descriptions with a verdict, not evidence.

---

# Third review (sheet as saved 19.11.2026, 09:09)

Nothing in the sheet was changed by me. H1 states that the judgment values are H1's own coding.

## 8. State

| Part | State |
|---|---|
| Format (';', BOM, CRLF, 56 columns, 8 rows) | intact |
| Allowed values, multi-value order, `objectives_depth` form | all correct |
| Column `pdf_file` | renamed to `filename` and moved behind `source`. Either name works; it must be the same in the codebook (§4) and in the full sheet. |
| `codebook_version` | **`v0.2`, `v0.3`, `v0.4` … `v0.9` down the rows.** This is an Excel fill-down series. All eight must read `v0.2`. |
| `extracted_at` | `16.11.2026` in all rows, but the judgment values were coded on 19.11.2026. |
| `note` | every row ends with "Provisional review-only; H1 must verify quoted evidence." As long as this stands in the sheet, the row counts as not verified. |
| Quotes | 77 of 176 evidence entries carry a quote (7 to 12 per row). |

## 9. Quotes

65 of the 77 quotes are on the cited PDF page in the text layer. The other 12 (7 in row 1051, 5 in row 1690) could not be matched, most likely because the text layer of these two-column PDFs interleaves the columns; they are to be checked in the PDF.

The larger problem: many quotes are on the page but do not support the value they stand next to. Examples:

| n | Field | Value | Quote is about |
|---|---|---|---|
| 18 | `analytical_perspective` | `cryptographic;data-centric;non-technical` | business models of third parties |
| 18 | `objectives_covered` | re-identification, attribute inference, NILM | a service that finds appliances with excessive consumption |
| 18 | `temporal_resolution` | `mentioned` | how often data must be collected for the three uses, not privacy risk |
| 1051 | `grid_applications` | `billing` | small rural grids and decentralised architecture |
| 1469 | `defense_validation` | `mentioned` | a security proof against a man-in-the-middle attack |
| 1469 | `utility_tradeoff` | `use-case` | a scheme with differential privacy and fault tolerance, no trade-off |
| 1557 | `privacy_subject` | `individual-household` | group size and forecast accuracy |
| 1557 | `temporal_resolution` | `mentioned` | data compression of high-frequency data |
| 1557 | `analytical_perspective` | `data-centric;ml-centric;cryptographic` | anomalous data in model training |
| 1690 | `threat_model` | `informal` | a heading of an attack scenario |
| 2636 | `sec_priv_separation`, `privacy_definition`, `analytical_perspective`, `defense_coverage` | four different values | the same sentence on consent and impact assessments in all four |

A quote is evidence only if a reader who sees nothing else would accept the value from it. By that test roughly a third of the quotes fail. Fields coded with a silent value (`none`, `not addressed`) need no quote; there a description is enough.

## 10. Values

All recommendations of §6 were taken up, and `method_transparency` is now `none` for 1557 and `full` for 2636. Remaining points:

| n | Field | Entered | Finding |
|---|---|---|---|
| 1469 | `privacy_definition` | `none` | The evidence text is a reminder to verify, not a finding. PDF p. 2: the authors state that privacy in the paper means information privacy, "collecting, disclosing, and using private information", and introduce terms "according to [11]". That is `own` or `cited`, not `none`. |
| 1469 | `attack_surfaces` | `data;aggregate` | `aggregate` was removed in rows 18, 218 and 1051 with the reason that a defence for aggregates does not show leakage from aggregates. The same reason applies here unless p. 2 to 4 describe such leakage. |
| 1354 / 2636 | `attack_surfaces` | `none` / `data` | Both papers only state that readings reveal habits or patterns. Same content, two values. |
| 1051 / 1354 | `privacy_definition` | `cited` / `none` | Both rest on differential privacy. Defensible (1051 adopts it formally, 1354 explains a mechanism in a footnote), but v0.2 names differential privacy as an example of `cited` without this distinction. Needs the rule in v1. |
| 1354 | `grid_applications` | `billing;grid-operation` | The evidence says "mentioned". Rows 1051 and 1469 were reduced to `billing` for that reason. |
| 2636 | `n_primary` | `87` | Still only in the figure image; to be confirmed in the PDF. |
| all | `evidence_critique` | `none` in 8 of 8 | Before it was `some` in 8 of 8. Coded now by the narrower reading (critique of attack evidence only), which is not yet in the codebook. With that reading the field may be empty for most of the corpus; that would be a finding, but it has to be the written rule. |

Several values are now coded by rules that were proposed in §7 but are not in v0.2 (`evidence_critique`, `threat_model`, `defense_validation`, `generalizability`, aggregate surface, application threshold). The sheet therefore no longer documents a v0.2 coding. The clean order is: write these rules into the codebook as v1, H1 approves, then the eight rows are marked `v1`.
