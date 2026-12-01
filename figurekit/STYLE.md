# SZL Figure Style (figurekit v1)

How SZL papers draw graphs. Distilled from studying how leading labs
present measured results on arXiv, then adapted to the estate honesty
doctrine: **measured values only, every figure cites its receipts.**

## 1. Palette: Okabe-Ito, colorblind-safe

Modern scientific figures converge on the Okabe-Ito palette because it
is colorblind-safe and prints acceptably in grayscale. `szl-figures.sty`
defines it as `szlblue`, `szlorange`, `szlgreen`, `szlred`,
`szlpurple`, `szlsky`, `szlyellow`, `szlgray`. Never use raw RGB
values in a paper figure.

## 2. Typography

Sans-serif axis labels, small tick labels, bold small titles. Captions
are self-contained: a reader who sees only the caption and the figure
must understand the claim and its evidence.

## 3. Chart choices (leader practice)

- Counts and section scores: bars (horizontal bars when category names
  are long).
- Measured series: points for every measurement, never a smoothed line
  without the points.
- No dual axes, no 3D, no pie charts, no chartjunk.
- Log scale only with an explicit note in the caption.
- Direct labeling beats a legend where space allows.

## 4. Evidence discipline (estate rule, non-negotiable)

Every plotted value must be a recorded governance receipt. The caption
cites the receipt identifier (SHA-256, wave-logs commit, or Actions run
id). The exact plotted values are committed under
`figurekit/data/`. No projections, no extrapolations, no simulated
data in paper figures. Uncertainty is shown, never hidden.

## 5. Reproducibility

All figures compile from committed sources in CI
(`.github/workflows/build-papers.yml` compiles every paper in the
corpus and uploads the PDFs as artifacts). A figure that does not
compile from committed data does not ship.

## 6. Provenance

AI-assisted figure drafting is disclosed in the paper (appendix
provenance paragraph) and in the repository. The author signs off
before any arXiv submission.
