import numpy as np

from experiments.run import convergence_grid
from experiments.stats import a12, a12_magnitude, describe, friedman, ranks_min, wilcoxon


def test_a12_extremes_and_symmetry():
    a, b = np.arange(10.0), np.arange(10.0) + 100
    assert a12(a, b) == 1.0 and a12(b, a) == 0.0
    assert a12(a, a) == 0.5
    rng = np.random.default_rng(0)
    x, y = rng.normal(size=30), rng.normal(size=30)
    assert abs(a12(x, y) + a12(y, x) - 1.0) < 1e-12


def test_a12_magnitude_thresholds():
    assert a12_magnitude(0.55) == "ihmal edilebilir"
    assert a12_magnitude(0.60) == "küçük" and a12_magnitude(0.40) == "küçük"
    assert a12_magnitude(0.68) == "orta"
    assert a12_magnitude(0.90) == "büyük"


def test_wilcoxon_identical_and_shifted():
    a = np.linspace(1, 2, 30)
    assert wilcoxon(a, a)[1] == 1.0
    assert wilcoxon(a, a + 0.5 + np.linspace(0, 0.01, 30))[1] < 1e-6


def test_describe():
    s = describe([1.0, 2.0, 3.0])
    assert s["mean"] == 2.0 and s["median"] == 2.0 and s["best"] == 1.0 and s["worst"] == 3.0
    assert abs(s["std"] - 1.0) < 1e-12


def test_convergence_grid_is_best_so_far_step():
    g, b = convergence_grid([(1, 5.0), (10, 4.0), (50, 3.5)], 100, 100)
    assert b[g == 1][0] == 5.0 and b[g == 9][0] == 5.0 and b[g == 10][0] == 4.0 and b[g == 100][0] == 3.5


def test_kayan_nokta_gurultusu_esitliktir():
    """Aynı çözümün f'si toplama sırasına göre 1e-16 oynayabilir; testler ve sıralar bunu fark saymamalı."""
    a = np.full(30, 1.394552146857977)
    b = np.where(np.arange(30) % 2, 1.394552146857977, 1.3945521468579773)
    assert a12(a, b) == 0.5 and a12(b, a) == 0.5
    assert wilcoxon(a, b)[1] == 1.0
    M = np.column_stack([a, b, b[::-1]])
    assert np.allclose(ranks_min(M), 2.0)
    assert friedman(M)[1] == 1.0
