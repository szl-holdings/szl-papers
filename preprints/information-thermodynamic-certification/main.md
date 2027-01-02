# The Information-Thermodynamic Certification: Landauer, Bekenstein, and PAC-Bayes as One Principle

**Stephen P. Lutar Jr.**
SZL Holdings, North Salem, NY · ORCID 0009-0001-0110-4173 · stephen@szlholdings.com

*Unreviewed repository correction, 2 January 2027. The DOI below identifies
the earlier deposited version. These revisions have not been deposited.*

**DOI:** [10.5281/zenodo.24025920](https://doi.org/10.5281/zenodo.24025920) — published on Zenodo, 2026-11-06.

---

## Abstract

What does it cost to justify a decision? Erasing a bit dissipates heat
under specified physical conditions. A risk estimate depends on a sampling
model, and a code has constraints on lengths or distances. We compare those
quantities and identify the measurements needed for each. Their units and
assumptions differ. The phrase “one principle” in the title denotes a
design heuristic. No single inequality or implementation enforces them all.

**Keywords:** Landauer principle; Bekenstein bound; PAC-Bayes; information
theory; thermodynamics of computation; model certification; governed AI

---

## 1. Which quantity is bounded?

| Setting | Quantity and direction | Conditions |
|---|---|---|
| Landauer | Mean heat to the bath ≥ k_B T ln 2 | Ideal reset of one unbiased bit in a symmetric memory with an isothermal bath |
| Bekenstein | S/k_B ≤ 2πRE/(ℏc) | Entropy of a complete, bounded, weakly gravitating system of energy E and enclosing radius R |
| PAC-Bayes | R(Q) ≤ R̂_S(Q) + √((KL(Q‖P) + ln(2√n/δ))/(2n)) | Hypothesis distributions, sample-independent prior, bounded loss, i.i.d. examples, n ≥ 8 |
| Hoeffding | Pr(R − R̂ ≥ t) ≤ exp(−2nt²) | Fixed predictor, independent [0,1] losses, t > 0 |
| Kraft | Σᵢ D^(−ℓᵢ) ≤ 1 | Prefix-free code with lengths ℓᵢ in an alphabet of size D ≥ 2 |
| Singleton | d ≤ n − k + 1 | Linear [n,k,d] block code with minimum Hamming distance d |

## 2. Heat and entropy

Landauer's bound concerns a physical reset. It does not establish that a
receipt log will reveal an edit. To check a log, a verifier needs an
independently retained reference and a specified verification procedure.
Bekenstein's bound limits dimensionless entropy under physical assumptions.
Neither the radius nor the energy in that inequality can be inferred from
a summary of model behaviour. No such measurements were made here.

## 3. Statistical certificates

With probability at least 1−δ over the evaluation sample, the PAC-Bayes
row holds simultaneously for posteriors Q with finite KL relative to P,
for 0 < δ < 1 and loss in [0,1]. R̂_S and R average over hypotheses drawn
from Q. The prior and posterior live on the same hypothesis set. Two
models can produce identical outputs on the sample while their selection
incurs positive complexity. The [corrected derivation](../free-energy-certification/main.md)
uses Maurer's PAC-Bayes-kl inequality and Pinsker's inequality. A separate
linear Gibbs objective admits a free-energy identity.

For Hoeffding, fix the predictor independently of the probes. Taking
t = √(ln(1/δ)/(2n)) converts the tail probability into a one-sided
confidence bound. Searching for a predictor on those probes requires a
selection correction. At [04f904ec](https://github.com/szl-holdings/lutar-lean/blob/04f904ecd5683753a481ab2b1ded69ac01a7a661/Lutar/PACBayes.lean)
both probabilistic wrappers rely on a local `MomentSubGaussian` axiom
whose bounded-gap premise is insufficient. We rely on the cited statistical
results. The arithmetic code cannot verify the sampling protocol.

## 4. Two distinct coding questions

Kraft counts the fraction of a prefix tree occupied by codewords. For a
binary code, lengths 1, 2, 2 exhaust the tree. Singleton instead bounds
the distance between different fixed-length words. For n = 10 and k = 6
the bound gives d ≤ 5. Recovering from every pattern of four erasures
requires d ≥ 5. An upper bound or the subtraction 10 − 6 alone cannot
establish recovery. An evaluation code with ten distinct field points
achieves this by uniqueness of degree-below-six interpolation.

## 5. Admission policy

For positive weights summing to one, Λ_w(x) = Πᵢ xᵢ^wᵢ vanishes if any
score is zero. Ignored axes need an explicit veto if failures must block
admission. The arithmetic is advisory. Unconditional uniqueness
(Conjecture 1) was refuted as stated.

For **equal** weights, an equalizing transfer between two coordinates
weakly increases their product. The historical Lean proof covers this
two-axis comparison. The [n-axis premise and direction](../schur-concavity-physics/main.md#1-the-transfer-calculation)
in the cited revision require correction. Unequal fixed weights can reverse
the comparison. No statistical or thermodynamic inequality establishes
how a policy should trade off these scores.

## 6. Evidence needed for use

For an actual risk claim, report the sampling plan, loss, predictor or
posterior, prior, sample size and confidence budget. A coding claim needs
a code specification and evidence for the relevant distance or prefix
property. A physical claim needs a measured physical system. A receipt
can record the inputs to each check. No joint implementation, signed
receipt or empirical device result is claimed here.

## References

1. Landauer, R. (1961). Irreversibility and heat generation in the computing process. IBM J. Res. Dev. 5(3).
2. Bekenstein, J. D. (1981). [Universal upper bound on the entropy-to-energy ratio for bounded systems](https://doi.org/10.1103/PhysRevD.23.287). Phys. Rev. D 23, 287.
3. Maurer, A. (2004). [A Note on the PAC-Bayesian Theorem](https://arxiv.org/abs/cs/0411099), Theorem 5.
4. Germain, P. et al. (2016). [PAC-Bayesian Theory Meets Bayesian Inference](https://arxiv.org/abs/1605.08636). NeurIPS.
5. Hoeffding, W. (1963). Probability inequalities for sums of bounded random variables. JASA 58.
6. Kraft, L.G. (1949). A device for quantizing, grouping, and coding amplitude-modulated pulses. MIT MS thesis.
7. Singleton, R.C. (1964). Maximum distance q-nary codes. IEEE Trans. Inf. Theory 10.
