"""Yanlı rastgele anahtarlı genetik algoritma (BRKGA; Gonçalves & Resende 2011).

Kromozom [0, 1) aralığında rastgele anahtarlardır; aynı çözümleyiciye giden kromozom anahtarlardan türetilir:
  * permütasyon = parça anahtarlarının artan sırası,
  * dönme geni = floor(anahtar × n_rot),
  * E8 yazıcı geni = kalemin uygun yazıcı listesinden floor(anahtar × |uygun|)'inci yazıcı.
Böylece GA ile fark yalnız temsil ve operatörlerdedir (aynı çözümleyici, aynı FE sayacı, aynı bütçe).

Her kuşak: en iyi ``pe·p`` birey (elit) saklı uygunluklarıyla FE harcamadan aktarılır; ``pm·p`` yeni rastgele
birey (mutant) eklenir; kalanlar bir elit ve bir elit-dışı ebeveynden, her gen ``rho`` olasılıkla elitten alınan
yanlı tek biçimli çaprazlamayla üretilir. Mutant ve yavruların her biri 1 FE.
"""
from __future__ import annotations

import numpy as np

from problem.problem import Chromosome

from .ga import _Evaluator, _log_generation


class _Anahtar:
    """Anahtar vektörü <-> Chromosome dönüşümü (problem türüne göre)."""

    def __init__(self, problem):
        self.n = problem.n
        self.n_rot = problem.n_rot
        self.uygun = getattr(problem, "_uygun_liste", None)          # yalnız E8
        self.m = 0 if self.uygun is None else len(self.uygun)
        self.boy = 2 * self.n + self.m
        if self.uygun is not None:
            self._uz = np.array([len(u) for u in self.uygun])
            self._tablo = np.full((self.m, int(self._uz.max())), -1, np.int64)
            for j, u in enumerate(self.uygun):
                self._tablo[j, :len(u)] = u

    def coz(self, k: np.ndarray) -> Chromosome:
        n = self.n
        perm = np.argsort(k[:n], kind="stable").astype(np.int32)
        rot = np.minimum((k[n:2 * n] * self.n_rot).astype(np.int64), self.n_rot - 1).astype(np.int8)
        asg = None
        if self.uygun is not None:
            i = np.minimum((k[2 * n:] * self._uz).astype(np.int64), self._uz - 1)
            asg = self._tablo[np.arange(self.m), i].astype(np.int8)
        return Chromosome(perm, rot, asg)


def brkga(problem, rng: np.random.Generator, log: dict, pop_size: int = 100, pe: float = 0.2,
          pm: float = 0.15, rho: float = 0.7) -> None:
    ne = max(1, int(round(pe * pop_size)))
    nm = int(round(pm * pop_size))
    if ne + nm >= pop_size:
        raise ValueError("elit + mutant < popülasyon olmalı")
    A = _Anahtar(problem)
    ev = _Evaluator(problem)

    keys = rng.random((pop_size, A.boy))
    pop = [A.coz(k) for k in keys]
    fit = np.empty(pop_size)
    fen = []
    for i, x in enumerate(pop):
        fit[i], ph = ev(x)
        fen.append(ph)
    log["generations"] = 0
    _log_generation(log, problem, pop, fit, fen, ev.types)

    while True:
        sira = np.argsort(fit, kind="stable")
        elit, diger = sira[:ne], sira[ne:]
        y_keys = [keys[i] for i in elit]
        y_pop = [pop[i] for i in elit]
        y_fit = [float(fit[i]) for i in elit]
        y_fen = [fen[i] for i in elit]
        yeni = [rng.random(A.boy) for _ in range(nm)]                       # mutantlar
        while len(yeni) < pop_size - ne:
            a = keys[elit[rng.integers(ne)]]
            b = keys[diger[rng.integers(len(diger))]]
            yeni.append(np.where(rng.random(A.boy) < rho, a, b))
        for k in yeni:
            x = A.coz(k)
            fx, ph = ev(x)                                                   # bütçe dolunca BudgetExhausted
            y_keys.append(k); y_pop.append(x); y_fit.append(fx); y_fen.append(ph)
        keys, pop, fit, fen = np.stack(y_keys), y_pop, np.asarray(y_fit), y_fen
        log["generations"] += 1
        _log_generation(log, problem, pop, fit, fen, ev.types)
