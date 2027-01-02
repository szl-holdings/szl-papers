# Zenodo Deposit Plan — P5 (Four Losses and a Null)

Status: **published Zenodo preprint, not peer reviewed.** The existing version was published on 2026-12-04 as [10.5281/zenodo.24841935](https://doi.org/10.5281/zenodo.24841935) (concept DOI [10.5281/zenodo.24841934](https://doi.org/10.5281/zenodo.24841934)). The repository publication record pins version 1.0.0, the 15-page archived PDF, SHA-256 `c647088d5b2e7d5c48f230ea7b33655de078ccd5e12750fbed833e5bc166b1ce`, and [the corresponding GitHub release](https://github.com/szl-holdings/szl-papers/releases/tag/frontier-negative-results-v1.0.0). These are historical archive facts, not a new provider readback or arXiv submission. Do not mint a duplicate DOI.

## Historical package checklist (planned deposit bundle)

The checklist is retained for context; consult the actual archived file inventory and checksums before relying on it.

1. Compiled PDF of `main.tex` (compile with `tectonic main.tex` or pdflatex×2).
2. `main.tex` source.
3. The [three public JSON receipts](https://zenodo.org/records/24841935) use these deposited filenames.
   - `receipts_r19b_gates.json`
   - `receipts_r19b_train_receipt.json`
   - `receipts_posthoc3_gates.json`
4. `sha256sums.txt` covering every deposited file.
5. `ARXIV_METADATA.md` (citation metadata).
6. A release manifest (this file, dated).

## Metadata

- **Creator:** Lutar, Stephen P. Jr. (ORCID 0009-0001-0110-4173)
- **Title:** Four Losses and a Null: A Receipt-Native, Pre-Registered Audit of Small-Model SFT and Post-Hoc Selective Answering
- **Type:** Preprint (not peer reviewed)
- **License:** CC-BY-4.0
- **Keywords:** negative results; selective prediction; abstention; LoRA; SFT; pre-registered gates; receipts; model governance
- **Related identifiers:**
  - [Deposited receipt files](https://zenodo.org/records/24841935)
  - Program umbrella concept DOI: 10.5281/zenodo.19944926
  - Confabulation-floor receipts: 10.5281/zenodo.24043620, 10.5281/zenodo.24043622
  - Evidence-typed governance preprint: 10.5281/zenodo.21332317 (concept 10.5281/zenodo.21332316)

## Existing archive verification (owner or desktop-app session)

1. Verify the published version DOI, archived file inventory, and stored PDF SHA-256 against the publication record. Do not silently replace the archived bytes.
2. For a later arXiv candidate, compile the exact source and measure the resulting PDF page count; check for overfull boxes and undefined references. The historical Zenodo build was 15 pages, not the pre-build estimate of 25.
3. Cite the existing version DOI in the paper index and any outreach, keeping Zenodo publication distinct from arXiv posting and peer review.
4. Consider a new Zenodo version only if the manuscript or deposited files change and an owner-approved versioning decision has been made. No new deposit is required to cite the published record.
5. Preserve the original publication receipt, DOI and checksums; record any future archive verification or new version separately.

## Honesty gates (for any future submission or new version)

- [ ] PDF compiles clean; page count recorded in the receipt.
- [ ] Check the r19b evaluation in Table 2 against `receipts_r19b_gates.json`, the posthoc3 gates in Table 3 against `receipts_posthoc3_gates.json` and the training details in Appendix B against `receipts_r19b_train_receipt.json`. Identify the r15, r16 and r18 figures as campaign summaries.
- [ ] The r19b rank/alpha discrepancy stays disclosed in §5.4.
- [ ] No arXiv identifier is implied anywhere until arXiv submission actually happens.
