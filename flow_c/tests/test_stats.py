import pytest

from flow_c.stats import cohen_kappa, holm, mcnemar_exact, mean_ci, paired_bootstrap, wilson


def _pairs(n01: int, n10: int, both: int = 5) -> tuple[list[bool], list[bool]]:
    a = [False] * n01 + [True] * n10 + [True] * both
    b = [True] * n01 + [False] * n10 + [True] * both
    return a, b


def test_mcnemar_hand_computed():
    # 2 vs 8 discordant pairs: p = 2 * (C(10,0)+C(10,1)+C(10,2)) / 2^10 = 112/1024
    r = mcnemar_exact(*_pairs(8, 2))
    assert (r["n01"], r["n10"], r["statistic"]) == (8, 2, 2)
    assert r["p_value"] == pytest.approx(112 / 1024)
    assert mcnemar_exact(*_pairs(0, 0))["p_value"] == 1.0
    assert mcnemar_exact(*_pairs(3, 3))["p_value"] == 1.0


def test_mcnemar_matches_scipy():
    scipy_stats = pytest.importorskip("scipy.stats")
    for n01, n10 in [(8, 2), (15, 4), (1, 12), (30, 21)]:
        expected = scipy_stats.binomtest(min(n01, n10), n01 + n10, 0.5).pvalue
        assert mcnemar_exact(*_pairs(n01, n10))["p_value"] == pytest.approx(expected)


def test_holm_hand_computed():
    # sorted 0.01, 0.03, 0.04 -> 0.03, 0.06, max(0.06, 0.04) = 0.06; returned in input order
    assert holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    assert holm([0.5, 0.9]) == pytest.approx([1.0, 1.0])
    assert holm([]) == []


def test_wilson():
    lo, hi = wilson(5, 10)
    assert (lo, hi) == pytest.approx((0.236590, 0.763410), abs=1e-5)
    assert wilson(0, 0) == (0.0, 1.0)
    assert wilson(0, 20)[0] == 0.0


def test_wilson_matches_scipy():
    scipy_stats = pytest.importorskip("scipy.stats")
    for k, n in [(5, 10), (37, 50), (1, 150), (149, 150)]:
        ci = scipy_stats.binomtest(k, n).proportion_ci(method="wilson")
        assert wilson(k, n) == pytest.approx((ci.low, ci.high), abs=1e-9)


def test_cohen_kappa_textbook():
    # 2x2 table: yes/yes 20, no/no 15, yes/no 5, no/yes 10 -> po 0.70, pe 0.50, kappa 0.40
    x = ["y"] * 20 + ["n"] * 15 + ["y"] * 5 + ["n"] * 10
    y = ["y"] * 20 + ["n"] * 15 + ["n"] * 5 + ["y"] * 10
    assert cohen_kappa(x, y) == pytest.approx(0.4)
    assert cohen_kappa(["a", "b"], ["a", "b"]) == 1.0
    assert cohen_kappa(["a", "a"], ["a", "a"]) == 1.0


def test_paired_bootstrap_extremes_and_seed():
    r = paired_bootstrap([0] * 30, [1] * 30)
    assert r["delta"] == 1.0 and r["ci95"] == (1.0, 1.0)
    assert r["p_value"] == pytest.approx(1 / 10_001)
    same = paired_bootstrap([1, 0, 1, 0], [1, 0, 1, 0])
    assert same["delta"] == 0.0 and same["p_value"] == 1.0
    a, b = _pairs(12, 4, both=34)
    assert paired_bootstrap(a, b, seed=3) == paired_bootstrap(a, b, seed=3)


def test_paired_bootstrap_close_to_normal_approximation():
    # 12 vs 4 discordant of 50: delta 0.16, se = sqrt((16/50 - 0.16^2) / 50) = 0.0767
    a, b = _pairs(12, 4, both=34)
    r = paired_bootstrap(a, b)
    assert r["delta"] == pytest.approx(0.16)
    lo, hi = r["ci95"]
    assert lo == pytest.approx(0.16 - 1.96 * 0.0767, abs=0.02)
    assert hi == pytest.approx(0.16 + 1.96 * 0.0767, abs=0.02)
    assert 0.02 < r["p_value"] < 0.08


def test_mean_ci():
    assert mean_ci([0.5] * 10) == (0.5, (0.5, 0.5))
    m, (lo, hi) = mean_ci([1] * 50 + [0] * 50)
    assert m == 0.5
    assert lo == pytest.approx(0.40, abs=0.02) and hi == pytest.approx(0.60, abs=0.02)
