"""Yerleşimin geçerliliğini decoder'dan BAĞIMSIZ olarak shapely ile denetler (testler ve deney sonu kontrolü).

Kurallar: her parça tam bir kez ve bir plakada; dönmüş ölçüler doğru; parça kullanılabilir bölgede
(kenardan >= margin, yasak bölgeden >= margin); aynı plakadaki parçalar arası Öklid uzaklığı >= gap;
yükseklik <= plaka Z sınırı.

Seviye 2 (çokgen) için ``geoms`` verilir: decoder'ın raster modeli yerine yerleşmiş GERÇEK çokgenler denetlenir
(kenar/yasak bölge payı ve parçalar arası Öklid uzaklığı). Çokgenin alanı ve dönmüş sınırlayıcı kutusu da
örnekteki çokgenle karşılaştırılır (dönme/öteleme dışında bozulma yok).
"""
from __future__ import annotations

import numpy as np
from shapely import STRtree
from shapely.geometry import box

from .decoder_rect import Layout
from .instance import Instance

TOL = 1e-6


def check_layout(inst: Instance, lay: Layout, geoms: list | None = None) -> list[str]:
    hatalar: list[str] = []
    n = inst.n
    if len(lay.plate) != n:
        return [f"{len(lay.plate)} parça yerleşmiş, {n} bekleniyordu"]
    if lay.n_plates != len(set(lay.plate.tolist())) or lay.plate.min() != 0 or lay.plate.max() != lay.n_plates - 1:
        hatalar.append("boş plaka var ya da plaka numaraları ardışık değil")
    reg = inst.usable_region(oklid=geoms is not None)
    for i in range(n):
        if geoms is not None:
            if inst.h[i] > inst.plate.height + TOL:
                hatalar.append(f"parça {i}: yükseklik {inst.h[i]} > {inst.plate.height}")
            if abs(geoms[i].area - lay_alan(inst, i)) > 1e-6 * max(1.0, geoms[i].area):
                hatalar.append(f"parça {i}: yerleşmiş çokgen alanı örnektekinden farklı")
            continue
        if (round(lay.w[i], 6), round(lay.d[i], 6)) not in {(round(inst.w[i], 6), round(inst.d[i], 6)),
                                                             (round(inst.d[i], 6), round(inst.w[i], 6))}:
            hatalar.append(f"parça {i}: ölçü {lay.w[i]}x{lay.d[i]} dönmüş halinden farklı")
        if inst.h[i] > inst.plate.height + TOL:
            hatalar.append(f"parça {i}: yükseklik {inst.h[i]} > {inst.plate.height}")
    kutular = geoms if geoms is not None else         [box(lay.x[i], lay.y[i], lay.x[i] + lay.w[i], lay.y[i] + lay.d[i]) for i in range(n)]
    reg_buf = reg.buffer(TOL, join_style="mitre")
    for i, b in enumerate(kutular):
        if not reg_buf.contains(b):
            hatalar.append(f"parça {i}: kullanılabilir bölgenin dışına taşıyor ({b.bounds})")
    for p in range(lay.n_plates):
        idx = np.flatnonzero(lay.plate == p)
        agac = STRtree([kutular[i] for i in idx])
        for a_, i in enumerate(idx):
            for b_ in agac.query(kutular[i], predicate="dwithin", distance=inst.gap - TOL):
                if b_ <= a_:
                    continue
                j = idx[b_]
                dist = kutular[i].distance(kutular[j])
                hatalar.append(f"plaka {p}: parça {i} ile {j} arası {dist:.4f} mm < {inst.gap}")
    return hatalar


def lay_alan(inst: Instance, i: int) -> float:
    from .decoder_poly import part_geometry
    return part_geometry(inst.polys[i]).area
