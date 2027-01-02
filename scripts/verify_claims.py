"""Independent, offline checks of the corrected repository drafts.

Numerical examples and regression tests are not kernel proofs. The Monte
Carlo check uses a fixed synthetic distribution, never a model endpoint.
"""
from fractions import Fraction as F
from itertools import combinations
import json
from math import exp, isclose, log, prod, sqrt
from pathlib import Path
from random import Random
import re


ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def majorizes(y, x):
    u, v = sorted(y, reverse=True), sorted(x, reverse=True)
    return (len(u) == len(v) and sum(u) == sum(v)
            and all(sum(u[:i]) >= sum(v[:i]) for i in range(1, len(u))))


def schur_three_axis():
    x, y = [F(1, 2)] * 3, [1, F(1, 2), 0]
    require(majorizes(y, x) and not majorizes(x, y), "prefix direction")
    require(prod(y) == 0 < prod(x) == F(1, 8), "reversed n-axis inequality")
    require(not all(a >= b for a, b in zip(y, x)), "old singleton premise")
    for a in range(11):
        for b in range(a + 1):
            for t in range(a - b + 1):
                require((a-t)*(b+t) - a*b == t*(a-b-t) >= 0, "transfer")


def robin_hood_weighted_fails():
    # Raise both means to the fourth power for an exact comparison.
    require(F(1)**3 * F(1, 4) > F(5, 8)**4, "weights 3/4 and 1/4")


def kl(q, p):
    return sum(a * log(a / b) for a, b in zip(q, p) if a)


def pac_bayes_output_kl_fails():
    require(kl([1], [1]) == 0, "identical outputs")
    complexity = kl([1, 0], [.5, .5])
    require(complexity == log(2), "point posterior")
    upper = .1 + sqrt((complexity + log(2 * sqrt(100) / .05)) / 200)
    require(isclose(upper, .2828197435681924), "worked example")


def gibbs_free_energy_identity():
    p, loss = [.2, .3, .5], [.7, .25, .05]
    for beta in [.2, 1, 7]:
        u = [a * exp(-beta*b) for a, b in zip(p, loss)]
        z = sum(u)
        gibbs = [a/z for a in u]
        for q in [gibbs, [.1, .8, .1], [1, 0, 0]]:
            left = beta * sum(a*b for a, b in zip(q, loss)) + kl(q, p)
            require(isclose(left, kl(q, gibbs)-log(z), abs_tol=1e-12), "Gibbs")


def pac_bayes_bound_holds_mc():
    # Two constant classifiers. Pick the empirical winner after observing S.
    rng = Random(3407)
    n, theta, delta, trials = 80, .57, .05, 4000
    failures = 0
    for _ in range(trials):
        observed = sum(rng.random() < theta for _ in range(n)) / n
        mixed = [(1., 0.), (0., 1.), (.5, .5),
                 (.95, .05) if observed <= .5 else (.05, .95)]
        for q in mixed:
            risk = q[0] * theta + q[1] * (1-theta)
            empirical = q[0] * observed + q[1] * (1-observed)
            slack = sqrt((kl(q, [.5, .5]) + log(2 * sqrt(n)/delta))/(2*n))
            if risk > empirical + slack:
                failures += 1
                break
    require(failures / trials <= delta, "synthetic simultaneous exceedance rate")
    return {"trials": trials, "violations": failures, "seed": 3407}


def rs_10_6_any4_erasures():
    # Interpolate all six basis vectors over F_101. Linearity covers every
    # message at these ten points. This tests a model, not a deployed codec.
    p, points = 101, range(1, 11)
    patterns = 0
    for kept in combinations(points, 6):
        patterns += 1
        for x in set(points) - set(kept):
            weights = [prod((x-b)*pow(a-b, -1, p) % p for b in kept if a != b) % p
                       for a in kept]
            for j in range(6):
                value = sum(w * pow(a, j, p) for w, a in zip(weights, kept))
                require(value % p == pow(x, j, p), "interpolation")
    require(patterns == 210, "all four-erasure patterns")
    return {"patterns": patterns, "field": p}


def paper_wording():
    source = ROOT / "preprints"
    tex = (source / "ouroboros-arxiv/main.tex").read_text(encoding="utf8")
    bib = (source / "ouroboros-arxiv/refs.bib").read_text(encoding="utf8")
    seeds = (source / "basin-insensitive-reliability/main.md").read_text(encoding="utf8")
    require("2109.08203" in seeds and "2109.12678" not in seeds, "Picard citation")
    require("1910.09336" in bib and "2404.09232" not in bib
            and r"\cite{mathlib2020}" in tex and "Avigad2024" not in tex, "Mathlib")
    banned = [
        (r"\bfirst\s+system\b", "the first\nsystem to do this"),
        (r"machine[- ]checked\s+(?:formal\s+)?proof\s+of\s+every\s+governance\s+invariant",
         "machine-checked formal proof of every governance invariant"),
        (r"fedramp[- ]suitable|suitable\s+for\s+fedramp", "FedRAMP-suitable"),
    ]
    flat = re.sub(r"[~\s]+", " ", re.sub(r"\\(?:textbf|emph)\{([^}]*)\}", r"\1", tex))
    for pattern, bad in banned:
        require(re.search(pattern, bad, re.I), "broken overclaim fixture")
        require(not re.search(pattern, flat, re.I), "overclaim " + pattern)
    for name in ("free-energy-certification", "information-thermodynamic-certification",
                 "schur-concavity-physics"):
        draft = (source / name / "main.md").read_text(encoding="utf8")
        require("two-axis" in draft and "axiom" in draft and "0 sorry" not in draft,
                f"historical proof scope missing in {name}")


def verify():
    checks = (schur_three_axis, robin_hood_weighted_fails, pac_bayes_output_kl_fails,
              gibbs_free_energy_identity, pac_bayes_bound_holds_mc, rs_10_6_any4_erasures,
              paper_wording)
    return {f.__name__: {"passed": True, "details": f()} for f in checks}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2, sort_keys=True))
