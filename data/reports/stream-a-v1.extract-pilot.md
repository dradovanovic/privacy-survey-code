# Stream A extraction pilot: extract-A-v1, runs 1 and 2

Prompt `extract-A-v1` (SHA-256 `8ed786c1af83c8eb829d3c0ed8d3ab84c4283173a7f64687a84daba59252d8bc`), model requested `claude-opus-5-5`, script `code/screening/run_llm_extract.py`. Input `code/data/extraction/stream-a-v1.extract-pilot.input.csv` (8 papers), texts from `code/data/fulltext/text/`. Outputs `code/data/extraction/llm/stream-a-v1.extract-pilot.extract-A-v1.run{1,2}.jsonl`. Run 2 was a separate invocation and did not see run 1's output. This report describes the model output only; it contains no comparison with any human coding.

## Run metadata

| | run 1 | run 2 |
|---|---|---|
| answers | 8 | 8 |
| valid | 8 | 8 |
| CLI errors | 0 | 0 |
| retried | 0 | 0 |
| model reported | claude-opus-5-5 | claude-opus-5-5 |
| Claude Code version | 2.1.328 (Claude Code) | 2.1.328 (Claude Code) |
| first / last timestamp | 2026-11-19T11:00:30+00:00 / 2026-11-19T11:07:21+00:00 | 2026-11-19T11:08:25+00:00 / 2026-11-19T11:15:19+00:00 |
| input_tokens | 16 | 16 |
| cache_creation_input_tokens | 291,625 | 3,125 |
| cache_read_input_tokens | 40,509 | 329,005 |
| output_tokens | 59,158 | 57,399 |
| total_cost_usd (as reported by CLI) | 3.52 | 1.24 |
| duration_ms (sum) | 478,076 | 463,274 |

Token counts are for the stored (final) attempt; a first attempt that was retried is not included.

## Errors and retries

None: every answer was valid on the first attempt.

## Quote check

Counts over every quote (single-value fields: one; multi-value fields: one per `support` entry, plus a `missing_quote` for each positive value without a support entry).

| status | run 1 | run 2 |
|---|---|---|
| on_page | 146 | 158 |
| other_page | 0 | 0 |
| not_found | 27 | 13 |
| empty | 53 | 52 |
| missing_quote | 0 | 0 |
| total | 226 | 223 |

`empty` = silent value with no quote, as the prompt requires.

### Run 1: quotes not `on_page`

| n | paper | field | value | status | cited page | found on |
|---|---|---|---|---|---|---|
| 218 | openalex:W4410317288 | defense_classes | federated-learning | not_found | 17 | - |
| 1051 | ieee:6461626 | analytical_perspective | system-security | not_found | 3 | - |
| 1051 | ieee:6461626 | analytical_perspective | non-technical | not_found | 4 | - |
| 1051 | ieee:6461626 | temporal_resolution | mentioned | not_found | 2 | - |
| 1051 | ieee:6461626 | attack_surfaces | data | not_found | 2 | - |
| 1051 | ieee:6461626 | objectives_covered | attribute-inference | not_found | 2 | - |
| 1051 | ieee:6461626 | objectives_covered | nilm-activity | not_found | 3 | - |
| 1051 | ieee:6461626 | objectives_depth | attribute-inference:mentioned; nilm-activity:mentioned | not_found | 2 | - |
| 1051 | ieee:6461626 | threat_model | informal | not_found | 4 | - |
| 1051 | ieee:6461626 | privacy_subject | individual-household | not_found | 3 | - |
| 1051 | ieee:6461626 | defense_coverage | listed | not_found | 5 | - |
| 1051 | ieee:6461626 | defense_classes | differential-privacy | not_found | 9 | - |
| 1051 | ieee:6461626 | defense_classes | aggregation-secure-computation | not_found | 7 | - |
| 1051 | ieee:6461626 | defense_classes | encryption | not_found | 6 | - |
| 1051 | ieee:6461626 | utility_tradeoff | use-case | not_found | 11 | - |
| 1051 | ieee:6461626 | grid_applications | billing | not_found | 10 | - |
| 1051 | ieee:6461626 | grid_applications | grid-operation | not_found | 2 | - |
| 1690 | openalex:W2101609731 | analytical_perspective | cryptographic | not_found | 12 | - |
| 1690 | openalex:W2101609731 | temporal_resolution | differentiated | not_found | 6 | - |
| 1690 | openalex:W2101609731 | defense_classes | differential-privacy | not_found | 12 | - |
| 1690 | openalex:W2101609731 | defense_classes | obfuscation-load-shaping | not_found | 12 | - |
| 1690 | openalex:W2101609731 | defense_classes | anonymization | not_found | 12 | - |
| 1690 | openalex:W2101609731 | utility_tradeoff | generic | not_found | 12 | - |
| 1690 | openalex:W2101609731 | grid_applications | billing | not_found | 12 | - |
| 1690 | openalex:W2101609731 | grid_applications | grid-operation | not_found | 12 | - |
| 1690 | openalex:W2101609731 | grid_applications | demand-response-flexibility | not_found | 12 | - |
| 1690 | openalex:W2101609731 | grid_applications | value-added-services | not_found | 10 | - |

### Run 2: quotes not `on_page`

| n | paper | field | value | status | cited page | found on |
|---|---|---|---|---|---|---|
| 1051 | ieee:6461626 | n_primary | 4 | not_found | 5 | - |
| 1051 | ieee:6461626 | analytical_perspective | system-security | not_found | 10 | - |
| 1051 | ieee:6461626 | grid_applications | billing | not_found | 10 | - |
| 1690 | openalex:W2101609731 | analytical_perspective | system-security | not_found | 5 | - |
| 1690 | openalex:W2101609731 | analytical_perspective | cryptographic | not_found | 12 | - |
| 1690 | openalex:W2101609731 | temporal_resolution | differentiated | not_found | 6 | - |
| 1690 | openalex:W2101609731 | threat_model | informal | not_found | 5 | - |
| 1690 | openalex:W2101609731 | defense_classes | differential-privacy | not_found | 13 | - |
| 1690 | openalex:W2101609731 | defense_classes | aggregation-secure-computation | not_found | 12 | - |
| 1690 | openalex:W2101609731 | defense_classes | anonymization | not_found | 12 | - |
| 1690 | openalex:W2101609731 | utility_tradeoff | generic | not_found | 12 | - |
| 1690 | openalex:W2101609731 | grid_applications | billing | not_found | 12 | - |
| 1690 | openalex:W2101609731 | grid_applications | value-added-services | not_found | 10 | - |

## Run 1 vs run 2 agreement per field

Same value in both runs, out of the papers with a valid answer in both runs. Values compared after trimming spaces around `;`/`:`; `objectives_depth` compared as a set of objective:depth pairs; `analytical_perspective` compared in order (dominant first) and, in a second column, as a set.

| field | same value | same set |
|---|---|---|
| review_type | 8/8 |  |
| method_transparency | 7/8 |  |
| n_primary | 7/8 |  |
| scope | 8/8 |  |
| sec_priv_separation | 7/8 |  |
| privacy_definition | 8/8 |  |
| analytical_perspective | 6/8 | 6/8 |
| temporal_resolution | 8/8 |  |
| attack_surfaces | 8/8 |  |
| objectives_covered | 6/8 |  |
| objectives_depth | 5/8 |  |
| threat_model | 8/8 |  |
| privacy_subject | 8/8 |  |
| empirical_evidence | 8/8 |  |
| evidence_critique | 8/8 |  |
| generalizability | 8/8 |  |
| defense_coverage | 8/8 |  |
| defense_classes | 5/8 |  |
| defense_validation | 8/8 |  |
| utility_tradeoff | 8/8 |  |
| grid_applications | 6/8 |  |

### Values per paper where the runs differ

| n | paper | field | run 1 | run 2 |
|---|---|---|---|---|
| 18 | ieee:7959167 | objectives_covered | re-identification-linkage;attribute-inference;reconstruction-inversion;nilm-activity | re-identification-linkage;attribute-inference;nilm-activity |
| 18 | ieee:7959167 | objectives_depth | re-identification-linkage:mentioned; attribute-inference:mentioned; reconstruction-inversion:mentioned; nilm-activity:mentioned | re-identification-linkage:mentioned; attribute-inference:mentioned; nilm-activity:mentioned |
| 218 | openalex:W4410317288 | sec_priv_separation | mixed | separated |
| 218 | openalex:W4410317288 | objectives_covered | nilm-activity | attribute-inference;nilm-activity |
| 218 | openalex:W4410317288 | objectives_depth | nilm-activity:mentioned | attribute-inference:mentioned; nilm-activity:mentioned |
| 1051 | ieee:6461626 | n_primary | not reported | 4 |
| 1051 | ieee:6461626 | defense_classes | differential-privacy;aggregation-secure-computation;encryption | differential-privacy;aggregation-secure-computation;encryption;policy-regulatory |
| 1354 | ieee:8905611 | analytical_perspective | cryptographic;system-security;data-centric;non-technical | cryptographic;system-security;non-technical |
| 1354 | ieee:8905611 | defense_classes | differential-privacy;aggregation-secure-computation;obfuscation-load-shaping;encryption;anonymization | differential-privacy;aggregation-secure-computation;obfuscation-load-shaping;encryption;policy-regulatory |
| 1557 | ieee:8322199 | objectives_depth | attribute-inference:reviewed; nilm-activity:mentioned | attribute-inference:mentioned; nilm-activity:mentioned |
| 1690 | openalex:W2101609731 | analytical_perspective | system-security;cryptographic;data-centric | system-security;cryptographic |
| 1690 | openalex:W2101609731 | grid_applications | billing;grid-operation;demand-response-flexibility;value-added-services | billing;value-added-services |
| 2636 | openalex:W4411102473 | method_transparency | full | partial |
| 2636 | openalex:W4411102473 | defense_classes | federated-learning;anonymization;policy-regulatory | federated-learning;policy-regulatory |
| 2636 | openalex:W4411102473 | grid_applications | grid-operation;value-added-services | grid-operation;demand-response-flexibility;value-added-services |
