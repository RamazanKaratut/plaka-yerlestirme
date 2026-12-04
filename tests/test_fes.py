"""FEs sayacı ve bütçe: sayım yanlış yapılamamalı, elitler FE harcamamalı, durdurma yalnız MaxFEs."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from algos import ALGORITHMS
from problem.instance import load_instance
from problem.problem import BudgetExhausted, Problem

KOK = Path(__file__).resolve().parent.parent
INST = KOK / "instances" / "synthetic" / "S-R-n025-karisik.json"


def _run(algo, max_fes, seed=0, **params):
    p = Problem(load_instance(INST), max_fes)
    log: dict = {}
    with pytest.raises(BudgetExhausted):
        ALGORITHMS[algo](p, np.random.default_rng(seed), log, **params)
    return p, log


def test_evaluate_counts_and_stops():
    p = Problem(load_instance(INST), 3)
    x = p.random_solution(np.random.default_rng(0))
    for k in range(1, 4):
        p.evaluate(x)
        assert p.fes == k
    with pytest.raises(BudgetExhausted):
        p.evaluate(x)
    assert p.fes == 3                    # başarısız çağrı sayılmaz, bütçe aşılmaz


def test_decode_does_not_count():
    p = Problem(load_instance(INST), 5)
    x = p.random_solution(np.random.default_rng(0))
    p.decode(x)
    assert p.fes == 0


@pytest.mark.parametrize("algo", list(ALGORITHMS))
@pytest.mark.parametrize("max_fes", [1, 7, 50, 333])
def test_algorithms_use_exactly_the_budget(algo, max_fes):
    p, _ = _run(algo, max_fes)
    assert p.fes == max_fes
    assert p.best is not None and p.trace[-1][1] == p.best_f
    assert [t[0] for t in p.trace] == sorted(t[0] for t in p.trace)


def test_ga_elites_do_not_spend_fes():
    sp, e, gens = 20, 2, 5
    p, log = _run("ga", sp + gens * (sp - e) + 3, pop_size=sp, elites=e)
    fes_at_gen_end = np.array(log["div_fes"])
    assert fes_at_gen_end[0] == sp                                   # ilk popülasyon: SP değerlendirme
    assert np.all(np.diff(fes_at_gen_end) == sp - e)                 # sonraki her kuşak: SP - e
    assert log["generations"] == gens


def test_ga_elitism_never_loses_best():
    p, log = _run("ga", 2000, pop_size=20, elites=1)
    best = np.array(log["fit_best"])
    assert np.all(np.diff(best) <= 1e-12)          # elit korunduğu için kuşak en iyisi hiç kötüleşmez
    assert best[-1] >= p.best_f                    # yarım kalan son kuşağın yavruları daha iyi olabilir


@pytest.mark.parametrize("algo", list(ALGORITHMS))
def test_same_seed_same_result(algo):
    a, _ = _run(algo, 300, seed=42)
    b, _ = _run(algo, 300, seed=42)
    c, _ = _run(algo, 300, seed=43)
    assert a.trace == b.trace
    assert np.array_equal(a.best.perm, b.best.perm)
    assert a.trace != c.trace


def test_algorithms_only_touch_fitness_via_evaluate(monkeypatch):
    """Algoritma decode'u (FE saymayan yol) çağırırsa test düşer."""
    def yasak(*_a, **_k):
        raise AssertionError("algoritma Problem.decode çağırdı")
    for algo in ALGORITHMS:
        p = Problem(load_instance(INST), 200)
        monkeypatch.setattr(p, "decode", yasak)
        with pytest.raises(BudgetExhausted):
            ALGORITHMS[algo](p, np.random.default_rng(0), {})
