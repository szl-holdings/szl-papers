# Figures at SZL Papers

**Investor summary.** The build selects 12 of the 13 manuscript entry points. The corpus-v18 scaffold has no tracked chapter files. CI reports the missing sources and will build the scaffold when its chapter directory exists. The source for the census figures is [public](https://github.com/szl-holdings/.github/issues/606#issuecomment-7265688002). The training and inference figures identify the internal
measurements reported by the author. The primary files for these two series are unavailable here.

**For developers.**

- Shared figure kit: `figurekit/szl-figures.sty` (Okabe-Ito
  colorblind-safe palette, pgfplots presets: `szl`, `szlbar`,
  `szlhbar`, `szlline`).
- Style guide: `figurekit/STYLE.md`.
- Committed measurement data with receipt citations:
  `figurekit/data/`.
- Build: `.github/workflows/build-papers.yml` compiles every in-scope
  `main.tex` fail-closed and stores PDFs using their full manuscript paths.
  This preserves both distinct v24 manuscripts.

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
