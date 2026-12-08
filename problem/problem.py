"""Optimizasyon problemi arayüzü: kromozom, evaluate ve FEs sayacı.

FEs (fitness evaluations) sayacı ``Problem.evaluate`` içindedir; algoritmalar uygunluk değerine başka
yoldan ulaşamaz. Bütçe dolduğunda ``evaluate`` sayacı artırmadan ``BudgetExhausted`` fırlatır, böylece
hiçbir algoritma MaxFEs'i aşamaz ve tek durdurma ölçütü bütçedir. En iyi çözüm de algoritmadan bağımsız
olarak burada izlenir (her iyileşmede (FEs, f) kaydı) — yakınsama eğrileri bu kayıttan çizilir.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .decoder_poly import PolyDecoder
from .decoder_rect import Layout, RectDecoder
from .instance import Instance


class BudgetExhausted(RuntimeError):
    """MaxFEs doldu; algoritma döngüsünü sonlandırır."""


@dataclass
class Chromosome:
    perm: np.ndarray       # parça sırası (0..n-1 permütasyonu)
    rot: np.ndarray        # parça başına dönme geni (parça indeksine göre, sıraya göre değil)
    asg: np.ndarray | None = None   # E8: iş kalemi başına yazıcı geni (E1–E9'da yok)

    def copy(self) -> "Chromosome":
        return Chromosome(self.perm.copy(), self.rot.copy(), None if self.asg is None else self.asg.copy())


DECODERS = {"rect": RectDecoder, "poly": PolyDecoder}


class Problem:
    def __init__(self, instance: Instance, max_fes: int, level: str = "rect"):
        if max_fes < 1:
            raise ValueError("max_fes >= 1 olmalı")
        self.instance = instance
        self.max_fes = int(max_fes)
        self.level = level
        self.decoder = DECODERS[level](instance)
        self.n = instance.n
        self.n_rot = len(self.decoder.rotations)
        self.lower_bound = self.decoder.lower_bound            # boşluklu alan sınırı
        self.lower_bound_area = instance.lower_bound(self.decoder.pack_area)
        self._fes = 0
        self.best_f = float("inf")
        self.best: Chromosome | None = None
        self.trace: list[tuple[int, float]] = []      # (FEs, en iyi f) — yalnız iyileşmelerde
        self.last_layout: Layout | None = None        # son evaluate'in yerleşimi (aynı FE; fenotip ölçümü için)

    @property
    def fes(self) -> int:
        return self._fes

    @property
    def remaining(self) -> int:
        return self.max_fes - self._fes

    def random_solution(self, rng: np.random.Generator) -> Chromosome:
        return Chromosome(rng.permutation(self.n).astype(np.int32),
                          rng.integers(0, self.n_rot, self.n).astype(np.int8))

    def evaluate(self, x: Chromosome) -> float:
        if self._fes >= self.max_fes:
            raise BudgetExhausted
        self._fes += 1
        lay = self.decoder.decode(x.perm, x.rot)
        self.last_layout = lay
        f = lay.objective
        if f < self.best_f:
            self.best_f = f
            self.best = x.copy()
            self.trace.append((self._fes, f))
        return f

    def decode(self, x: Chromosome) -> Layout:
        """Analiz/çizim için çözümleme. FEs SAYMAZ; algoritmalar bunu kullanmamalı (testte denetlenir)."""
        return self.decoder.decode(x.perm, x.rot)
