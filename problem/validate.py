"""Yerleşimin geçerliliğini decoder'dan BAĞIMSIZ olarak shapely ile denetler (testler ve deney sonu kontrolü).

Kurallar: her parça tam bir kez ve bir plakada; dönmüş ölçüler doğru; parça kullanılabilir bölgede
(kenardan >= margin, yasak bölgeden >= margin); aynı plakadaki parçalar arası Öklid uzaklığı >= gap;
yükseklik <= plaka Z sınırı.
"""
from __future__ import annotations

import numpy as np
from shapely.geometry import box

from .decoder_rect import Layout
from .instance import Instance

TOL = 1e-6


def check_layout(inst: Instance, lay: Layout) -> list[str]:
    hatalar: list[str] = []
    n = inst.n
    if len(lay.plate) != n:
        return [f"{len(lay.plate)} parça yerleşmiş, {n} bekleniyordu"]
    if lay.n_plates != len(set(lay.plate.tolist())) or lay.plate.min() != 0 or lay.plate.max() != lay.n_plates - 1:
        hatalar.append("boş plaka var ya da plaka numaraları ardışık değil")
    reg = inst.usable_region()
    for i in range(n):
        if (round(lay.w[i], 6), round(lay.d[i], 6)) not in {(round(inst.w[i], 6), round(inst.d[i], 6)),
                                                             (round(inst.d[i], 6), round(inst.w[i], 6))}:
            hatalar.append(f"parça {i}: ölçü {lay.w[i]}x{lay.d[i]} dönmüş halinden farklı")
        if inst.h[i] > inst.plate.height + TOL:
            hatalar.append(f"parça {i}: yükseklik {inst.h[i]} > {inst.plate.height}")
    kutular = [box(lay.x[i], lay.y[i], lay.x[i] + lay.w[i], lay.y[i] + lay.d[i]) for i in range(n)]
    reg_buf = reg.buffer(TOL, join_style="mitre")
    for i, b in enumerate(kutular):
        if not reg_buf.contains(b):
            hatalar.append(f"parça {i}: kullanılabilir bölgenin dışına taşıyor ({b.bounds})")
    for p in range(lay.n_plates):
        idx = np.flatnonzero(lay.plate == p)
        for a_ in range(len(idx)):
            for b_ in range(a_ + 1, len(idx)):
                i, j = idx[a_], idx[b_]
                dist = kutular[i].distance(kutular[j])
                if dist < inst.gap - TOL:
                    hatalar.append(f"plaka {p}: parça {i} ile {j} arası {dist:.4f} mm < {inst.gap}")
    return hatalar
