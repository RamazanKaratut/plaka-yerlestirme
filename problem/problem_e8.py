"""E8 problemi: ``Problem`` ile aynı arayüz (FEs sayacı evaluate içinde, bütçe tek durdurma ölçütü) + yazıcı geni.

Kromozom = (perm, rot, asg); asg iş kalemi başına yazıcı indeksidir (bkz. ``decoder_e8``). Algoritmalar asg'yi
``Chromosome.asg`` alanından tanır: GA tek biçimli çaprazlama + 1/m mutasyon, HC/SA ``asg_komsu`` hamleleri.
"""
from __future__ import annotations

import numpy as np

from .decoder_e8 import E8Decoder, E8Layout, E8Veri
from .problem import BudgetExhausted, Chromosome


class E8Problem:
    def __init__(self, veri: E8Veri, max_fes: int, level: str = "rect", mod: str = "renk",
                 sabit_yazici: str | None = None, w_takma: float = 0.5, w_plaka: float = 0.25,
                 tek_profil: bool = False, kule_yasak: dict | None = None, w_bekleme: float = 0.0,
                 sira: str = "takma", w_yas: float = 1.0):
        if max_fes < 1:
            raise ValueError("max_fes >= 1 olmalı")
        self.veri = veri
        self.instance = veri.inst
        self.max_fes = int(max_fes)
        self.level = level
        self.decoder = E8Decoder(veri, level, mod, sabit_yazici, w_takma, w_plaka, tek_profil, kule_yasak,
                                 w_bekleme, sira, w_yas)
        self.n = veri.n
        self.n_rot = len(self.decoder.rotations)
        self.n_asg = len(veri.kalemler)
        self.n_yazici = len(veri.yazicilar)
        self.lower_bound = self.decoder.lower_bound
        self.lower_bound_area = self.lower_bound
        self._fes = 0
        self.best_f = float("inf")
        self.best: Chromosome | None = None
        self.trace: list[tuple[int, float]] = []
        self.last_layout: E8Layout | None = None
        # renk grubu = aynı renk kümesine sahip kalemler (ör. tüm tek renk siyah kalemler)
        gruplar: dict = {}
        for j, (_, r) in enumerate(veri.kalemler):
            gruplar.setdefault(frozenset(r), []).append(j)
        self.gruplar = [np.array(g) for g in gruplar.values()]
        self._uygun_liste = [np.flatnonzero(u) for u in self.decoder.uygun_kalem]

    @property
    def fes(self) -> int:
        return self._fes

    @property
    def remaining(self) -> int:
        return self.max_fes - self._fes

    def random_solution(self, rng: np.random.Generator) -> Chromosome:
        perm = rng.permutation(self.n).astype(np.int32)
        rot = rng.integers(0, self.n_rot, self.n).astype(np.int8)
        asg = np.array([u[rng.integers(len(u))] for u in self._uygun_liste], np.int8)
        return Chromosome(perm, rot, asg)

    def evaluate(self, x: Chromosome) -> float:
        if self._fes >= self.max_fes:
            raise BudgetExhausted
        self._fes += 1
        lay = self.decoder.decode(x.perm, x.rot, x.asg)
        self.last_layout = lay
        f = lay.objective
        if f < self.best_f:
            self.best_f = f
            self.best = x.copy()
            self.trace.append((self._fes, f))
        return f

    def heuristic_solution(self) -> Chromosome:
        """Açgözlü LPT + renk sezgiselinin kromozomu (GA-T tohumu ve referans; FE saymaz)."""
        perm, rot, asg = self.decoder.sezgisel()
        return Chromosome(perm, rot, asg.astype(np.int8))

    def decode(self, x: Chromosome) -> E8Layout:
        """Analiz için çözümleme; FEs SAYMAZ."""
        return self.decoder.decode(x.perm, x.rot, x.asg)

    def asg_komsu(self, y: Chromosome, rng: np.random.Generator, p_y: float = 0.2, p_g: float = 0.1) -> bool:
        """Yazıcı geni hamlesi (yerinde). p_g: bir renk grubunun tüm kalemleri aynı (rastgele) yazıcıya; p_y: bir
        kalemin yazıcısı başka bir yazıcıya. Uygun olmayan atamayı çözümleyici onarır. Uygulandıysa True."""
        r = rng.random()
        if r < p_g:
            g = self.gruplar[int(rng.integers(len(self.gruplar)))]
            y.asg[g] = int(rng.integers(self.n_yazici))
            return True
        if r < p_g + p_y:
            j = int(rng.integers(self.n_asg))
            y.asg[j] = (int(y.asg[j]) + int(rng.integers(1, self.n_yazici))) % self.n_yazici
            return True
        return False
