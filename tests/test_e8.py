"""E8 (çok yazıcı + renk gruplama) çözümleyicisi ve problemi için testler."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from algos import ALGORITHMS
from problem.decoder_e8 import BASLANGIC_YUVA, load_e8
from problem.decoder_rect import Layout
from problem.problem import BudgetExhausted
from problem.problem_e8 import E8Problem
from problem.validate import check_layout

KOK = Path(__file__).resolve().parents[1]
R = {k: KOK / f"instances/real/{k}.json" for k in ("R3-acacak", "R4-karisik-siparis", "R5-buyuk-kafa")}


@pytest.fixture(scope="module")
def veri():
    return {k: load_e8(p) for k, p in R.items()}


def _cozumler(pr: E8Problem, k: int = 6, tohum: int = 0):
    rng = np.random.default_rng(tohum)
    return [pr.random_solution(rng) for _ in range(k)] + [pr.heuristic_solution()]


def _plaka_denetimi(pr: E8Problem, lay) -> list[str]:
    dec = pr.decoder
    hatalar = []
    for k in range(lay.n_plates):
        alt, idx = dec.plaka_ornegi(lay, k)
        sub = Layout(np.zeros(len(idx), np.int32), lay.x[idx], lay.y[idx], lay.w[idx], lay.d[idx], lay.rot[idx], 1,
                     lay.fill[k:k + 1], 0.0)
        hatalar += check_layout(alt, sub, dec.geometries(lay, idx) if pr.level == "poly" else None)
    return hatalar


@pytest.mark.parametrize("ad", ["R3-acacak", "R4-karisik-siparis", "R5-buyuk-kafa"])
def test_gecerli_ve_renk_kurallari(veri, ad):
    v = veri[ad]
    pr = E8Problem(v, 100)
    for x in _cozumler(pr):
        lay = pr.decode(x)
        assert len(lay.plate) == v.n and set(lay.plate.tolist()) == set(range(lay.n_plates))
        # her kopya uygun bir yazıcıda, kalemin tüm kopyaları aynı yazıcıda
        assert pr.decoder.uygun_kalem[np.arange(pr.n_asg), lay.asg].all()
        assert (lay.yazici == lay.asg[v.kalem]).all()
        for k, o in enumerate(lay.plakalar):
            idx = np.flatnonzero(lay.plate == k)
            assert (lay.yazici[idx] == v.yazicilar.index(o["yazici"])).all()
            renk = set().union(*(v.renk[i] for i in idx))
            assert renk == set(o["renkler"])
            if o["kule"]:
                assert len(renk) <= v.yuva[o["yazici"]]
                assert any(len(v.renk[i]) > 1 for i in idx)
            else:
                assert len(renk) == 1
        assert _plaka_denetimi(pr, lay) == []


def test_poly_seviyesi_gecerli(veri):
    pr = E8Problem(veri["R5-buyuk-kafa"], 100, "poly")
    for x in _cozumler(pr, 3):
        assert _plaka_denetimi(pr, pr.decode(x)) == []


def test_filament_takma_elle_sayim(veri):
    v = veri["R4-karisik-siparis"]
    pr = E8Problem(v, 100)
    for x in _cozumler(pr):
        lay = pr.decode(x)
        Y = 0
        for y in v.yazicilar:
            yuva = list(BASLANGIC_YUVA)
            for o in (o for o in lay.plakalar if o["yazici"] == y):
                for s, c in o["takilan"]:
                    yuva[s - 1] = c
                assert yuva == o["yuvalar"]                         # takılanlar yuva dizilimini açıklıyor
                assert set(o["renkler"]) <= set(yuva)               # plakanın tüm renkleri yuvada
                Y += len(o["takilan"])
        assert Y == lay.takma
        # bir plakada takılan sayısı, önceki dizilimde eksik renk sayısına eşit (gereksiz takma yok)
        for y in v.yazicilar:
            once = set(BASLANGIC_YUVA)
            for o in (o for o in lay.plakalar if o["yazici"] == y):
                assert len(o["takilan"]) == len(set(o["renkler"]) - once)
                once = set(o["yuvalar"])


def test_amac_ve_sureler(veri):
    v = veri["R4-karisik-siparis"]
    pr = E8Problem(v, 100, w_takma=0.5, w_plaka=0.25)
    lay = pr.decode(pr.heuristic_solution())
    bitis = np.zeros(3)
    for o in lay.plakalar:
        p = v.yazicilar.index(o["yazici"])
        bitis[p] += o["sure_s"] + len(o["takilan"]) * v.takma_s
    assert np.allclose(bitis, lay.yazici_bitis, atol=0.2 * lay.n_plates)
    assert lay.makespan == pytest.approx(lay.yazici_bitis.max())
    assert lay.objective == pytest.approx(lay.makespan / 3600 + 0.5 * lay.takma + 0.25 * lay.n_plates)


def test_kat_dilimi_degisim_sayisi(veri):
    v = veri["R5-buyuk-kafa"]
    pr = E8Problem(v, 10)
    dec = pr.decoder
    i, j = 0, 1
    ki, kj = int(v.katman[i]), int(v.katman[j])
    beklenen_tek = ki * (len(v.renk[i]) - 1)
    assert dec.degisim_sayisi(np.array([i])) == beklenen_tek
    hi, lo = (i, j) if ki >= kj else (j, i)
    birlesik = len(set(v.renk[i]) | set(v.renk[j]))
    beklenen = int(v.katman[lo]) * (birlesik - 1) + int(v.katman[hi] - v.katman[lo]) * (len(v.renk[hi]) - 1)
    assert dec.degisim_sayisi(np.array([i, j])) == beklenen


def test_siparis_ve_tek_yazici_kipleri(veri):
    v = veri["R4-karisik-siparis"]
    pr = E8Problem(v, 10, mod="siparis")
    for x in _cozumler(pr, 3):
        lay = pr.decode(x)
        for k in range(lay.n_plates):
            assert len({v.siparis[i] for i in np.flatnonzero(lay.plate == k)}) == 1
        assert _plaka_denetimi(pr, lay) == []
    pr = E8Problem(v, 10, sabit_yazici="U1")
    lay = pr.decode(pr.random_solution(np.random.default_rng(1)))
    u = v.yazicilar.index("U1")
    assert (lay.yazici[pr.decoder.uygun_kalem[v.kalem, u]] == u).all()


def test_deterministik_ve_fe_sayaci(veri):
    v = veri["R3-acacak"]
    a, b = E8Problem(v, 50), E8Problem(v, 50)
    xa, xb = a.random_solution(np.random.default_rng(5)), b.random_solution(np.random.default_rng(5))
    assert a.evaluate(xa) == b.evaluate(xb)
    for alg, kw in (("simulated_annealing", dict(t0=1.0, t_end=0.01)), ("ga", dict(pop_size=10, k=2)),
                    ("hill_climbing", {})):
        p = E8Problem(v, 60)
        with pytest.raises(BudgetExhausted):
            ALGORITHMS[alg](p, np.random.default_rng(3), {}, **kw)
        assert p.fes == 60 and p.best.asg is not None
        assert p.decode(p.best).objective == pytest.approx(p.best_f)


def test_komsuluk_yazici_hamleleri(veri):
    v = veri["R4-karisik-siparis"]
    pr = E8Problem(v, 10)
    rng = np.random.default_rng(0)
    x = pr.random_solution(rng)
    degisen = 0
    for _ in range(200):
        y = x.copy()
        if pr.asg_komsu(y, rng, p_y=0.0, p_g=1.0):
            assert len(set(y.asg[np.flatnonzero(y.asg != x.asg)].tolist())) <= 1
            degisen += int((y.asg != x.asg).any())
    assert degisen > 0


# --- adım 10b: modeli slicer'a uydurma ----------------------------------------------------------------------------

@pytest.mark.parametrize("level", ["rect", "poly"])
def test_10b_tek_profil_zarf_ve_kule_yasak(level):
    """tek_profil: figür ve dekor aynı plakada değil; destek_pay: figür zarfı büyür; kule_yasak: yeni bölgeye girilmez
    ve plaka denetimi yeni bölgeyle geçer."""
    yasak = [10.0, 170.0, 60.0, 255.0]
    v0 = load_e8(R["R4-karisik-siparis"])
    v = load_e8(R["R4-karisik-siparis"], destek_pay=4.0)
    fig = np.array([p.startswith("K-FIG-") for p in v.inst.part_ids])
    assert np.allclose(v.inst.w[fig], v0.inst.w[fig] + 8) and np.allclose(v.inst.w[~fig], v0.inst.w[~fig])
    pr = E8Problem(v, 10, level, tek_profil=True, kule_yasak={"KOBRA_X": yasak})
    for x in _cozumler(pr, 4):
        lay = pr.decode(x)
        for k in range(lay.n_plates):
            assert len(set(fig[lay.plate == k])) == 1
            o = lay.plakalar[k]
            if o["yazici"] == "KOBRA_X" and o["kule"]:
                idx = np.flatnonzero(lay.plate == k)
                if level == "poly":   # çokgende kutu değil gerçek ayak izi
                    from shapely.geometry import box
                    assert not any(g.intersects(box(*yasak)) for g in pr.decoder.geometries(lay, idx))
                else:
                    for i in idx:
                        assert not (lay.x[i] < yasak[2] and lay.x[i] + lay.w[i] > yasak[0] and
                                    lay.y[i] < yasak[3] and lay.y[i] + lay.d[i] > yasak[1])
        assert _plaka_denetimi(pr, lay) == []


def test_10b_varsayilan_eski_sonucu_korur(veri):
    """Yeni seçenekler kapalıyken (varsayılan) çözümleyici eski E8 ile aynı."""
    v = veri["R4-karisik-siparis"]
    a, b = E8Problem(v, 10, "rect"), E8Problem(v, 10, "rect", tek_profil=False, kule_yasak=None)
    for x in _cozumler(a, 3):
        assert a.decode(x).objective == b.decode(x).objective


# --- adım 12: sipariş bekleme (karesel akış süresi) ----------------------------------------------------------------

V2 = dict(tek_profil=True, kule_yasak={"KOBRA_X": [15, 177, 52, 250], "U1": [10, 215, 56, 260.5]})
# Adım 12 kodundan ÖNCE kaydedilen değerler (v2 ayarları, destek_pay 6, rastgele tohum 5 → 4 çözüm + sezgisel).
ESKI_F = {
    ("R4-karisik-siparis", "renk"): [204.69838888888887, 326.56556666666665, 222.54327777777775, 296.80267777777783,
                                     139.97206666666665],
    ("R4-karisik-siparis", "siparis"): [216.38172222222224, 340.3371444444445, 234.5639777777778, 288.05668888888886,
                                        144.98285555555555],
    ("R5-buyuk-kafa", "renk"): [166.75092222222224, 308.9258111111111, 224.68656666666666, 227.17125555555555,
                                87.17414444444444],
    ("R5-buyuk-kafa", "siparis"): [249.77251111111113, 399.52950000000004, 244.05203333333336, 256.8801222222222,
                                   126.4799888888889],
}


def _v2(ad: str, mod: str = "renk", **kw) -> E8Problem:
    return E8Problem(load_e8(R[ad], destek_pay=6.0), 10, "rect", mod=mod, **V2, **kw)


def _cozumler5(pr: E8Problem):
    rng = np.random.default_rng(5)
    return [pr.random_solution(rng) for _ in range(4)] + [pr.heuristic_solution()]


@pytest.mark.parametrize("ad,mod", list(ESKI_F))
def test_12_bekleme_kapaliyken_eski_e8_ile_ayni(ad, mod):
    pr = _v2(ad, mod)
    assert [pr.decode(x).objective for x in _cozumler5(pr)] == ESKI_F[(ad, mod)]


def test_12_hazir_zamani_veride(veri):
    v = veri["R4-karisik-siparis"]
    assert v.hazir is not None and v.hazir.shape == (v.n,)
    assert (v.hazir >= 0).all() and (v.hazir <= 7 * 24).all()
    for s in set(v.siparis):     # aynı siparişin kopyaları aynı hazır zamanı
        assert len(set(v.hazir[[i for i in range(v.n) if v.siparis[i] == s]])) == 1


@pytest.mark.parametrize("sira", ["takma", "yas", "perm", "fifo"])
def test_12_bekleme_elle_hesap(sira):
    pr = _v2("R4-karisik-siparis", w_bekleme=0.05, sira=sira)
    v, dec = pr.veri, pr.decoder
    for x in _cozumler5(pr):
        lay = pr.decode(x)
        assert _plaka_denetimi(pr, lay) == []
        # plaka bitişleri: yazıcı içinde baskı sırasıyla (plakalar listesi yazıcı, sonra sıra) birikimli
        bit = {}
        t = np.zeros(len(v.yazicilar))
        for k, o in enumerate(lay.plakalar):
            p = v.yazicilar.index(o["yazici"])
            t[p] += o["sure_s"] + len(o["takilan"]) * v.takma_s
            bit[k] = t[p]
            assert abs(o["bitis_s"] - t[p]) < 2.0   # sure_s 0,1 s yuvarlı
        B = 0.0
        for s in dec.siparisler:
            idx = [i for i in range(v.n) if v.siparis[i] == s]
            C = max(bit[int(lay.plate[i])] for i in idx) / 3600
            B += ((C + v.hazir[idx[0]]) / 24) ** 2
        assert abs(B - lay.bekleme) < 1e-3 * B
        f = lay.makespan / 3600 + 0.5 * lay.takma + 0.25 * lay.n_plates + 0.05 * lay.bekleme
        assert abs(f - lay.objective) < 1e-9


def test_12_sira_kurallari():
    """perm: yazıcı içinde plakalar ilk parçalarının perm konumuna göre; fifo + siparis kipi: en eski sipariş önce."""
    pr = _v2("R4-karisik-siparis", sira="perm")
    v = pr.veri
    for x in _cozumler5(pr):
        lay = pr.decode(x)
        konum = np.empty(v.n, int); konum[x.perm] = np.arange(v.n)
        for y in v.yazicilar:
            ks = [k for k, o in enumerate(lay.plakalar) if o["yazici"] == y]
            ilk = [konum[lay.plate == k].min() for k in ks]
            assert ilk == sorted(ilk)
    pr = _v2("R4-karisik-siparis", mod="siparis", sira="fifo")
    for x in _cozumler5(pr):
        lay = pr.decode(x)
        for y in v.yazicilar:
            ks = [k for k, o in enumerate(lay.plakalar) if o["yazici"] == y]
            yas = [v.hazir[lay.plate == k].max() for k in ks]
            assert yas == sorted(yas, reverse=True)


def test_12_bekleme_agirligi_bekleme_azaltir():
    """Aynı çözümde 'yas' sırası, takma sırasına göre eski siparişleri öne alır: en eski siparişin akışı uzamaz."""
    a = _v2("R4-karisik-siparis")
    b = _v2("R4-karisik-siparis", sira="yas", w_yas=100.0)
    eski = int(np.argmax(a.decoder.sip_hazir))
    for x in _cozumler5(a):
        assert b.decode(x).akis_gun[eski] <= a.decode(x).akis_gun[eski] + 1e-9
