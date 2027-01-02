# The Free-Energy Certification: PAC-Bayes Bounds as Governed AI Admission Criteria

**Stephen P. Lutar Jr.**
SZL Holdings, North Salem, NY · ORCID 0009-0001-0110-4173 · stephen@szlholdings.com

*Unreviewed repository correction, 2 January 2027. The DOI below identifies
the earlier deposited version. These revisions have not been deposited.*

**DOI:** [10.5281/zenodo.24025918](https://doi.org/10.5281/zenodo.24025918) — published on Zenodo, 2026-11-06.

---

## Abstract

A model can agree with another model on every probe while assigning very
different probability to hypotheses. This distinction determines what a
PAC-Bayes certificate can establish. We derive a bound on the expected loss
of a randomized predictor, specify the evidence needed to compute it, and
give a counterexample to estimating its complexity from output frequencies.
A separate linear objective has a variational free-energy interpretation.
We distinguish these calculations from the proposed admission policy and
from the formal results available at the cited Lean revision.

**Keywords:** PAC-Bayes; free energy principle; model certification; Lean;
governed AI; statistical learning theory

---

## 1. What the bound covers

Fix a finite hypothesis set H, a distribution D on examples, and a loss
ℓ(h,z) in [0,1]. Draw S = (Z₁,…,Zₙ) independently from D, with n ≥ 8.
Choose δ in (0,1) and a prior probability P on H independently of S.
The posterior Q on H may depend on S. Require Q(h) = 0 whenever P(h) = 0.
All logarithms are natural.

- R̂_S(h) = (1/n) Σᵢ ℓ(h,Zᵢ) and R̂_S(Q) = Σₕ Q(h) R̂_S(h).
- R(Q) = Σₕ Q(h) E_{Z∼D} ℓ(h,Z), the risk of drawing a hypothesis from Q.
- KL(Q‖P) = Σ_{h:Q(h)>0} Q(h) ln(Q(h)/P(h)), in nats.

By [Maurer (2004), Theorem 5](https://arxiv.org/pdf/cs/0411099#page=7),
with probability at least 1−δ over S, simultaneously for all such Q,

> kl(R̂_S(Q)‖R(Q)) ≤ (KL(Q‖P) + ln(2√n/δ)) / n.

Here kl is the relative entropy of two Bernoulli distributions. Applying
Pinsker's inequality kl(u‖v) ≥ 2(u−v)² and taking the upper side gives

> R(Q) ≤ R̂_S(Q) + √((KL(Q‖P) + ln(2√n/δ)) / (2n)).

One can cap the result at 1. A raw upper bound of 1 or more gives no
improvement on the range of the loss. A majority vote, a selected member
of an ensemble, or risk conditional on answering needs its own analysis.

## 2. Why output frequencies fail

Take two hypotheses that agree on every probe and differ elsewhere.
Let P assign half its mass to each and Q put all its mass on the first.
The induced output distributions on the probes coincide, so their KL is
zero. Yet KL(Q‖P) = ln 2. More generally, passing the hypotheses through
the same observation channel can discard information. Substituting the
smaller divergence can shrink the upper bound without justification.

For a single selected model h in this discrete setting, Q = δₕ gives
KL(Q‖P) = −ln P(h). A prior chosen after inspecting the evaluation sample
cannot be justified by calling it a baseline. A point mass on a model to
which P assigns zero mass has infinite KL. If only output histograms are
available, report descriptive output drift and withhold this certificate.

## 3. Proposed certificate procedure

1. Record H, P, their identifiers and the evidence of prior independence.
   Define the bounded loss, sampling unit, target population and confidence
   level before evaluation. Preserve the sample provenance and exclusions.
2. Record Q and the per-hypothesis losses on the **same** sample. Compute
   R̂_S(Q) and the hypothesis KL. A certified upper bound on that KL also
   suffices. Record how it was obtained.
3. Report n, δ, the empirical risk, KL, raw bound and capped bound. Reject
   missing support, provenance or sampling evidence. A curated challenge
   set alone provides no i.i.d. population guarantee.
4. Apply any license, provenance and safety vetoes separately. Record the
   policy and decision. A signature requires an actual signing step and a
   verifiable identity. A calculated bound cannot establish either.

For a numerical check, take n = 100, δ = 0.05, 10 errors and P(h) = 1/2
for the selected h. The upper bound is 0.1 + √(ln(800)/200) ≈ 0.283.
Replacing KL by zero would give about 0.273.

## 4. What free energy means here

For fixed β > 0 define Z_β = Σₕ P(h) exp(−β R̂_S(h)) and
Q_β(h) = P(h) exp(−β R̂_S(h)) / Z_β. Expanding KL(Q‖Q_β) yields

> β R̂_S(Q) + KL(Q‖P) = KL(Q‖Q_β) − ln Z_β.

Thus Q_β minimizes the linear Gibbs objective. For example, with a
preselected Catoni parameter c > 0 and β = cn, the bounded-loss upper
bound is

> [1 − exp(−c R̂_S(Q) − (KL(Q‖P) + ln(1/δ))/n)] / [1 − exp(−c)].

Its exponent contains the linear objective. Selecting among several c
values using S requires a simultaneous guarantee, for example a prespecified
finite grid with the confidence budget split across the grid. See
[Germain et al. (2016)](https://arxiv.org/abs/1605.08636) for the
connection between PAC-Bayes and Bayesian inference.

For a negative log likelihood, the variational objective combines expected
negative log likelihood with KL to the prior, as in variational free energy.
That loss can be unbounded. Section 1 requires bounded loss and puts KL
**inside a square root**. Its resemblance to Friston's formulation is an
analogy. The linear identity above explains precisely where the analogy ends.

## 5. Formal evidence and admission policy

At [lutar-lean 04f904ec](https://github.com/szl-holdings/lutar-lean/tree/04f904ecd5683753a481ab2b1ded69ac01a7a661/Lutar)
the TH13 wrapper in `PACBayes.lean` takes a scalar complexity and relies
on the local `MomentSubGaussian` axiom. The Hoeffding wrapper shares this
assumption. A bounded gap alone cannot supply it. For n = t = 1 and
constant gap 1, it would require exp(1) ≤ exp(1/8). Neither wrapper proves
the simultaneous statement about posteriors in Section 1. The mathematical
justification here is Maurer's theorem.

At that revision `Lambda/SchurConcave.lean` proves a two-axis equal-weight
transfer lemma. Its n-axis declaration was an axiom with a degenerate
premise and a reversed inequality for ordinary majorization. The
[three-axis example](../schur-concavity-physics/main.md#1-the-transfer-calculation)
explains why the general proof claim was withdrawn. Unequal fixed weights
need separate analysis. Λ is advisory. Unconditional uniqueness (Conjecture 1)
was refuted as stated. A veto is a policy choice independent of the bound.

## 6. Implementation limits

In [bounds.py](https://github.com/szl-holdings/formal-ai-underwriting/blob/main/certification/bounds.py),
`pac_bayes_mcallester()` evaluates the square-root expression given a
caller-supplied KL. The function cannot check how the caller obtained it.
The KL = 0 comparison in `certify_risk()` has a PAC-Bayes interpretation
only when Q = P with P independent of S. Its one-sided Hoeffding bound
applies separately to a fixed predictor evaluated on independent probes.
The calculator alone supplies no signing or admission evidence.

## Reproducibility

The worked examples and the Gibbs identity are checked by
[`scripts/verify_claims.py`](../../scripts/verify_claims.py). These checks
use synthetic examples. They do not qualify any deployed model.

## References

1. McAllester, D. (1999). PAC-Bayesian model averaging. COLT.
2. McAllester, D. (2003). PAC-Bayesian stochastic model selection. Machine Learning 51(1).
3. Catoni, O. (2007). PAC-Bayesian supervised classification. IMS Lecture Notes 56.
4. Friston, K. (2010). The free-energy principle: a unified brain theory? Nat Rev Neurosci.
5. Maurer, A. (2004). A note on the PAC-Bayesian theorem. arXiv:cs/0411099.
6. Germain, P., Bach, F., Lacoste, A. and Lacoste-Julien, S. (2016).
   [PAC-Bayesian Theory Meets Bayesian Inference](https://arxiv.org/abs/1605.08636). NeurIPS.
