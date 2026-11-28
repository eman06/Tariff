"""Statistics for the RQ2/RQ3 experiment and the label-agreement check. Standard library only (CI has no numpy).

    mcnemar_exact(a, b)            exact McNemar test on paired booleans (binomial on the discordant pairs, two-sided)
    paired_bootstrap(a, b)         mean difference mean(b) - mean(a), 95% percentile CI, two-sided p-value
    holm(p_values)                 Holm step-down adjusted p-values (family-wise error)
    wilson(k, n)                   Wilson score interval for a proportion
    cohen_kappa(x, y)              agreement between two annotators beyond chance
    mean_ci(values)                mean with a bootstrap 95% percentile CI

Bootstrap p-value: the resampled differences are shifted to mean 0 (the null of no difference) and p is the share
whose absolute value reaches the observed |difference|, with the +1 correction so p is never exactly 0.
"""
from __future__ import annotations

import math
import random
from collections import Counter
from typing import Hashable, Sequence

N_RESAMPLES = 10_000


def _binom_cdf(k: int, n: int) -> float:
    """P(X <= k) for X ~ Binomial(n, 0.5)."""
    return sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n


def mcnemar_exact(a: Sequence[bool], b: Sequence[bool]) -> dict:
    """Paired outcomes of two systems on the same questions. n01 = a wrong & b right, n10 = a right & b wrong.
    The statistic reported is min(n01, n10); p = min(1, 2 * P(X <= statistic)), X ~ Bin(n01 + n10, 0.5)."""
    if len(a) != len(b):
        raise ValueError("paired samples must have the same length")
    n01 = sum(1 for x, y in zip(a, b) if not x and y)
    n10 = sum(1 for x, y in zip(a, b) if x and not y)
    n = n01 + n10
    stat = min(n01, n10)
    p = 1.0 if n == 0 else min(1.0, 2 * _binom_cdf(stat, n))
    return {"n01": n01, "n10": n10, "statistic": stat, "p_value": p}


def _percentile(sorted_xs: list[float], q: float) -> float:
    """Linear interpolation between order statistics (numpy's default)."""
    if not sorted_xs:
        raise ValueError("empty sample")
    pos = q * (len(sorted_xs) - 1)
    lo = math.floor(pos)
    hi = min(lo + 1, len(sorted_xs) - 1)
    return sorted_xs[lo] + (sorted_xs[hi] - sorted_xs[lo]) * (pos - lo)


def paired_bootstrap(a: Sequence[float], b: Sequence[float], n_resamples: int = N_RESAMPLES, seed: int = 0) -> dict:
    """Resample question indices with replacement; delta = mean(b) - mean(a)."""
    if len(a) != len(b):
        raise ValueError("paired samples must have the same length")
    if not a:
        raise ValueError("empty sample")
    d = [float(y) - float(x) for x, y in zip(a, b)]
    n = len(d)
    delta = sum(d) / n
    rng = random.Random(seed)
    boots = sorted(sum(d[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_resamples))
    extreme = sum(1 for x in boots if abs(x - delta) >= abs(delta) - 1e-12)
    return {"delta": delta, "ci95": (_percentile(boots, 0.025), _percentile(boots, 0.975)),
            "p_value": min(1.0, (extreme + 1) / (n_resamples + 1)), "n_resamples": n_resamples, "seed": seed}


def holm(p_values: Sequence[float]) -> list[float]:
    """Holm-Bonferroni adjusted p-values, returned in the input order."""
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adj = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * p_values[i]))
        adj[i] = running
    return adj


def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centre - half), min(1.0, centre + half))


def cohen_kappa(x: Sequence[Hashable], y: Sequence[Hashable]) -> float:
    if len(x) != len(y) or not x:
        raise ValueError("need two non-empty label lists of the same length")
    n = len(x)
    po = sum(1 for a, b in zip(x, y) if a == b) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] * cy[k] for k in cx) / (n * n)
    if pe == 1.0:
        return 1.0
    return (po - pe) / (1 - pe)


def mean_ci(values: Sequence[float], n_resamples: int = N_RESAMPLES, seed: int = 0) -> tuple[float, tuple[float, float]]:
    if not values:
        raise ValueError("empty sample")
    xs = [float(v) for v in values]
    n = len(xs)
    rng = random.Random(seed)
    boots = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_resamples))
    return sum(xs) / n, (_percentile(boots, 0.025), _percentile(boots, 0.975))
