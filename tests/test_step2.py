"""2. adım: komşuluk, HC/SA, tohumlu GA, simetri/fenotip ölçüleri, Friedman + Holm, ayar ayrımı."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest
from scipy import stats as sps

from algos import ALGORITHMS
from algos.diversity import layout_key, mean_pairwise_hamming, type_sequences
from algos.local_search import MOVES, neighbor
from experiments.run import load_seeds, resolve_params
from experiments.stats import friedman, holm, posthoc_vs_control, ranks_min
from experiments.tune import AYAR_ORNEKLERI, IZGARA, config, etiket
from problem.decoder_rect import Layout
from problem.heuristics import decreasing_area
from problem.instance import load_instance, save_instance
from problem.problem import BudgetExhausted, Chromosome, Problem

KOK = Path(__file__).resolve().parent.parent
INST = KOK / "instances" / "synthetic" / "S-R-n025-karisik.json"


def _run(algo, max_fes, seed=0, inst=INST, **params):
    p = Problem(load_instance(inst), max_fes)
    log: dict = {}
    with pytest.raises(BudgetExhausted):
        ALGORITHMS[algo](p, np.random.default_rng(seed), log, **params)
    return p, log


# --- komşuluk ---------------------------------------------------------------
@pytest.mark.parametrize("move", list(MOVES) + ["mixed"])
def test_neighbor_is_valid_and_changes_one_thing(move):
    rng = np.random.default_rng(1)
    n = 30
    x = Chromosome(rng.permutation(n).astype(np.int32), rng.integers(0, 2, n).astype(np.int8))
    for _ in range(300):
        y = neighbor(x, rng, 2, move, p_rot=0.3)
        assert sorted(y.perm) == list(range(n))
        perm_degisti = not np.array_equal(x.perm, y.perm)
        rot_degisti = int((x.rot != y.rot).sum())
        assert perm_degisti != (rot_degisti == 1)          # ya permütasyon ya tek dönme geni
        assert rot_degisti <= 1
        assert x.perm is not y.perm                          # x bozulmaz


def test_insert_move_shifts_block():
    from algos import local_search as ls

    class Sabit:                                            # i=1, j=4 ve "rotasyon değil"
        def __init__(self):
            self.v = iter([1, 3])

        def random(self):
            return 0.99

        def integers(self, *a):
            return next(self.v)

    x = Chromosome(np.arange(6, dtype=np.int32), np.zeros(6, np.int8))
    y = ls.neighbor(x, Sabit(), 2, "insert", p_rot=0.0)
    assert y.perm.tolist() == [0, 2, 3, 4, 1, 5]


@pytest.mark.parametrize("algo", ["hill_climbing", "simulated_annealing"])
def test_local_search_counters(algo):
    p, log = _run(algo, 500)
    assert 0 <= log["kabul"] <= 499
    if algo == "hill_climbing":
        assert log["iyilesme"] <= log["kabul"]


def test_sa_rejects_bad_schedule():
    with pytest.raises(ValueError):
        _run("simulated_annealing", 10, t0=1e-4, t_end=1e-3)


# --- tohumlu GA --------------------------------------------------------------
def test_seeded_ga_starts_from_heuristic():
    inst = load_instance(INST)
    hf = Problem(inst, 1).decode(decreasing_area(inst)).objective
    p, log = _run("ga", 300, seed_heuristic=True, pop_size=20)
    assert p.trace[0] == (1, hf)                            # ilk FE sezgisel birey
    assert p.best_f <= hf
    q, _ = _run("ga", 300, seed_heuristic=False, pop_size=20)
    assert q.trace[0][1] != hf or q.trace[0][0] != 1


@pytest.mark.parametrize("max_fes", [1, 19, 333])
def test_seeded_ga_uses_exact_budget(max_fes):
    p, _ = _run("ga", max_fes, seed_heuristic=True, pop_size=20)
    assert p.fes == max_fes


# --- kopya simetrisi ve fenotip ----------------------------------------------
@pytest.fixture
def kopyali(tmp_path):
    parts = [{"id": "a", "w": 60, "d": 40, "h": 10, "qty": 3}, {"id": "b", "w": 30, "d": 30, "h": 10, "qty": 2},
             {"id": "c", "w": 90, "d": 50, "h": 10, "qty": 1}]
    yol = tmp_path / "kopya.json"
    save_instance(yol, "kopya", "CC2", parts)
    return load_instance(yol)


def test_type_ids_group_copies(kopyali):
    t = kopyali.type_ids
    assert len(set(t[:3])) == 1 and len(set(t[3:5])) == 1 and len(set(t)) == 3


def test_copy_swap_is_genotype_change_but_same_phenotype(kopyali):
    p = Problem(kopyali, 10)
    perm = np.array([5, 0, 3, 1, 4, 2], np.int32)
    rot = np.zeros(6, np.int8)
    perm2 = perm.copy(); perm2[[1, 3]] = perm2[[3, 1]]        # iki "a" kopyasının yeri değişti
    x, y = Chromosome(perm, rot), Chromosome(perm2, rot.copy())
    types = kopyali.type_ids
    P = np.stack([x.perm, y.perm]); R = np.stack([x.rot, y.rot])
    assert mean_pairwise_hamming(P) > 0
    assert mean_pairwise_hamming(type_sequences(P, R, types, 2)) == 0
    assert layout_key(p.decode(x), types) == layout_key(p.decode(y), types)
    z = Chromosome(np.array([0, 5, 3, 1, 4, 2], np.int32), rot.copy())   # gerçekten farklı sıra
    assert layout_key(p.decode(z), types) != layout_key(p.decode(x), types)


def test_layout_key_ignores_plate_order():
    types = np.array([0, 1])
    a = Layout(np.array([0, 1]), np.array([3.0, 3.0]), np.array([3.0, 3.0]), np.ones(2), np.ones(2),
               np.zeros(2, np.int8), 2, np.array([0.5, 0.2]), 2.0)
    b = Layout(np.array([1, 0]), a.x, a.y, a.w, a.d, a.rot, 2, np.array([0.2, 0.5]), 2.0)
    c = Layout(np.array([0, 0]), a.x, np.array([3.0, 50.0]), a.w, a.d, a.rot, 1, np.array([0.7]), 1.0)
    assert layout_key(a, types) == layout_key(b, types) != layout_key(c, types)


def test_ga_logs_phenotype_diversity():
    _, log = _run("ga", 200, pop_size=20)
    for k in ("div_tip", "fen_benzersiz", "fen_doluluk"):
        assert len(log[k]) == len(log["div_fes"])
    assert 0 < log["fen_benzersiz"][0] <= 1
    # bütün parçaları farklı örnekte tip dizisi = permütasyon + dönme; div_tip >= div_perm
    assert log["div_tip"][0] >= log["div_perm"][0] - 1e-12


# --- Friedman + Holm --------------------------------------------------------
def test_holm_known_values():
    adj = holm([0.01, 0.04, 0.03, 0.005])
    assert np.allclose(adj, [0.03, 0.06, 0.06, 0.02])
    assert np.allclose(holm([0.5, 0.9]), [1.0, 1.0])            # adım adım aşağı: monoton


def test_friedman_matches_scipy_and_ties():
    rng = np.random.default_rng(0)
    M = rng.normal(size=(12, 4)); M[:, 2] -= 1
    assert np.isclose(friedman(M)[1], sps.friedmanchisquare(*M.T).pvalue)
    assert friedman(np.ones((5, 3))) == (pytest.approx(float("nan"), nan_ok=True), 1.0)
    with pytest.raises(ValueError):
        friedman(M[:, :2])


def test_ranks_and_posthoc():
    M = np.array([[1, 2, 3], [1, 3, 2], [1, 2, 3], [2, 1, 3]], float)
    R = ranks_min(M).mean(axis=0)
    assert np.allclose(R, [1.25, 2.0, 2.75])
    z, p, ph = posthoc_vs_control(R, 4, control=0)
    assert np.isnan(z[0]) and np.isnan(ph[0])
    assert z[2] > z[1] > 0 and ph[2] <= ph[1] and np.all(ph[1:] >= p[1:])


# --- ayar ayrımı -------------------------------------------------------------
def test_tuning_seeds_and_instances_are_disjoint_from_test():
    test_t = set(load_seeds(KOK / "experiments" / "seeds.txt"))
    ayar_t = set(load_seeds(KOK / "experiments" / "seeds_tuning.txt"))
    assert len(ayar_t) >= 5 and not (test_t & ayar_t)
    test_parcalar = set()
    for f in (KOK / "instances" / "synthetic").glob("*.json"):
        test_parcalar |= {(p["w"], p["d"], p["h"]) for p in json.loads(f.read_text(encoding="utf-8"))["parts"]}
    for a in AYAR_ORNEKLERI:
        v = json.loads((KOK / a).read_text(encoding="utf-8"))
        assert v["name"].startswith("S-T-")
        assert not ({(p["w"], p["d"], p["h"]) for p in v["parts"]} & test_parcalar)
    cfg = config()
    assert cfg["seeds_file"].endswith("seeds_tuning.txt")
    assert all("/tuning/" in i for i in cfg["instances"])


def test_equal_tuning_budget():
    sayilar = {a: len(l) for a, (_, l) in IZGARA.items()}
    assert len(set(sayilar.values())) == 1, sayilar
    etiketler = [etiket(a, p) for a, (_, l) in IZGARA.items() for p in l]
    assert len(set(etiketler)) == len(etiketler)
    assert {p["k"] for p in IZGARA["GA"][1]} == {2, 4, 8}


def test_resolve_tuned_params(tmp_path):
    yol = tmp_path / "tuned.json"
    yol.write_text(json.dumps({"GA": {"params": {"k": 4, "pop_size": 100}}}), encoding="utf-8")
    cfg = {"tuned_file": str(yol)}
    assert resolve_params(cfg, {"algo": "ga", "tuned": "GA", "params": {"seed_heuristic": True}}) == \
        {"k": 4, "pop_size": 100, "seed_heuristic": True}
    assert resolve_params(cfg, {"algo": "ga", "tuned": "GA", "params": {"k": 8}})["k"] == 8
    assert resolve_params(cfg, {"algo": "random_search"}) == {}
