# Schur-Concavity as a Falsifiable Physics Prediction: The Robin Hood Lemma Applied to Navier-Stokes Regularization

**Stephen P. Lutar Jr.**
SZL Holdings, North Salem, NY · ORCID 0009-0001-0110-4173 · stephen@szlholdings.com

*Preprint. Not peer reviewed. Version 1.0.0. The two-axis transfer theorem is
presented as proved in Lean. The general n-axis statement is an unproved axiom;
the physics prediction is a hypothesis.*

**DOI:** [10.5281/zenodo.24025922](https://doi.org/10.5281/zenodo.24025922) — published on Zenodo, 2026-11-06.

---

## Abstract

We examine how Schur-concavity of the Λ aggregator, if established in general,
would produce a falsifiable prediction when applied to the acoustoelastic stress
tensor of the Aero-FF Navier-Stokes regularization hypothesis: **systems with
balanced stress across their Murnaghan constants should be more resistant to
velocity blowup than systems with the same total stress concentrated in a single
constant.** Only the two-axis equalizing-transfer theorem (the "Robin Hood
lemma") is presented as proved in Lean 4. The former n-axis `Majorises` predicate
required every corresponding subset sum to dominate while total sums were equal,
which forces coordinatewise equality and rejects the equal-mass vectors
(.5,.5,.5) and (1,.5,0) in both argument orders. The former axiom also asserted
the reverse of the intended inequality. Its corrected statement remains an axiom,
not a proof. The physics prediction is therefore conditional and is not derived
from a proved general n-axis theorem; it is testable by varying stress balance
and measuring regularization stability. We present the precise Lean proof status,
the conditional derivation, the falsifiable experimental design, and the
connection to the peer-reviewed acoustic OAM literature (Liu et al., Nature
Communications 16:2823, 2025) that provides the experimental foundation.

**Keywords:** Schur-concavity; Lean; Navier-Stokes; acoustoelasticity;
topological protection; falsifiable prediction; governed AI

---

## 1. The Property and Its Proof Status

The Λ aggregator (szl.lambda/v1) is a weighted geometric mean over axis scores
in [0,1]. Its two-axis equalizing-transfer property is presented as proved in
Lean 4:

**Theorem (two-axis Robin Hood lemma).** An equalizing transfer between two axes
weakly increases Λ.

**Proof status:** `lambda_two_axis_schur_concave` and its product lemma in
`Lutar/Lambda/SchurConcave.lean` are presented as proved with **zero sorry**
obligations. This correction did not run a Lean build; cloud verification is
still required.

The full n-axis statement is **not proved**. In the former source,
`Majorises y x` required equal total sums and domination for every corresponding
coordinate subset. At equal totals, singleton and complementary subsets force
coordinatewise equality. Exact-rational checks confirm that this predicate rejects
(.5,.5,.5) and (1,.5,0) in both argument orders. Moreover, the former axiom
concluded Λ(x) ≤ Λ(y) from `Majorises y x`, opposite to its "y more spread out"
semantics. Branch `fix/schur-axiom-20270102` replaces subset domination with
descending-sorted partial sums plus equal total sums and corrects the conclusion
to Λ(y) ≤ Λ(x). True majorization accepts (1,.5,0) ≽ (.5,.5,.5) and rejects the
reverse; the two vectors have Λ values 0 and .5 respectively. The corrected
general declaration remains explicitly **axiomatized**, not proved.

## 2. The Application to Navier-Stokes Regularization

The Aero-FF hypothesis (Barnard, Molecular Audio Canada) claims that physical
fluid channels undergo acoustoelastic mode conversion under extreme localized
stress, launching a topologically protected helicoidal Rayleigh surface wave
that regularizes 3D vorticity. The 4-step pathway:

1. **Stress** (Murnaghan): ρ₀vL² = λ+2μ − [(7λ+10μ+2A+10B+6C)/(3λ+2μ)]σ
2. **Strain** (Poisson): ε_θθ = −ν(σ/E_eff)
3. **Kinetic energy** (EP): G = 2/(1−|R|²)
4. **Forced acceleration** (Chern): Cₙ = m, L_ph = mℏ

The stress kick depends on the combination **2A + 10B + 6C** — the third-order
Murnaghan constants enter through a weighted sum. A general Schur-concavity
theorem, if proved, would support the Λ-based part of the prediction. Because
the general statement is currently an axiom, that derivation is conditional.

## 3. The Prediction

Consider two systems with the same total third-order contribution S = 2A + 10B + 6C:

- **System 1 (balanced):** the contributions are evenly distributed across A, B, C
- **System 2 (concentrated):** one constant dominates

Normalizing the contributions to [0,1] axes and computing Λ:

- For the equal-mass example vectors (.5,.5,.5) and (1,.5,0), direct evaluation
  gives Λ(balanced) = .5 > 0 = Λ(concentrated). This example is not a proof of
  general n-axis Schur-concavity.

**The prediction:** the balanced system should exhibit MORE STABLE NS
regularization than the concentrated system, because:

1. Higher Λ → more balanced evidence → more robust governance (the two-axis
   transfer theorem is proved in the source; the general statement is axiomatized)
2. Balanced stress → more uniform mode conversion → more isotropic regularization
   (the physical interpretation)
3. The two-axis Robin Hood lemma says an equalizing transfer is weakly better;
   no general n-axis "always" claim is established by that theorem

**This is falsifiable:** construct two Aero-FF devices with the same S but
different balance; measure the regularization stability; if the concentrated
system is MORE stable, the prediction is falsified.

## 4. The Experimental Design

**Independent variable:** the balance index of the Murnaghan contributions:
- balance = 1 − variance(2A, 10B, 6C) / max_variance
- balance = 1.0: perfectly balanced; balance = 0.0: maximally concentrated

**Dependent variable:** the regularization stability, measured as the persistence
of the helicoidal surface wave under perturbation (the topological protection
lifetime).

**Control:** total stress S held constant; only the distribution varies.

**Prediction:** stability should correlate positively with the balance index.
General Schur-concavity would make the Λ comparison a mathematical necessity if
proved; whether the physical device follows that comparison is a separate test.
The proved two-axis theorem alone does not establish the general n-axis result.

## 5. Connection to Peer-Reviewed Literature

The experimental foundation is Liu et al. (Nature Communications 16:2823, 2025):
"Generation of spatiotemporal acoustic vortices with arbitrarily oriented orbital
angular momentum." This peer-reviewed, experimentally verified paper demonstrates:
- 3D spatiotemporal acoustic vortices carrying longitudinal and transverse OAM
- Arbitrarily oriented OAM through rotation and intersection
- Experimental generation using a 121-speaker phased array

The Aero-FF hypothesis builds on this verified phenomenon. The Schur-concavity
prediction adds a testable constraint: the OAM regularization should be more
stable when the generating stress is balanced.

## 6. What is Proved and What is Hypothesis

| Claim | Status |
|---|---|
| Two-axis equalizing-transfer theorem (Robin Hood lemma) | **PROVED in the source, 0 sorry**; cloud re-verification pending |
| General n-axis Schur-concavity of Λ | **AXIOMATIZED, NOT PROVED**; former predicate was defective and inequality reversed |
| The prediction: balanced → more stable | **HYPOTHESIS**, conditional on the general property and physical interpretation |
| Acoustic OAM generation (Liu et al.) | **PEER-REVIEWED** (experimentally verified) |
| Aero-FF NS regularization | **HYPOTHESIS_UNVERIFIED** (Barnard's claim) |
| NS millennium prize resolution | **NOT_ESTABLISHED** |

The two-axis Lean theorem does not establish the full n-axis statement. The
physics prediction is a hypothesis — testable, falsifiable, and not established
by the axiomatized general declaration.

## 7. Implementation

The prediction is implemented in `szl-holdings/acoustic-validation`:
- `src/lambda_ns_prediction.py` — `schur_concavity_prediction()` computes the
  Λ gap between actual and equalized stress distributions; `murnaghan_balance_index()`
  computes the balance of third-order contributions
- `src/ns_regularization.py` — the full 4-step pathway as falsifiable checks
- `src/aero_ff.py` — the 7 operating values as executable formulas

All code is public, tested (26 tests passing), and carries honesty labels:
`HYPOTHESIS_FROM_PROVED_PROPERTY`. For the n-axis application, that pre-existing
label must not be read as claiming a proved general theorem: the derivation is
conditional on an axiomatized statement.

## 8. Conclusion

A proved two-axis theorem about a governance aggregator motivates, but does not
by itself establish, a general n-axis prediction about fluid dynamics. The former
general Lean declaration was defective and has been corrected on a branch, but
it remains an axiom pending cloud verification and a genuine proof. If the
prediction holds, that would be experimental evidence for the physical hypothesis,
not evidence that an axiom has been proved. If it fails, the two-axis theorem's
proof status is unaffected; neither outcome upgrades the general axiom to a theorem.

The prediction is falsifiable and conditional; it is not derived from a proved
general n-axis theorem.

## References

1. Lutar, S.P. Jr. Lutar/Lambda/SchurConcave.lean. szl-holdings/lutar-lean: two-axis transfer theorem presented as PROVED, 0 sorry; general n-axis statement AXIOMATIZED, correction pending cloud verification on `fix/schur-axiom-20270102`.
2. Barnard, C. Aero-FF Technology: Helicoidal Waveform Distributor. Molecular Audio Canada (2026).
3. Liu, S., Ge, H., et al. Generation of spatiotemporal acoustic vortices with
   arbitrarily oriented orbital angular momentum. Nature Communications 16:2823 (2025).
4. Lutar, S.P. Jr. P6: The Information-Thermodynamic Certification. Zenodo (DOI-minted).
5. McAllester, D. PAC-Bayesian model averaging. COLT (1999).

---

*Honesty note: the two-axis transfer theorem is presented as PROVED in Lean with
0 sorry. General n-axis Schur-concavity is AXIOMATIZED, NOT PROVED; its former
predicate and inequality were defective. The physics prediction is a conditional
HYPOTHESIS. The NS regularization is HYPOTHESIS_UNVERIFIED. The millennium prize
claim is NOT_ESTABLISHED. The peer-reviewed OAM generation (Liu et al. 2025) is
the verified foundation. No claim is made without its proof status stated.*
