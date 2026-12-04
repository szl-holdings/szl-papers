# Zenodo Deposit Plan — P5 (Four Losses and a Null)

Status: **prepared, not deposited.** The deposit is executed only by the owner-held Zenodo credential. Until a DOI exists, do not represent this manuscript as posted.

## Package contents (deposit bundle)

1. Compiled PDF of `main.tex` (compile with `tectonic main.tex` or pdflatex×2).
2. `main.tex` source.
3. The three public headline receipts from the companion dataset:
   - `receipts/r19b_gates.json`
   - `receipts/r19b_train_receipt.json`
   - `receipts/posthoc3_gates.json`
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
  - Companion dataset: `SZLHOLDINGS/frontier-negative-results-2026-12` (Hugging Face, MIT)
  - Program umbrella concept DOI: 10.5281/zenodo.19944926
  - Confabulation-floor receipts: 10.5281/zenodo.24043620, 10.5281/zenodo.24043622
  - Evidence-typed governance preprint: 10.5281/zenodo.21332317 (concept 10.5281/zenodo.21332316)

## Steps (owner or desktop-app session)

1. Compile and page-check the PDF (expect ~25 pp; no overfull boxes, no undefined references).
2. Create a new version under the estate's Zenodo author profile; upload the bundle; mint the version DOI; record the concept DOI.
3. Add the version DOI to `PAPERS_INDEX.md` in the arXiv-preprints section (not the published-papers table until a human review pass).
4. Optionally cross-list the DOI as related identifier on the umbrella concept record.
5. Receipt the deposit (DOI + checksums) to the wave-logs chain and the estate ledger.

## Honesty gates (do not deposit without)

- [ ] PDF compiles clean; page count recorded in the receipt.
- [ ] All numbers in the manuscript match the published receipts exactly (spot-check Table 2 against `r19b_gates.json` and Table 3 against `posthoc3_gates.json`).
- [ ] The r19b rank/alpha discrepancy stays disclosed in §5.4.
- [ ] No arXiv identifier is implied anywhere until arXiv submission actually happens.
