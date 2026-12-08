"""Kuşaksal genetik algoritma (elitizmli).

Her kuşak: en iyi ``elites`` birey değerlendirilmeden (saklı uygunluklarıyla, FE harcamadan) aktarılır;
kalan SP - e yer turnuva seçimi (k, iadeli) + pc olasılıkla çaprazlama (permütasyona OX/PMX, dönmeye tek biçimli)
+ gen başına pm mutasyonla doldurulur. Her yavru değerlendirilir (ebeveyninin kopyası olsa bile, 1 FE).

Tohumlu GA (``seed_heuristic=True``, raporda ayrı algoritma "GA-T"): ilk popülasyonun bir bireyi referans
sezgiselin kromozomudur (alan azalan sıra, uzun kenar x yönünde); kalan SP-1 birey rastgele. Sezgisel birey de
1 FE ile değerlendirilir.

Çeşitlilik her kuşak sonunda kaydedilir; genotip ve fenotip ölçüleri ayrıdır (bkz. ``algos.diversity``).
"""
from __future__ import annotations

import numpy as np

from problem.heuristics import decreasing_area
from problem.problem import Chromosome, Problem

from .diversity import (fill_profile, layout_key, mean_pairwise_fill_l1, mean_pairwise_hamming,
                        type_sequences)
from .operators import CROSSOVERS, MUTATIONS, rotation_mutation, uniform


class _Evaluator:
    """evaluate + aynı FE'nin yerleşiminden fenotip özeti (anahtar, doluluk profili)."""

    def __init__(self, problem: Problem):
        self.problem = problem
        self.types = problem.instance.type_ids

    def __call__(self, x: Chromosome) -> tuple[float, tuple[int, np.ndarray]]:
        f = self.problem.evaluate(x)
        lay = self.problem.last_layout
        return f, (layout_key(lay, self.types), fill_profile(lay))


def _log_generation(log: dict, problem: Problem, pop: list[Chromosome], fit: np.ndarray, fen: list,
                    types: np.ndarray) -> None:
    P = np.stack([x.perm for x in pop]); R = np.stack([x.rot for x in pop])
    log.setdefault("div_fes", []).append(problem.fes)
    log.setdefault("div_perm", []).append(mean_pairwise_hamming(P))
    log.setdefault("div_rot", []).append(mean_pairwise_hamming(R))
    log.setdefault("div_tip", []).append(mean_pairwise_hamming(type_sequences(P, R, types, problem.n_rot)))
    log.setdefault("fen_benzersiz", []).append(len({k for k, _ in fen}) / len(pop))
    log.setdefault("fen_doluluk", []).append(mean_pairwise_fill_l1([p for _, p in fen]))
    log.setdefault("fit_std", []).append(float(np.std(fit)))
    log.setdefault("fit_mean", []).append(float(np.mean(fit)))
    log.setdefault("fit_best", []).append(float(np.min(fit)))


def tournament(fit: np.ndarray, k: int, rng: np.random.Generator) -> int:
    adaylar = rng.integers(0, len(fit), k)
    return int(adaylar[np.argmin(fit[adaylar])])


def ga(problem: Problem, rng: np.random.Generator, log: dict, pop_size: int = 50, pc: float = 0.9,
       pm: float | None = None, k: int = 2, elites: int = 2, crossover: str = "ox",
       mutation: str = "swap", seed_heuristic: bool = False, pm_per_n: float = 1.0,
       pm_asg_per_m: float = 1.0) -> None:
    """pm verilmezse gen başına mutasyon olasılığı pm_per_n / n (varsayılan 1/n). E8'de yazıcı genine tek biçimli
    çaprazlama ve gen başına pm_asg_per_m / m mutasyon (m = iş kalemi sayısı)."""
    if not 0 <= elites < pop_size:
        raise ValueError("0 <= elites < pop_size olmalı")
    n = problem.n
    pm = pm_per_n / n if pm is None else float(pm)
    cx = CROSSOVERS[crossover]
    mut = MUTATIONS[mutation]

    ev = _Evaluator(problem)
    pop = [problem.random_solution(rng) for _ in range(pop_size)]
    if seed_heuristic:
        pop[0] = (problem.heuristic_solution() if hasattr(problem, "heuristic_solution")
                  else decreasing_area(problem.instance))
    fit = np.empty(pop_size)
    fen = []
    for i, x in enumerate(pop):
        fit[i], ph = ev(x)
        fen.append(ph)
    log["generations"] = 0
    _log_generation(log, problem, pop, fit, fen, ev.types)

    while True:
        sira = np.argsort(fit, kind="stable")
        yeni = [pop[i] for i in sira[:elites]]                 # elitler: kopya yok, FE yok
        yeni_fit = [float(fit[i]) for i in sira[:elites]]
        yeni_fen = [fen[i] for i in sira[:elites]]
        while len(yeni) < pop_size:
            a, b = tournament(fit, k, rng), tournament(fit, k, rng)
            if rng.random() < pc:
                c1p, c2p = cx(pop[a].perm, pop[b].perm, rng)
                c1r, c2r = uniform(pop[a].rot, pop[b].rot, rng)
                c1a = c2a = None
                if pop[a].asg is not None:                     # E8 yazıcı geni (E1–E9'da çekiliş yok)
                    c1a, c2a = uniform(pop[a].asg, pop[b].asg, rng)
                cocuklar = [Chromosome(c1p, c1r, c1a), Chromosome(c2p, c2r, c2a)]
            else:
                cocuklar = [pop[a].copy(), pop[b].copy()]
            for c in cocuklar:
                if len(yeni) >= pop_size:
                    break
                mut(c.perm, pm, rng)
                rotation_mutation(c.rot, pm, problem.n_rot, rng)
                if c.asg is not None:
                    rotation_mutation(c.asg, pm_asg_per_m / len(c.asg), problem.n_yazici, rng)
                fc, ph = ev(c)
                yeni_fit.append(fc)
                yeni_fen.append(ph)
                yeni.append(c)
        pop, fit, fen = yeni, np.asarray(yeni_fit), yeni_fen
        log["generations"] += 1
        _log_generation(log, problem, pop, fit, fen, ev.types)
