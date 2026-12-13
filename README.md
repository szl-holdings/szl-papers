<!--
  szl-papers README — investor-readable rewrite · 2026-06-30
  Honesty doctrine LOCKED. Sign-off: Stephen Lutar <stephenlutar2@gmail.com>
  DCO + Conventional Commits.
-->

# SZL Papers

<!-- szl:header v1 -->
<!-- Native identity: szl-brand@4309f6fce89179331b0b3ed8c99494e76c5be256; Orbit v2 icon. -->
<p>
  <a href="https://github.com/szl-holdings">
    <img src="https://raw.githubusercontent.com/szl-holdings/szl-brand/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/logos/orbit-v2/suite/szl-icon-32.svg" alt="SZL Holdings — Orbit v2" width="32" height="32" />
  </a>
</p>

**Control before action. Evidence after.**

[Product](https://a-11-oy.com) · [Proof](https://a11oy.net) · [GitHub organization](https://github.com/szl-holdings)
<!-- /szl:header -->

**The published research behind SZL's governance math** — preprints, thesis lineage, open bounty problems, and prior-art disclosures.

[![Doctrine v11 LOCKED](https://img.shields.io/badge/Doctrine-v11_LOCKED-d4a444.svg)](https://github.com/szl-holdings/lutar-lean)
[![Concept DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.19944926-01696F.svg)](https://doi.org/10.5281/zenodo.19944926)
[![Λ uniqueness](https://img.shields.io/badge/%CE%9B-Conjecture_1_disproved_%C2%B7_Theorem_U_conditional-B79BD6.svg)](https://github.com/szl-holdings/lutar-lean/blob/main/BOUNTY.md)
[![SLSA L1](https://img.shields.io/badge/SLSA-L1_honest-green.svg)](https://slsa.dev)
[![DCO](https://img.shields.io/badge/DCO-required-orange.svg)](https://developercertificate.org)

> **Source-only readiness disclosure (NON-NORMATIVE).** The historical locked-registry
> summaries below are not a publication or runtime-readiness certificate. **v26/P3
> remains on hold**, preserved as repository source and outside the current two-paper
> arXiv wave. The [exact claim contract](metadata/locked-claim-contract.json) records
> **EXCEEDS** for F1/F7/F11/F18, **PARTIAL** for F4/F22, and **MARGINAL** for F12/F19:
> these are draft paper-wording comparisons with pinned Lean evidence, not findings
> that the formulas are false. Passing schema, anchor, or hash checks does not replay
> Lean or establish runtime refinement, empirical validity, or publication approval.
> The claims harvest is partial; the Zenodo metadata check is currently report-only.
> See the [readiness review note](reviews/source-readiness-disclosure.md) for scope,
> unresolved owner decisions, and the separate lifecycle/DOI-identity decision under
> the [deposit policy](ZENODO_DEPOSIT_POLICY.md). No hold or authority field is changed.

---

## Scope and data boundary

This repository contains preprints, thesis source versions, open mathematical challenges, and prior-art disclosures. Its source-only readiness disclosure is non-normative. Clinical scope and data acceptance are unstated: non-clinical status, patient data, PHI, and synthetic-only handling are UNKNOWN.

## What this is

Each AI-governance claim published in this repository traces to a versioned, machine-checked source. This repository is that paper trail: the preprints, thesis versions, and open problems that underpin the proof backbone.

The repository preserves 26 thesis source versions (v1 through v26). The public Zenodo concept DOI **[10.5281/zenodo.19944926](https://doi.org/10.5281/zenodo.19944926)** currently resolves to the published v21 record ([10.5281/zenodo.20490218](https://doi.org/10.5281/zenodo.20490218)); v22–v26 are repository source versions and must not be described as separately DOI-published until matching Zenodo records exist.

---

## Contents

| Directory | What it is |
|---|---|
| [`preprints/puriq/`](preprints/puriq/) | PURIQ preprint — formal specification of the Λ trust aggregator |
| [`thesis/ouroboros/`](thesis/ouroboros/) | Ouroboros thesis — the full governance substrate, 26 versions |
| [`bounty/`](bounty/) | Open mathematical challenges — characterize uniqueness under weaker conditions |
| [`prior-art/`](prior-art/) | Prior-art disclosures for IP protection |

---

## The thesis in brief

SZL's core thesis: AI governance should produce **cryptographic receipts** — not dashboards — and the trust math behind those receipts should be **machine-checked in a proof kernel**, not claimed in marketing copy.

**Latest version:** v26 — *Governed Post-Determinism (GPD), Locked-Eight Edition*

Key milestones:
- **8 formulas in the locked-proven registry** at proof snapshot `5cfaf9a3b55fd75e8a2a1197502a93dd8ca68be3`: receipt replay, DAG acyclicity, FIFO ordering, ledger conservation, bounded coupling, Reed–Solomon recovery, entropy budget, append-only monotonicity. The distinct frozen Doctrine-v11 count baseline is `c7c0ba17` (749/14/163).
- **~185 theorems** machine-checked across Waves 11–23 (CI-green, not in the locked 8).
- **Λ uniqueness:** Conditional uniqueness is proven axiom-free (Theorem U). **Conjecture 1 is machine-checked false and disproved as stated**; its counterexample is published.
- **Open bounty:** Characterize or prove uniqueness under weaker conditions. See [`bounty/`](bounty/).

Full proof library and commit history: **[szl-holdings/lutar-lean](https://github.com/szl-holdings/lutar-lean)**

---

## Honest proof status

| Tier | Count | What it means |
|---|---|---|
| **Published locked registry** | **8** — F1, F4, F7, F11, F12, F18, F19, F22 | Proof terms checked at snapshot `5cfaf9a3…`; registry count is exact. Release audit must capture per-declaration `#print axioms` output. |
| **Machine-checked (experimental)** | ~185 | CI-green across Waves 11–23. Real work, honest stage. Not in the locked count. |
| **Open questions** | 2 | Weaker-condition Λ uniqueness and Khipu BFT safety (Conjecture 2). Conjecture 1 itself is disproved as stated. |

The non-normative [v26 locked-claim contract](metadata/locked-claim-contract.json)
binds the manuscript bytes and review verdicts to the exact `lutar-lean` source
revision, 24 carrier declarations, kernel-emitted axiom sets, workflow run, and
artifact-member digest. Its validator preserves explicit false authority fields:
it is not a manuscript correction, proof of runtime refinement, publication,
deployment, or claim promotion.

---

## Published synthetic evidence datasets

- **[A9 synthetic scorer challenge: original known-good and always-pass failure receipts](https://doi.org/10.5281/zenodo.24705786)** — SZL Holdings, 2026-12-03, Zenodo, CC0 1.0. This manually deposited dataset preserves original synthetic receipts and their checksums; it is not a joint paper or evidence of biological validation. [Verified record and archive hashes](metadata/zenodo/manual_records.json).

---

## Cite this work

```bibtex
@misc{szl2026governed,
  title  = {Governed Post-Determinism: A Proof-Backed Substrate for Consequential AI},
  author = {Lutar, Stephen P.},
  year   = {2026},
  doi    = {10.5281/zenodo.19944926},
  url    = {https://doi.org/10.5281/zenodo.19944926}
}
```

---

**[SZL Holdings](https://a-11-oy.com)** · Apache-2.0 code · CC BY 4.0 papers · Concept DOI [10.5281/zenodo.19944926](https://doi.org/10.5281/zenodo.19944926)

<sub>No production ATO claimed · repository-scoped SLSA L1 · Λ = Conjecture 1 (advisory, not a theorem) — the original unconditional uniqueness statement is disproved as stated (machine-checked counterexample published; conditional Theorem U holds) · Not affiliated with Defense Unicorns</sub>

Estate on Hugging Face: models, datasets and Spaces are published under the [SZLHOLDINGS](https://huggingface.co/SZLHOLDINGS) org.

## What this is NOT

- v26/P3 remains on hold as repository source and is outside the current two-paper arXiv wave.
- v22–v26 must not be described as separately DOI-published until matching Zenodo records exist; the concept DOI currently resolves to the published v21 record.
- Locked-registry summaries are not publication or runtime-readiness certificates.
- Passing schema, anchor, or hash checks does not replay Lean or establish runtime refinement, empirical validity, or publication approval.
- EXCEEDS, PARTIAL, and MARGINAL results compare draft paper wording with pinned Lean evidence; they are not findings that the formulas are false.
- The claims harvest is partial, and the Zenodo metadata check is report-only.

## License

CC-BY-4.0 — see [LICENSE](LICENSE).
