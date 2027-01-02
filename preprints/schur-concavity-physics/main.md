# Schur-Concavity as a Falsifiable Physics Prediction: The Robin Hood Lemma Applied to Navier-Stokes Regularization

**Stephen P. Lutar Jr.**
SZL Holdings, North Salem, NY · ORCID 0009-0001-0110-4173 · stephen@szlholdings.com

*Unreviewed repository correction, 2 January 2027. The DOI below identifies
the earlier deposited version. These revisions have not been deposited.*

**DOI:** [10.5281/zenodo.24025922](https://doi.org/10.5281/zenodo.24025922) — published on Zenodo, 2026-11-06.

---

## Abstract

A transfer from a larger to a smaller coordinate can increase the
equal-weight geometric mean at a fixed sum. We show exactly what the
two-coordinate Lean result establishes and why an earlier n-axis
declaration cannot support the broader claim. We then propose a
separate experiment on stress balance and wave lifetime. The conjectured
link between those quantities requires physical evidence.

**Keywords:** Schur-concavity; Lean; Navier-Stokes; acoustoelasticity;
topological protection; falsifiable prediction; governed AI

---

## 1. The transfer calculation

Let a ≥ b ≥ 0 and 0 ≤ t ≤ a−b. The transfer to (a−t,b+t) preserves
the sum, and the change in product is

> (a−t)(b+t) − ab = t(a−b−t) ≥ 0.

Taking square roots preserves the inequality. This is the equal-weight
two-axis comparison in `lambda_two_axis_schur_concave` at the
[reviewed revision](https://github.com/szl-holdings/lutar-lean/blob/0629e96e037b1fc2700bbae7a2295942511502c9/Lutar/Lambda/SchurConcave.lean).
The corresponding n-axis declaration there was an **axiom**. Counting
proof placeholders misses assumptions introduced this way.

For ordinary majorization, y majorizes x when the descending prefix sums
of y dominate those of x and their totals are equal. Then the equal-weight
geometric means satisfy G(y) ≤ G(x). For example, take

| Vector | Prefix sums in descending order | G |
|---|---|---|
| y = (1, 1/2, 0) | 1, 3/2, 3/2 | 0 |
| x = (1/2, 1/2, 1/2) | 1/2, 1, 3/2 | 1/2 |

The reversed conclusion would require 1/2 ≤ 0. The old Lean predicate
compared sums on **the same subset** for every subset. Singletons then
give coordinatewise dominance and equal totals force equality. Consequently
this pair diagnoses the intended direction but cannot satisfy that old
premise. It gave no information on unequal vectors.

For a direct mathematical argument, suppose x = Dy for a doubly stochastic
matrix D. For positive y, Jensen's inequality gives
ln xᵢ ≥ Σⱼ Dᵢⱼ ln yⱼ. Summing over i and using the column sums gives
G(x) ≥ G(y). If any entry of y is zero, G(y) = 0 and the result follows
from nonnegativity. This argument concerns equal weights.

Fixed weights (3/4, 1/4) give Λ(1,1/4) = 1/√2, whereas the equalized
pair (5/8,5/8) scores only 5/8. Ordinary Schur-concavity requires
permutation symmetry, which these fixed unequal weights lack.

## 2. Aero-FF and Navier-Stokes regularization — HYPOTHESIS

The Aero-FF hypothesis (Barnard, Molecular Audio Canada) claims that physical
fluid channels undergo acoustoelastic mode conversion under extreme localized
stress, launching a topologically protected helicoidal Rayleigh surface wave
that regularizes 3D vorticity. The 4-step pathway:

1. **Stress** (Murnaghan): ρ₀vL² = λ+2μ − [(7λ+10μ+2A+10B+6C)/(3λ+2μ)]σ
2. **Strain** (Poisson): ε_θθ = −ν(σ/E_eff)
3. **Kinetic energy** (EP): G = 2/(1−|R|²)
4. **Forced acceleration** (Chern): Cₙ = m, L_ph = mℏ

These relations are proposed modelling assumptions. In particular,
holding S = 2A + 10B + 6C fixed leaves the third-order contribution in
step 1 unchanged. There is no term in that expression which distinguishes
two partitions of S. A stability effect would require another mechanism.

## 3. A measurable hypothesis

For nonnegative contributions and S > 0 let x = (2A,10B,6C)/S. Then
Σ xᵢ = 1. By AM–GM, G(x) ≤ 1/3, with equality only when the three
**contributions** coincide. The index is undefined for S = 0, and signed
contributions require a different model. This comparison gives no ordering
of wave lifetimes.

**HYPOTHESIS.** At a common S, a device with more balanced contributions
has a longer mean wave lifetime under a fixed perturbation protocol. The
premise that a device can realize these conditions also needs testing.

## 4. Experimental design

Choose realizable compositions before observing lifetimes. Compare a
balanced condition and a specified concentrated condition at matched S,
geometry, temperature, driving power and perturbation. Measure A, B and C
and their uncertainties independently. Exclude compositions outside the
index domain using a prespecified rule.

Randomize run order. Blind the assessment of the time until the wave
amplitude falls below a fixed threshold. Prespecify independent replicate
units, timeout treatment and a confidence interval for the difference in
mean lifetimes. An interval wholly below zero contradicts the directional
prediction. An interval spanning zero is inconclusive. A positive result
would apply to that device protocol. It would leave global fluid regularity
unresolved.

## 5. Evidence and scope

| Claim | Evidence |
|---|---|
| Two-axis equal-weight transfer | Lean product calculation at the revision above |
| Equal-weight n-axis inequality | Mathematical argument in §1. The reviewed revision assumed a vacuous form |
| Unrestricted fixed weights | Refuted by the two-axis example |
| Acoustic orbital angular momentum | Liu et al. demonstrated generation of acoustic vortices [3] |
| Balanced stress improves lifetime | HYPOTHESIS, no device data reported |
| Aero-FF regularization and global Navier-Stokes regularity | Unestablished |

The acoustic experiment [3] concerns vortex generation. No result about
control of blowup follows from it. The [numerical regressions](../../scripts/verify_claims.py)
check the transfer examples independently of any physics model.

## References

1. Lutar, S. P. Jr. [SchurConcave.lean, reviewed source](https://github.com/szl-holdings/lutar-lean/blob/0629e96e037b1fc2700bbae7a2295942511502c9/Lutar/Lambda/SchurConcave.lean).
2. Barnard, C. Aero-FF Technology: Helicoidal Waveform Distributor. Molecular Audio Canada (2026).
3. Liu, S., Ge, H., et al. Generation of spatiotemporal acoustic vortices with
   arbitrarily oriented orbital angular momentum. [Nature Communications 16, 2823 (2025)](https://doi.org/10.1038/s41467-025-58154-1).
