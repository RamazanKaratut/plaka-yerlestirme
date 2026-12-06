"""Seviye 2 (çokgen, raster) decoder testleri: geçerlilik gerçek çokgenler üzerinde, decoder'dan bağımsız denetlenir."""
from __future__ import annotations

import numpy as np
import pytest
from shapely.geometry import Polygon

from problem.decoder_poly import PolyDecoder, rasterize, rotated
from problem.decoder_rect import RectDecoder
from problem.heuristics import decreasing_area
from problem.instance import PLATES, Instance
from problem.problem import Problem
from problem.validate import check_layout


def _inst(halkalar: list, plate: str = "CC2", qty: int = 1, ad: str = "test") -> Instance:
    polys, w, d, a = [], [], [], []
    for r in halkalar:
        g = Polygon(r)
        x0, y0, x1, y1 = g.bounds
        r = [(x - x0, y - y0) for x, y in r]
        for _ in range(qty):
            polys.append([r]); w.append(x1 - x0); d.append(y1 - y0); a.append(g.area)
    n = len(polys)
    return Instance(ad, PLATES[plate], 3.0, 3.0, np.array(w), np.array(d), np.full(n, 10.0), np.array(a),
                    [f"p{i}" for i in range(n)], polys=polys)


def L(a, b, t):
    return [(0, 0), (a, 0), (a, t), (t, t), (t, b), (0, b)]


def ucgen(a, b):
    return [(0, 0), (a, 0), (0, b)]


def _rastgele_sekiller(rng, n):
    out = []
    for _ in range(n):
        k = rng.integers(3)
        if k == 0:
            out.append(L(rng.uniform(30, 120), rng.uniform(30, 120), rng.uniform(8, 25)))
        elif k == 1:
            out.append(ucgen(rng.uniform(20, 110), rng.uniform(20, 110)))
        else:
            w, d = rng.uniform(10, 80, 2)
            out.append([(0, 0), (w, 0), (w, d), (0, d)])
    return out


@pytest.mark.parametrize("plate", ["CC2", "CC2_KULE", "U1_KULE", "KOBRA_X"])
def test_rastgele_kromozomlar_gecerli(plate):
    rng = np.random.default_rng(7)
    inst = _inst(_rastgele_sekiller(rng, 40), plate)
    dec = PolyDecoder(inst)
    for _ in range(15):
        perm = rng.permutation(inst.n).astype(np.int32)
        rot = rng.integers(0, 4, inst.n).astype(np.int8)
        lay = dec.decode(perm, rot)
        assert check_layout(inst, lay, dec.geometries(lay)) == []
        assert lay.n_plates >= dec.lower_bound
        assert np.all(lay.fill <= 1.0 + 1e-9)


def test_deterministik():
    rng = np.random.default_rng(3)
    inst = _inst(_rastgele_sekiller(rng, 30))
    dec = PolyDecoder(inst)
    perm = rng.permutation(inst.n).astype(np.int32)
    rot = rng.integers(0, 4, inst.n).astype(np.int8)
    a, b = dec.decode(perm, rot), dec.decode(perm, rot)
    assert a.objective == b.objective
    assert np.array_equal(a.x, b.x) and np.array_equal(a.y, b.y) and np.array_equal(a.plate, b.plate)


def test_raster_tutucu():
    """Rasterlanan hücreler çokgeni tamamen örter (hiçbir çokgen noktası boş hücreye düşmez)."""
    g = Polygon(L(57.3, 41.9, 9.1)).buffer(1.5, quad_segs=4)
    g = rotated(g, 0)
    m = rasterize(g, 1.0)
    rng = np.random.default_rng(0)
    from shapely.geometry import Point
    for x, y in rng.uniform(0, 60, (3000, 2)):
        if g.contains(Point(x, y)):
            assert m[int(y), int(x)]


def test_dikdortgende_rect_ile_ayni_plaka_sayisi_yakin():
    """Çokgen = dikdörtgen olduğunda raster decoder seviye 1'den en fazla 1 plaka kötü olabilir (yuvarlama)."""
    rng = np.random.default_rng(11)
    kut = [[(0, 0), (w, 0), (w, d), (0, d)] for w, d in rng.uniform(15, 90, (50, 2))]
    inst = _inst(kut)
    ch = decreasing_area(inst)
    n_rect = RectDecoder(inst).decode(ch.perm, ch.rot).n_plates
    n_poly = PolyDecoder(inst).decode(ch.perm, ch.rot).n_plates
    assert n_poly <= n_rect + 1


def test_icbukey_sekilde_cokgen_kazanir():
    """Büyük L'ler: sınırlayıcı kutuyla tabla başına 4, gerçek şekille iç içe girip daha az plaka."""
    inst = _inst([L(110, 110, 20)], qty=16)
    ch = decreasing_area(inst)
    n_rect = RectDecoder(inst).decode(ch.perm, ch.rot).n_plates
    rot = np.tile(np.array([0, 2], np.int8), 8)          # sırayla 0° ve 180°: iç içe geçebilir
    n_poly = PolyDecoder(inst).decode(ch.perm, rot).n_plates
    assert n_poly < n_rect


def test_problem_fes_ve_dort_donme():
    rng = np.random.default_rng(5)
    inst = _inst(_rastgele_sekiller(rng, 20))
    pr = Problem(inst, 10, "poly")
    assert pr.n_rot == 4
    for _ in range(10):
        pr.evaluate(pr.random_solution(rng))
    assert pr.fes == 10


def test_sigmayan_parca_hata():
    inst = _inst([[(0, 0), (300, 0), (300, 10), (0, 10)]])
    with pytest.raises(ValueError):
        PolyDecoder(inst)
