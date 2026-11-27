# Coding key for the pilot sheet (codebook v0.2, short form)

Short form of `docs/extraction_codebook_stream_a.md` v0.2 for filling `stream-a-v1.extraction.pilot.csv`. The codebook is the binding text; this page only lists the values to type. Type the values exactly as written (lower case, hyphens).

General rules: code what the paper does, on its smart-meter part. A value needs a passage you can point to; a single mention is not coverage. When the paper is silent, use the silent value (`none`, `not addressed`). `unclear` only when the text is contradictory or illegible. Multi-value fields: all values that apply, separated by `;`, in the order listed here.

## The 16 judgment fields (still empty)

| # | Column | Type one of | Decide by |
|---|---|---|---|
| 1 | `sec_priv_separation` | `mixed` / `separated` / `privacy-only` | `mixed`: privacy listed among security items without its own structure. `separated`: own section, taxonomy branch or table next to security. `privacy-only`: the review is about privacy. |
| 2 | `privacy_definition` | `none` / `cited` / `own` | `cited`: refers to a definition or framework (regulation, differential privacy, unlinkability). `own`: gives its own definition. |
| 3 | `analytical_perspective` (multi, dominant first) | `system-security` ; `cryptographic` ; `data-centric` ; `ml-centric` ; `non-technical` | system-security: communication, protocols, access, CIA. cryptographic: encryption, secure aggregation. data-centric: what can be inferred from the data, anonymisation, statistical disclosure. ml-centric: models as attack tool or surface. non-technical: legal, regulatory, governance, acceptance. **Here the dominant one comes first, not the list order.** |
| 4 | `temporal_resolution` | `not addressed` / `mentioned` / `differentiated` | `mentioned`: says that resolution matters. `differentiated`: distinguishes risks or evidence by resolution. |
| 5 | `attack_surfaces` (multi) | `data` ; `aggregate` ; `model` ; or `none` | Counts only when leakage from that artifact is discussed, not when the artifact is merely named. data: individual load data. aggregate: aggregates, statistics. model: trained models, parameters, gradients. |
| 6 | `objectives_covered` (multi) | `re-identification-linkage` ; `attribute-inference` ; `property-inference` ; `membership-participation` ; `reconstruction-inversion` ; `representation-leakage` ; `nilm-activity` ; or `none` | Counts when at least one attack of that kind is described with its target. Appliance or activity inference from high-frequency data is `nilm-activity`. |
| 7 | `objectives_depth` | per covered objective `mentioned` or `reviewed` | `mentioned`: named, with or without one example. `reviewed`: several primary studies described or compared. Form: `attribute-inference:reviewed; nilm-activity:mentioned`. Empty objectives list (`none`) gives `none`. |
| 8 | `threat_model` | `none` / `informal` / `explicit` | `informal`: adversary types named. `explicit`: adversary, access to which artifact, and knowledge or auxiliary information stated. |
| 9 | `privacy_subject` (multi) | `individual-household` ; `group-collective` ; or `not stated` | group-collective: neighbourhood, feeder, cohort, population as the subject whose privacy is at stake. |
| 10 | `empirical_evidence` | `none` / `reported` / `compared` | About what the reviewed **attacks** achieved. `reported`: datasets or accuracies quoted for some attacks. `compared`: results side by side, e.g. a table. |
| 11 | `evidence_critique` | `none` / `some` / `systematic` | `some`: limitations of individual studies noted. `systematic`: a stated assessment across studies. |
| 12 | `generalizability` | `not addressed` / `mentioned` / `analysed` | Transfer across datasets, regions, populations or time. |
| 13 | `defense_coverage` | `none` / `listed` / `mapped` | `listed`: mechanisms described or classified on their own. `mapped`: each mechanism or class tied to the attack or objective it mitigates. |
| 14 | `defense_validation` | `not addressed` / `mentioned` / `analysed` | Whether the review reports if defences were tested against concrete attacks. |
| 15 | `utility_tradeoff` | `not addressed` / `generic` / `use-case` | `generic`: stated in general. `use-case`: tied to named grid applications. |
| 16 | `venue_type` (bibliographic) | `journal` / `conference` / `proceedings-series` | PDF p. 1. |

## The six factual fields (already filled)

| Column | Values |
|---|---|
| `review_type` | `systematic` / `scoping-mapping` / `bibliometric` / `narrative` / `tutorial-overview` |
| `method_transparency` | `none` / `partial` / `full` |
| `n_primary` | integer or `not reported` |
| `scope` | `smart-meter` / `consumer-side` / `smart-grid` |
| `defense_classes` (multi) | `differential-privacy` ; `aggregation-secure-computation` ; `federated-learning` ; `synthetic-data` ; `obfuscation-load-shaping` ; `encryption` ; `anonymization` ; `policy-regulatory` ; or `none` |
| `grid_applications` (multi) | `billing` ; `grid-operation` ; `demand-response-flexibility` ; `value-added-services` ; `planning` ; or `none` |

## Example of a filled row (form only, not a coding of any pilot paper)

`separated` | `cited` | `cryptographic;data-centric` | `mentioned` | `data;aggregate` | `attribute-inference;nilm-activity` | `attribute-inference:mentioned; nilm-activity:reviewed` | `informal` | `individual-household` | `none` | `some` | `not addressed` | `listed` | `mentioned` | `generic`
