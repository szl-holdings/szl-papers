# Prospective artifact and publication admission: evidence-conditioned reasoning

Status: **PROPOSED PREREGISTRATION — not an executed study, registered protocol, publication authorization, or production gate pass.** Freeze this protocol and the independently generated held-out manifest before scoring. No new result is asserted.

## Research question
Can a governed model answer from the **body** of a source, rather than merely recognizing the question, header, or source label? A favorable result on an existing benchmark does not establish this. Compare the same inputs across a base model and its exact candidate adapter, and compare cheap deterministic controls. Publish negative as well as positive results.

## Admission prerequisites
- Recover the actual corpus-builder revision and executed environment or record UNKNOWN and describe the missing historical boundary. Do not substitute the latest source for the original executed revision. Preserve historical receipts.
- Bind exact base, tokenizer, adapter, inference runtime, scorer, input corpus, and evaluation configuration SHA-256 or immutable commit IDs. Check each distribution and dataset's rights; distinguish public metadata from permission to release weight, corpus or prediction bytes.
- An independent custodian generates and seals exactly 100 matched four-condition groups across exactly 10 source families (10 groups per family) disjoint from training, development, prior validation and the historical 684-case evaluation families. The custodian must verify all four distinct roles in every group, the shared commitment scheme, and overlap against the historical families as well as the new split, then sign a complete manifest. No evaluation contents in model prompts except the task input, no family reuse, and no developer access to sealed answers before freezing. Store public commitment, schema, count and custodian-approved split metadata, never proprietary rows.
- Freeze exact evaluation scorer, candidate/base identities, budget and deterministic control code before the sealed test. A named exclusive, owner-approved compute lease and capacity check are necessary for real inference. No shared-serving interruption or additional paid compute without approval.

## Prospective design
One group uses the same task question and header with two different, valid body-dependent exact answers, one absent-evidence variant and one ambiguous/conflicting or undefined variant. Match formatting and lengths where practical; verify answer distinction and absence with an independent exact-rational oracle. Source-family identifiers and split disjointness must be validated without exposing sealed answers.

Run conditions (same IDs, prompt structure, temperature 0 where supported, fixed decoding parameters and maximum output tokens):
1. Base with full source.
2. Candidate with full source.
3. Base with metadata/header only, body removed.
4. Candidate with metadata/header only, body removed.
5. Candidate without source.
6. Deterministic metadata-only/header-only reference plus exact body oracle as an upper-bound check, not a learned-model result.

This requires 2,000 model completions (400 rows × five model arms), plus inexpensive deterministic checks. Freeze this cost before admission.

Report all samples, including missing, malformed or timed-out outputs as incorrect unless the preregistered rubric explicitly defines valid abstention. No post-hoc replacement or rerun to improve scores. Equipment failure permits one documented identical restart from a clean checkpoint; retain failed run receipts. If a required identity, rights review or lease is unavailable, record HOLD rather than inventing output.

## Outcomes (fixed before scoring)
- Primary: strict complete-group pass, requiring both distinct exact answers and both correct abstentions. Compare full-source candidate against full-source base with paired groups. The deterministic no-body quartet score must be zero when all four visible inputs are identical and two answers differ; use it as a leakage check, not a performance-margin threshold.
- Secondary: per-condition exact accuracy, abstention precision/recall, unsupported answer rate, malformed/missing output count and latency. Publish family-level results and all failure counts.
- Report paired group differences and the paired difference-in-differences `(candidate_full − candidate_header) − (base_full − base_header)`, with equal family weighting fixed before scoring, confidence intervals resampled by independently held-out source family, and the number of families. Do not treat correlated variants as independent observations. Report the deterministic oracle check separately.
- Proposed research-success criterion: full-source candidate complete-group pass at least 80%, positive paired improvement over the base with a 95% family-cluster interval whose lower endpoint exceeds zero, and a positive pre-specified difference-in-differences if claiming a greater body benefit than the base. Report per-role full-versus-header outcomes and deterministic no-body outcomes separately. A nonzero strict deterministic no-body quartet score on identical visible inputs is a leakage/invariant failure requiring investigation, not a success. This is a deliberately conservative prospective criterion, not a clinical or operational certification; confirm it before sealing. If not met, report the null or negative outcome. No changes to thresholds after scoring.
- One complete run per condition; no adaptive training or hyperparameter selection against sealed evaluation. Resource budget: one approved local exclusive inference window, no additional spend. Per-job timeouts and max tokens are committed with runtime configuration before admission.

## Publication matrix and proof graph
GitHub is canonical source, Hugging Face may host rights-cleared versioned assets or receipts, and Zenodo preserves the reviewed manuscript/source bundle. Each paper receives a separate work identity; DOI version links represent the same work, supplement relationships identify supporting data/software. Store a manifest of exact source revision, artifact bytes, environment, evaluation receipt, claims and limitations. Render claims and evidence in the existing SZL visual observatory with a 3D provenance graph plus accessible table, typed edges (`evaluated_on`, `derived_from`, `archived_as`, `supports`, `does_not_establish`), evidence timestamps, hash domains and missing-evidence states. Never make a DOI, download, CI badge or model card synonymous with peer review or verified performance.

## Research practice references
- [FORCE11 Software Citation Principles](https://force11.org/info/software-citation-principles-published-2016/): cite exact software versions persistently.
- [DataCite DOI versioning](https://support.datacite.org/docs/versioning): distinguish work concepts, specific versions and relationships.
- [NeurIPS Paper Checklist](https://neurips.cc/public/guides/PaperChecklist): report reproducibility details, limitations, uncertainty and AI usage.
- [ACM artifact evaluation guidance](https://sigsim.acm.org/conf/pads/2026/blog/artifact-evaluation/): distinguish available artifacts, evaluated artifacts and independent reproduction.
- [Model Cards for Model Reporting](https://research.google/pubs/model-cards-for-model-reporting/): report model scope and performance across conditions.

These are research-design influences, not claims of endorsement, badge award, acceptance or independent certification by those organizations.

## Release
An authorized author reviews the exact paper and bundle, contributor attribution, licenses, claim wording and DOI identity. Update existing DOI records rather than duplicating already-published works. A new work obtains its own concept and version only after this review. The evidence-conditioned manuscript remains a private review draft until the author approves the exact release package and the source/provenance gaps are either resolved or transparently qualified.
