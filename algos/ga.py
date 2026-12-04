"""Kuşaksal genetik algoritma (elitizmli).

Her kuşak: en iyi ``elites`` birey değerlendirilmeden (saklı uygunluklarıyla, FE harcamadan) aktarılır;
kalan SP - e yer turnuva seçimi (k, iadeli) + pc olasılıkla çaprazlama (permütasyona OX/PMX, dönmeye tek biçimli)
+ gen başına pm mutasyonla doldurulur. Her yavru değerlendirilir (ebeveyninin kopyası olsa bile, 1 FE).

Çeşitlilik her kuşak sonunda kaydedilir:
  div_perm : permütasyonlarda ortalama ikili konumsal Hamming uzaklığı (0-1)
  div_rot  : dönme genlerinde ortalama ikili Hamming uzaklığı (0-1)
  fit_std  : popülasyon uygunluk standart sapması (fenotipik çeşitlilik)
"""
from __future__ import annotations

import numpy as np

from problem.problem import Chromosome, Problem

from .operators import CROSSOVERS, MUTATIONS, rotation_mutation, uniform


def _mean_pairwise_hamming(M: np.ndarray) -> float:
    """M: (SP, n) tamsayı matrisi -> ortalama ikili Hamming / n."""
    sp, n = M.shape
    if sp < 2:
        return 0.0
    farkli = 0
    for a in range(sp - 1):
        farkli += int((M[a + 1:] != M[a]).sum())
    return farkli / (n * sp * (sp - 1) / 2)


def _log_generation(log: dict, problem: Problem, pop: list[Chromosome], fit: np.ndarray) -> None:
    log.setdefault("div_fes", []).append(problem.fes)
    log.setdefault("div_perm", []).append(_mean_pairwise_hamming(np.stack([x.perm for x in pop])))
    log.setdefault("div_rot", []).append(_mean_pairwise_hamming(np.stack([x.rot for x in pop])))
    log.setdefault("fit_std", []).append(float(np.std(fit)))
    log.setdefault("fit_mean", []).append(float(np.mean(fit)))
    log.setdefault("fit_best", []).append(float(np.min(fit)))


def tournament(fit: np.ndarray, k: int, rng: np.random.Generator) -> int:
    adaylar = rng.integers(0, len(fit), k)
    return int(adaylar[np.argmin(fit[adaylar])])


def ga(problem: Problem, rng: np.random.Generator, log: dict, pop_size: int = 50, pc: float = 0.9,
       pm: float | None = None, k: int = 2, elites: int = 2, crossover: str = "ox",
       mutation: str = "swap") -> None:
    if not 0 <= elites < pop_size:
        raise ValueError("0 <= elites < pop_size olmalı")
    n = problem.n
    pm = 1.0 / n if pm is None else float(pm)
    cx = CROSSOVERS[crossover]
    mut = MUTATIONS[mutation]

    pop = [problem.random_solution(rng) for _ in range(pop_size)]
    fit = np.empty(pop_size)
    for i, x in enumerate(pop):
        fit[i] = problem.evaluate(x)
    log["generations"] = 0
    _log_generation(log, problem, pop, fit)

    while True:
        sira = np.argsort(fit, kind="stable")
        yeni = [pop[i] for i in sira[:elites]]                 # elitler: kopya yok, FE yok
        yeni_fit = [float(fit[i]) for i in sira[:elites]]
        while len(yeni) < pop_size:
            a, b = tournament(fit, k, rng), tournament(fit, k, rng)
            if rng.random() < pc:
                c1p, c2p = cx(pop[a].perm, pop[b].perm, rng)
                c1r, c2r = uniform(pop[a].rot, pop[b].rot, rng)
                cocuklar = [Chromosome(c1p, c1r), Chromosome(c2p, c2r)]
            else:
                cocuklar = [pop[a].copy(), pop[b].copy()]
            for c in cocuklar:
                if len(yeni) >= pop_size:
                    break
                mut(c.perm, pm, rng)
                rotation_mutation(c.rot, pm, problem.n_rot, rng)
                yeni_fit.append(problem.evaluate(c))
                yeni.append(c)
        pop, fit = yeni, np.asarray(yeni_fit)
        log["generations"] += 1
        _log_generation(log, problem, pop, fit)
