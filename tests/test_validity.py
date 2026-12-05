"""Yerleşim geçerliliği: decoder'ın her kromozomu geçerli bir yerleşime çözdüğünü bağımsız denetimle sınar."""
from __future__ import annotations

import itertools
from pathlib import Path

import numpy as np
import pytest

from problem.decoder_rect import RectDecoder, _bl_position, _PlateState
from problem.instance import PLATES, Instance, load_instance
from problem.problem import Problem
from problem.validate import check_layout

KOK = Path(__file__).resolve().parent.parent
SENTETIK = sorted((KOK / "instances" / "synthetic").glob("*.json"))


def make_instance(w, d, h=None, plate="CC2", gap=3.0, margin=3.0) -> Instance:
    w = np.asarray(w, float); d = np.asarray(d, float)
    h = np.full(len(w), 10.0) if h is None else np.asarray(h, float)
    return Instance("test", PLATES[plate], gap, margin, w, d, h, w * d, [f"p{i}" for i in range(len(w))])


@pytest.mark.parametrize("yol", SENTETIK, ids=lambda p: p.stem)
@pytest.mark.parametrize("plate", list(PLATES))
def test_random_chromosomes_are_valid(yol, plate):
    inst = load_instance(yol, plate=plate)
    p = Problem(inst, 10**9)
    rng = np.random.default_rng(1)
    for _ in range(8 if inst.n >= 100 else 20):
        lay = p.decode(p.random_solution(rng))
        assert check_layout(inst, lay) == []
        assert lay.n_plates >= p.lower_bound
        assert lay.n_plates <= lay.objective < lay.n_plates + 1
        assert np.all(lay.fill <= 1 + 1e-9) and np.all(lay.fill > 0)


@pytest.mark.parametrize("gap,margin", [(0.0, 0.0), (3.0, 3.0), (5.0, 1.0), (1.0, 8.0)])
def test_gap_margin_variants(gap, margin):
    rng = np.random.default_rng(7)
    inst = make_instance(rng.uniform(10, 90, 60).round(1), rng.uniform(10, 90, 60).round(1), gap=gap, margin=margin)
    p = Problem(inst, 10**9)
    for _ in range(20):
        assert check_layout(inst, p.decode(p.random_solution(rng))) == []


def test_known_layout_four_squares():
    inst = make_instance([100] * 4, [100] * 4)
    lay = RectDecoder(inst).decode(np.arange(4), np.zeros(4, np.int8))
    assert lay.n_plates == 1
    assert sorted(zip(lay.x.tolist(), lay.y.tolist())) == [(3, 3), (3, 106), (106, 3), (106, 106)]


def test_forbidden_zone_is_avoided():
    # CC2 yasak bölgesi x 246-256, y 0-20 (sağ ön). 245 mm uzun parça ön sıraya sığamaz: yasak bölgeye
    # margin kadar uzak kalması için y >= 23 olmalı.
    inst = make_instance([245.0], [30.0])
    lay = RectDecoder(inst).decode(np.arange(1), np.zeros(1, np.int8))
    assert lay.y[0] == pytest.approx(23.0)
    assert check_layout(inst, lay) == []
    # Kobra X'te yasak bölge yok: ön sıraya oturur
    inst2 = make_instance([245.0], [30.0], plate="KOBRA_X")
    assert RectDecoder(inst2).decode(np.arange(1), np.zeros(1, np.int8)).y[0] == pytest.approx(3.0)


def test_rotation_repair_when_only_one_orientation_fits():
    # CC2'de 250x240 parça: yatayda tüm genişliği kaplar, yasak bölge yüzünden y >= 23 olmalı -> 23+240 > 253,
    # sığmaz. Dikeyde (240x250) sağ kenar 243'te kalır -> sığar. Gen 0° dese de decoder 90°'ye çevirir.
    inst = make_instance([250.0, 30.0], [240.0, 30.0])
    dec = RectDecoder(inst)
    assert dec.fits_empty[0].tolist() == [False, True]
    for r in (0, 1):
        lay = dec.decode(np.arange(2), np.array([r, 0], np.int8))
        assert lay.rot[0] == 1
        assert check_layout(inst, lay) == []


def test_oversize_and_too_tall_parts_are_rejected():
    with pytest.raises(ValueError, match="sığmayan"):
        RectDecoder(make_instance([300.0], [20.0]))
    with pytest.raises(ValueError, match="sığmayan"):
        RectDecoder(make_instance([20.0], [20.0], h=[300.0]))


def _brute_force_bl(rects, w, d, W, D):
    """Tamsayı ızgarada en alt, sonra en sol çakışmasız konum (aday kümesi tamlığının kanıtı için)."""
    for y in range(0, int(D - d) + 1):
        for x in range(0, int(W - w) + 1):
            if all(x >= x1 or x + w <= x0 or y >= y1 or y + d <= y0 for x0, y0, x1, y1 in rects):
                return float(x), float(y)
    return None


def test_bl_candidates_match_brute_force():
    rng = np.random.default_rng(3)
    W = D = 40
    for _ in range(300):
        st = _PlateState(20, [], W * D)
        rects = []
        for _ in range(rng.integers(0, 7)):
            w, d = int(rng.integers(3, 15)), int(rng.integers(3, 15))
            pos = _brute_force_bl(rects, w, d, W, D)
            if pos is None:
                continue
            rects.append((pos[0], pos[1], pos[0] + w, pos[1] + d))
            st.push(*rects[-1])
        w, d = int(rng.integers(2, 20)), int(rng.integers(2, 20))
        assert _bl_position(st, w, d, W, D) == _brute_force_bl(rects, w, d, W, D)


def test_decoder_is_deterministic():
    inst = load_instance(SENTETIK[0])
    dec = RectDecoder(inst)
    rng = np.random.default_rng(5)
    perm, rot = rng.permutation(inst.n), rng.integers(0, 2, inst.n).astype(np.int8)
    a, b = dec.decode(perm, rot), dec.decode(perm.copy(), rot.copy())
    assert a.objective == b.objective
    for k in ("plate", "x", "y", "rot"):
        assert np.array_equal(getattr(a, k), getattr(b, k))


def test_every_permutation_small_instance_valid():
    inst = make_instance([120, 90, 60, 130, 70], [80, 120, 100, 50, 140])
    dec = RectDecoder(inst)
    for perm in itertools.permutations(range(5)):
        for rot in itertools.product((0, 1), repeat=5):
            assert check_layout(inst, dec.decode(np.array(perm), np.array(rot, np.int8))) == []


@pytest.mark.parametrize("yol", SENTETIK, ids=lambda p: p.stem)
def test_gap_lower_bound_is_tighter_and_respected(yol):
    inst = load_instance(yol)
    p = Problem(inst, 10**9)
    assert p.lower_bound >= p.lower_bound_area >= 1
    from problem.heuristics import decreasing_area
    lay = p.decode(decreasing_area(inst))
    assert check_layout(inst, lay) == [] and lay.n_plates >= p.lower_bound


def test_u1_tower_blocks_mid_left_edge():
    """U1 kulesi (sol kenar ortası) dolu: sol kenara dayalı 60 mm parçalar kuleyi atlayarak dizilir."""
    from problem.decoder_rect import RectDecoder
    inst = make_instance([60.0] * 6, [60.0] * 6, plate="U1_KULE")
    lay = RectDecoder(inst).decode(np.arange(6), np.zeros(6, np.int8))
    assert check_layout(inst, lay) == []
    kule = PLATES["U1_KULE"].forbidden[0]
    for x, y, w, d in zip(lay.x, lay.y, lay.w, lay.d):
        ayrik = x + w + 3 <= kule[0] + 1e-9 or x >= kule[2] + 3 - 1e-9 or y + d + 3 <= kule[1] + 1e-9 or y >= kule[3] + 3 - 1e-9
        assert ayrik


@pytest.mark.parametrize("plaka", ["CC2_KULE", "KOBRA_X_KULE"])
def test_cc2_kobra_tower_regions_respected(plaka):
    """CC2 ve Kobra X kule yasak bölgeleri plakanın içinde ve hiçbir parça onlara (ve CC2'nin sağ ön yasağına) girmez."""
    from problem.decoder_rect import RectDecoder
    pl = PLATES[plaka]
    for x0, y0, x1, y1 in pl.forbidden:
        assert 0 <= x0 < x1 <= pl.width and 0 <= y0 < y1 <= pl.depth
    inst = make_instance([40.0] * 30, [30.0] * 30, plate=plaka)
    lay = RectDecoder(inst).decode(np.arange(30), np.zeros(30, np.int8))
    assert check_layout(inst, lay) == []
    for x, y, w, d in zip(lay.x, lay.y, lay.w, lay.d):
        for k in pl.forbidden:
            assert x + w + 3 <= k[0] + 1e-9 or x >= k[2] + 3 - 1e-9 or y + d + 3 <= k[1] + 1e-9 or y >= k[3] + 3 - 1e-9
