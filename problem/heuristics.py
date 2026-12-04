"""Deterministik referans sezgisel (optimizasyon değil, 1 çözüm): alan azalan sıra + uzun kenar x yönünde.

Uygulamadaki gibi "büyükten küçüğe diz" pratiğinin karşılığıdır. Deney tablolarında ve yakınsama
grafiklerinde kesikli referans çizgisi olarak verilir; protokoldeki algoritmalarla aynı bütçe kuralına tabi değildir.
"""
from __future__ import annotations

import numpy as np

from .problem import Chromosome
from .instance import Instance


def decreasing_area(inst: Instance) -> Chromosome:
    perm = np.argsort(-(inst.w * inst.d), kind="stable").astype(np.int32)
    rot = (inst.d > inst.w).astype(np.int8)
    return Chromosome(perm, rot)
