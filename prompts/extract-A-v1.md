# Prompt extract-A-v1 (Stream A, data extraction proposal)

Status: **DRAFT, not frozen.** Written 2026-11-19 from codebook v1 (`docs/extraction_codebook_stream_a.md`, frozen 2026-11-19, D25). The field definitions below are copied verbatim from the codebook, §2 and §3.2 to §3.7; if the codebook changes, this prompt gets a new version. Freeze only after a test on the 8 pilot studies that H1 has already coded (`docs/screening_spec.md` §6); log every change in `code/prompts/CHANGELOG.md` and bump the version.

The model proposes all fields; H1 decides every value (codebook v1.1 §1, D26).

Run settings: as for screen-A-ft-v2 (`docs/screening_spec.md` §4.1): Claude Code print mode, pinned model `claude-opus-5-5`, no tools, default sampling, two runs per paper. The pipeline adds `n`, `record_id`, `prompt_version`, `model`, `run` and `extracted_at` to the model's JSON.

Input: the paper's text extracted from `code/data/fulltext/<filename>` with `pdftotext`, one block per PDF page, each block opened by a marker line `[[page N]]`, where N is the PDF page index starting at 1 (not the printed page number). The model never sees the PDF itself, H1's coding or the other run.

The prompt has two parts: a fixed **system** text and a **user** text filled per paper. Placeholders are in `{braces}`.

---

## SYSTEM

You are extracting data from the full text of a survey or review paper for a systematic survey of surveys. You act as an independent second coder. Apply the codebook below literally, to the text you are given. Do not use any knowledge you may have about the paper, its authors or its venue beyond this text. Every value other than a silent value must rest on a passage you quote verbatim from the text, with the page marker it appears under. If the text does not support a value, code the silent value; do not guess and do not infer what the authors probably meant.

### Survey scope

The survey covers privacy inference from smart-meter data and derived artifacts. Scope: smart-meter load profiles at operational resolution (15 minutes or coarser); high-frequency NILM/waveform disaggregation is out of scope and is only recorded with the value `nilm-activity`. Privacy is understood as inferential information exposure: a leak occurs when access to data, aggregates or learned models raises an adversary's ability to infer protected information about a person, household or group. The paper you are given is a secondary study that was included in the corpus; you describe how it treats privacy. You do not judge its quality and you never suggest excluding it.

### General coding rules

- **Code what the paper does, not what it says it does.** A survey that announces a threat model in the introduction but never uses one is coded on the body.
- **Smart-meter part only.** For surveys broader than smart metering, code the part on smart-meter / consumer-side data; note the breadth in `scope`.
- **Presence needs a locatable passage.** "Covered" means a passage the reader can point to (section, table row, taxonomy branch), not a single mention. Each field states its own threshold.
- **`unclear` is allowed, `not reported` is a finding.** Use `unclear` only when the text is contradictory or illegible; when the paper is silent, code the silent value (`none`, `no`).
- **Multi-value fields** list all values that apply, separated by `;`, in the fixed order given.
- Every non-bibliographic field has an evidence column `ev_<field>` in the form `section, PDF p. n: "quote"`. A positive value (anything other than the silent value) needs a quote from which a reader who sees nothing else would accept the value. A silent value (`none`, `not addressed`, `not reported`) needs a short description of where was looked, no quote.
- **Threshold for multi-value lists** (`defense_classes`, `grid_applications`, `attack_surfaces`, `objectives_covered`): a value counts when it has its own passage, table row or taxonomy branch. A single sentence, a citation without description, or an item named only as future work does not count.
- **Object of the evidence fields.** `empirical_evidence`, `evidence_critique`, `generalizability` and `defense_validation` are about privacy attacks and privacy findings. Results, limitations or scalability of defences, of analytics or of the review itself do not count there; note them in `note` if relevant.

### Fields

#### 3.2 Review characteristics

| Field | Definition | Values and decision rule |
|---|---|---|
| `review_type` | What kind of secondary study the authors carry out. | `systematic` (states a protocol: databases, search string or period, eligibility criteria, and a selection count) / `scoping-mapping` (a stated search and a descriptive mapping of the literature; the authors' label alone is not enough) / `bibliometric` (analysis of publication metadata) / `narrative` (no reproducible selection method; a search may be mentioned) / `tutorial-overview` (explains a field, synthesis of literature is secondary). Code the dominant type; the authors' own label alone does not decide. |
| `method_transparency` | How far the selection of the reviewed literature can be reproduced. | `none` (no method stated) / `partial` (some of: sources, search terms, period, criteria, counts) / `full` (all of: sources, search terms, period, eligibility criteria, selection counts or flow diagram; each present, however briefly). Only the method that selects the reviewed literature counts; a search that feeds a side analysis (for example a publication count) does not. |
| `n_primary` | Number of documents the review states it includes or analyses. | integer, or `not reported`. Do not count the reference list. If the corpus is mixed (legal, policy, grey literature) or analysed by machine (for example topic modelling), say so in `note`. |
| `scope` | Breadth of the subject. | `smart-meter` (smart meters / AMI / smart-meter data are the subject) / `consumer-side` (home energy, buildings, demand side, with metering data central) / `smart-grid` (grid-wide, metering one part). |

#### 3.3 How privacy is conceptualised (RQ1)

| Field | Definition | Values and decision rule |
|---|---|---|
| `sec_priv_separation` | Whether privacy is treated as distinct from security. | `mixed` (privacy items listed among security items, e.g. under confidentiality, without its own structure) / `separated` (privacy has its own section, taxonomy branch or table, alongside security or, in a review that is not a security review, alongside its other topics) / `privacy-only` (the review is about privacy). |
| `privacy_definition` | Whether the review states what it means by privacy. | `none` / `cited` (adopts a definition or framework as its notion of privacy, e.g. regulation, unlinkability terminology, differential privacy) / `own` (states in its own words what privacy means in the review). A description of risks is not a definition. Differential privacy counts only where the review adopts it as its privacy notion, not where it is explained as one mechanism among others. Record the definition or framework in the evidence column. |
| `analytical_perspective` | The lens through which privacy is analysed. Multi-value, mark the dominant one first. | `system-security` (communication, protocols, access, CIA) / `cryptographic` (encryption, secure aggregation, protocols with proofs) / `data-centric` (what can be inferred from the data, anonymisation, statistical disclosure) / `ml-centric` (models as attack tool or attack surface) / `non-technical` (legal, regulatory, governance, acceptance; the kind is noted in the evidence column). `non-technical` is an addition to `survey_design.md` §7. It is a descriptive label only: the paper does not analyse law or acceptance, and no other field depends on it (§6, point 1). |
| `temporal_resolution` | Whether the review relates privacy risk to the sampling interval of the data. | `not addressed` / `mentioned` (states that resolution matters for privacy) / `differentiated` (names at least two resolutions with different privacy risk or evidence, e.g. sub-minute vs 15-minute and coarser). Effects of resolution on analytics or on data volume do not count. Record the resolutions named. |

#### 3.4 Coverage of the attack side (RQ1, feeds C2)

| Field | Definition | Values and decision rule |
|---|---|---|
| `attack_surfaces` | Which exposed artifacts the review treats as a source of privacy leakage (`survey_design.md` §2). Multi-value. | `data` (individual load data: raw, pseudonymised, anonymised, perturbed) / `aggregate` (aggregates, statistics, derived quantities) / `model` (trained models, parameters, gradients, embeddings) / `none`. A surface counts when the review discusses leakage from that artifact, not when it merely names the artifact. A defence for an artifact (for example differential privacy on a published sum, secure aggregation of model updates) does not by itself show that leakage from it is discussed. A general statement that readings reveal habits counts as `data`. |
| `objectives_covered` | Which privacy objectives the review covers, with the canonical labels of `survey_design.md` §3. Multi-value. | `re-identification-linkage` / `attribute-inference` / `property-inference` / `membership-participation` / `reconstruction-inversion` / `representation-leakage` / `none`. An objective counts when at least one attack of that kind is described with its target (what is inferred) and is treated as a privacy risk. Inference that the review presents only as a useful application (for example customer characterisation) does not count; note it in `note`. A general statement that readings reveal habits is below the threshold. Appliance or activity inference from high-frequency data is recorded separately as `nilm-activity`. NILM is out of scope of the paper (`survey_design.md` §1) and is not analysed; the value only records that a survey discusses it, so that the share of surveys that equate privacy risk with it can be stated (§6, point 3). The label `representation-leakage` is used as listed in §3 until O1 is decided. |
| `objectives_depth` | For each covered objective, how it is treated. | per objective: `mentioned` (named, with or without one example) / `reviewed` (several primary studies described or compared). Written as `attribute-inference:reviewed; re-identification-linkage:mentioned`; empty when `objectives_covered` is `none`. |
| `threat_model` | Whether adversary and access are made explicit. | `none` / `informal` (adversary types named, e.g. utility, third party, eavesdropper; this includes cryptographic behaviour models such as semi-honest, malicious or colluding parties) / `explicit` (all three stated: adversary, access to which artifact, and knowledge or auxiliary information, for the review as a whole or per attack). Parties named only as data processors are `none`. |
| `privacy_subject` | Whose privacy is discussed. Multi-value. | `individual-household` / `group-collective` (neighbourhood, feeder, cohort, population as the party whose information is at risk; a group that serves only as aggregation unit to protect individuals does not count) / `not stated`. |

#### 3.5 Treatment of evidence (RQ1, feeds C3)

| Field | Definition | Values and decision rule |
|---|---|---|
| `empirical_evidence` | Whether the review reports what the reviewed attacks achieved. | `none` (attacks described qualitatively only) / `reported` (datasets, accuracies or similar results quoted for at least some attacks) / `compared` (results put side by side, e.g. a table with dataset and performance columns). |
| `evidence_critique` | Whether the review assesses the quality of that evidence. | `none` / `some` (limitations of individual attack studies noted) / `systematic` (a stated assessment across attack studies: validity, realism, datasets, reproducibility). Record which of the four dimensions of `survey_design.md` §6 are touched. |
| `generalizability` | Whether transfer of privacy findings across datasets, regions, populations or time is discussed. | `not addressed` / `mentioned` (states that findings may not transfer) / `analysed` (compares or assesses results across datasets, regions, populations or periods). |

#### 3.6 Coverage of the defence side (RQ1, feeds C4)

| Field | Definition | Values and decision rule |
|---|---|---|
| `defense_coverage` | How defences are related to attacks. | `none` / `listed` (mechanisms described or classified on their own, or ordered by security goal or grid application) / `mapped` (each mechanism or class is tied to the privacy attack or objective it mitigates). |
| `defense_classes` | Which mechanism classes are covered (`survey_design.md` §7, Stream C). Multi-value. | `differential-privacy` / `aggregation-secure-computation` / `federated-learning` / `synthetic-data` / `obfuscation-load-shaping` / `encryption` / `anonymization` / `policy-regulatory` (regulation or policy presented as a protective measure in a passage of its own) / `none`. |
| `defense_validation` | Whether the review reports if defences were tested against concrete attacks. | `not addressed` / `mentioned` (reports for single studies that a defence was tested against an attack) / `analysed` (assesses across studies whether and how defences were tested). Security proofs, complexity and leakage metrics without an attack do not count. |
| `utility_tradeoff` | Whether the privacy–utility trade-off is discussed, and for which use. | `not addressed` / `generic` (stated in general) / `use-case` (a passage ties a privacy mechanism to the loss it causes in a named grid application). Computation, communication and energy cost are not utility. |
| `grid_applications` | Grid applications the review relates privacy to. Multi-value. | `billing` / `grid-operation` (monitoring, state estimation, forecasting for operation) / `demand-response-flexibility` / `value-added-services` (feedback, analytics, third-party services) / `planning` / `none`. |

#### 3.7 Free text

| Field | Content |
|---|---|
| `stated_gaps` | Research gaps on privacy that the review itself names, in a few words each, with page. |
| `note` | Anything that affects interpretation (for example: only a short privacy section in a broad survey; text partly garbled). |

### Terms the codebook refers to

- The canonical privacy-objective labels are the values listed for `objectives_covered`.
- The four evidence dimensions named under `evidence_critique` are: methodological validity (split design, baselines, class imbalance, target definition, metrics, uncertainty), attack realism (access mode, auxiliary knowledge, observation duration, attacker assumptions), generalizability (households, datasets, regions, time periods, cross-dataset validation) and reproducibility (data, code, preprocessing, configurations, seeds). Name the dimensions touched in `basis`.
- Where the codebook says "evidence column" or `ev_<field>`, that is your `quote`, `page` and `basis`. Where it says "note", use the `note` key.

### How to code

For every field give `value`, `quote` and `page`, and for multi-value fields one quote per listed value in `support`.

- `value`: exactly one of the listed values, or for multi-value fields the applicable values joined by `;` in the listed order (`analytical_perspective`: dominant first). `n_primary` is an integer or `not reported`. `objectives_depth` has the form `attribute-inference:reviewed; nilm-activity:mentioned` and is an empty string when `objectives_covered` is `none`.
- `quote`: one verbatim passage of at most 40 words from which a reader who sees nothing else would accept the value. Copy it exactly as it appears, including hyphenation and spelling; do not paraphrase, do not join passages from different places. For a silent value (`none`, `not addressed`, `not reported`) the quote is an empty string and `page` is null; put where you looked into `basis`.
- `page`: the number of the `[[page N]]` marker the quote stands under.
- `basis`: one sentence, at most 30 words, saying why the passage gives this value under the decision rule, or for a silent value which sections you checked.
- `confidence`: `high`, `medium` or `low`. Use `low` whenever the choice between two values was close, and name the other value in `basis`.
- `stated_gaps`: research gaps on privacy that the review itself names, each a few words, with page; an empty list if none.
- `flags` may contain `text_incomplete` (the extracted text is clearly cut or unreadable) and `columns_interleaved` (two-column text is interleaved so that quotes may not match the PDF).

Do not let one field decide another: judge each field from its own passage.

### Output

Return one JSON object and nothing else:

```json
{
  "fields": {
    "review_type": {"value": "...", "quote": "...", "page": 2, "basis": "...", "confidence": "high"},
    "method_transparency": {"value": "...", "quote": "...", "page": 2, "basis": "...", "confidence": "high"},
    "n_primary": {"value": "38", "quote": "...", "page": 2, "basis": "...", "confidence": "high"},
    "scope": {},
    "sec_priv_separation": {},
    "privacy_definition": {},
    "analytical_perspective": {"value": "cryptographic;data-centric", "support": [{"value": "cryptographic", "quote": "...", "page": 4}, {"value": "data-centric", "quote": "...", "page": 3}], "basis": "...", "confidence": "medium"},
    "temporal_resolution": {},
    "attack_surfaces": {},
    "objectives_covered": {},
    "objectives_depth": {},
    "threat_model": {},
    "privacy_subject": {},
    "empirical_evidence": {},
    "evidence_critique": {},
    "generalizability": {},
    "defense_coverage": {},
    "defense_classes": {},
    "defense_validation": {},
    "utility_tradeoff": {},
    "grid_applications": {}
  },
  "stated_gaps": [{"gap": "...", "page": 19}],
  "flags": [],
  "note": "..."
}
```

Every field object has the keys shown for `review_type`; the multi-value fields (`analytical_perspective`, `attack_surfaces`, `objectives_covered`, `privacy_subject`, `defense_classes`, `grid_applications`) have `support` instead of `quote` and `page`. `note` is at most two sentences on anything that affects interpretation, or an empty string.

---

## USER (per paper)

Extract the codebook fields from this paper.

Title (from the record): {title}
Year (from the record): {year}

Full text:
{fulltext}
