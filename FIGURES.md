# Figures at SZL Papers

**Investor summary.** Every paper in this corpus now builds to PDF in
CI, and paper figures are drawn only from measured, receipted data.
Each graph cites the governance receipt it was computed from: no
projections, no simulated results, no marketing curves.

**For developers.**

- Shared figure kit: `figurekit/szl-figures.sty` (Okabe-Ito
  colorblind-safe palette, pgfplots presets: `szl`, `szlbar`,
  `szlhbar`, `szlline`).
- Style guide: `figurekit/STYLE.md`.
- Committed measurement data with receipt citations:
  `figurekit/data/`.
- Build: `.github/workflows/build-papers.yml` compiles every
  `main.tex` in the corpus fail-closed and uploads the PDFs as
  artifacts.

To build a paper locally from its directory:

```
TEXINPUTS=".:<repo-root>/figurekit:" pdflatex ./main.tex
```

The TEXINPUTS entries are deliberately non-recursive: the paper
directory comes first, then `figurekit/` (for `szl-figures.sty`), then the
system defaults. A recursive workspace entry would let one paper's
`main.aux` shadow another paper's inputs during multi-paper builds.

To add a figure to a paper: use the kit styles, plot only committed
receipted values, cite the receipts in the caption, and add the values
to `figurekit/data/` if they are new.

**Status.** The Ouroboros preprint carries the first measured-evidence
figures (Appendix A). The remaining preprints adopt the same kit
figure-by-figure as their measured evidence lands; no figure is added
without a receipt behind it.