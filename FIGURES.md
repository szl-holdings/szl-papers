# Figures at SZL Papers

**Investor summary.** CI attempts a PDF build for each paper. The public census figures cite a
linked source. The training and inference figures identify the internal
measurements reported by the author; their primary files are not included.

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
TEXINPUTS=".:<repo-root>/figurekit:" pdflatex main.tex
```

To add a figure to a paper: use the kit styles, plot only committed
receipted values, cite the receipts in the caption, and add the values
to `figurekit/data/` if they are new.

**Status.** The Ouroboros preprint carries the first measured-evidence
figures (Appendix A). The remaining preprints adopt the same kit
figure-by-figure as their measured evidence lands; no figure is added
without a receipt behind it.
