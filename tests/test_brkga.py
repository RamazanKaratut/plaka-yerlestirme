"""BRKGA: anahtar çözümü, elit FE harcamaz, elitizm, E8 yazıcı geni uygunluğu (bütçe/tohum testleri test_fes'te)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from algos import ALGORITHMS
from algos.brkga import _Anahtar
from problem.decoder_e8 import load_e8
from problem.instance import load_instance
from problem.problem import BudgetExhausted, Problem
from problem.problem_e8 import E8Problem

KOK = Path(__file__).resolve().parent.parent
INST = KOK / "instances" / "synthetic" / "S-R-n050-buyuk.json"


def _run(max_fes, **params):
    p = Problem(load_instance(INST), max_fes)
    log: dict = {}
    with pytest.raises(BudgetExhausted):
        ALGORITHMS["brkga"](p, np.random.default_rng(0), log, **params)
    return p, log


def test_anahtar_cozumu_gecerli_kromozom():
    p = Problem(load_instance(INST), 10)
    A = _Anahtar(p)
    rng = np.random.default_rng(1)
    for _ in range(20):
        x = A.coz(rng.random(A.boy))
        assert sorted(x.perm) == list(range(p.n))
        assert x.rot.min() >= 0 and x.rot.max() < p.n_rot
    x = A.coz(np.full(A.boy, 0.999999))                     # üst uç taşmaz
    assert x.rot.max() == p.n_rot - 1


def test_elitler_fe_harcamaz_ve_elitizm():
    sp, pe, pm, gens = 20, 0.2, 0.1, 6
    ne = 4
    p, log = _run(sp + gens * (sp - ne) + 3, pop_size=sp, pe=pe, pm=pm)
    fes = np.array(log["div_fes"])
    assert fes[0] == sp and np.all(np.diff(fes) == sp - ne)
    assert np.all(np.diff(np.array(log["fit_best"])) <= 1e-12)


def test_e8_yazici_geni_uygun_listeden():
    v = load_e8(KOK / "instances/real/R4-karisik-siparis.json")
    pr = E8Problem(v, 300)
    A = _Anahtar(pr)
    rng = np.random.default_rng(2)
    for _ in range(30):
        x = A.coz(rng.random(A.boy))
        for j, u in enumerate(pr._uygun_liste):
            assert x.asg[j] in u
    log: dict = {}
    with pytest.raises(BudgetExhausted):
        ALGORITHMS["brkga"](pr, np.random.default_rng(3), log, pop_size=20)
    assert pr.fes == 300 and pr.best is not None
