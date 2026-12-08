"""Seviye 1 yerleştirici (decoder): sınırlayıcı dikdörtgenler, çok plakalı first-fit + bottom-left-fill.

Kromozom = (perm, rot). Parçalar perm sırasıyla alınır; her parça, açık plakalar 1, 2, ... sırasıyla
denenir ve sığdığı ilk plakada en alttaki, eşitlikte en soldaki konuma (BL ölçütü, delikler dahil) konur.
Hiçbir plakaya sığmazsa yeni plaka açılır. Böylece her kromozom geçerli bir yerleşime çözülür.

Boşluk işleme: her parça ``gap`` kadar büyütülür (w+g, d+g) ve kenardan ``margin`` içeride, (W-2m+g) x (D-2m+g)
boyutlu bir "çerçeveye" yerleştirilir. Büyütülmüş dikdörtgenler çakışmıyorsa gerçek parçalar arasında
en az ``gap`` mm vardır. Yasak bölgeler çerçeveye önceden konmuş engeller olarak girer (kenar payı kadar uzak).

BL konumunun aday kümesi tamdır: en alttaki/en soldaki geçerli konumda parçanın alt kenarı y=0'a ya da
bir dikdörtgenin üst kenarına, sol kenarı x=0'a ya da bir dikdörtgenin sağ kenarına dayanır.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from shapely.geometry import box
from shapely.ops import unary_union

from .instance import Instance

EPS = 1e-7
ROTATIONS = (0, 90)        # dikdörtgende 180° = 0° ve 270° = 90°; dönme geni bu yüzden 2 değerli


@dataclass
class Layout:
    plate: np.ndarray      # (n,) parçanın plaka indeksi
    x: np.ndarray          # (n,) gerçek parçanın sol-ön köşesi, plaka koordinatı (mm)
    y: np.ndarray
    w: np.ndarray          # (n,) dönmüş gerçek ölçüler
    d: np.ndarray
    rot: np.ndarray        # (n,) uygulanan dönme indeksi (onarım sonrası)
    n_plates: int
    fill: np.ndarray       # (n_plates,) paketlenen alan / plaka kapasitesi
    objective: float


def objective_value(n_plates: int, fill: np.ndarray) -> float:
    """f = N + (1 - sum(u_i^2) / N). İkinci terim [0, 1) aralığında: önce plaka sayısı, eşitlikte
    doluluğu birkaç plakada toplayan (son plakayı boşaltmaya yaklaşan) yerleşim kazanır (Falkenauer tipi)."""
    return float(n_plates + 1.0 - np.sum(fill ** 2) / n_plates)


class _PlateState:
    __slots__ = ("x0", "y0", "x1", "y1", "k", "free", "failed", "packed")

    def __init__(self, size: int, obstacles: list[tuple[float, float, float, float]], free: float):
        self.x0 = np.empty(size); self.y0 = np.empty(size)
        self.x1 = np.empty(size); self.y1 = np.empty(size)
        self.k = 0
        for o in obstacles:
            self.push(*o)
        self.free = free          # büyütülmüş ölçülerle kalan alan (gerekli koşul kontrolü için)
        self.failed: list[tuple[float, float]] = []   # sığmadığı görülen (w, d); plaka yalnız dolar
        self.packed = 0.0         # yerleşen gerçek alan

    def push(self, x0, y0, x1, y1):
        k = self.k
        self.x0[k], self.y0[k], self.x1[k], self.y1[k] = x0, y0, x1, y1
        self.k = k + 1

    def known_to_fail(self, w: float, d: float) -> bool:
        return any(fw <= w + EPS and fd <= d + EPS for fw, fd in self.failed)

    def add_failed(self, w: float, d: float) -> None:
        self.failed = [(fw, fd) for fw, fd in self.failed if not (fw >= w - EPS and fd >= d - EPS)]
        self.failed.append((w, d))


def _bl_position(st: _PlateState, w: float, d: float, Wc: float, Dc: float):
    """En alttaki, eşitlikte en soldaki çakışmasız konum; yoksa None."""
    k = st.k
    xs = np.empty(k + 1); xs[0] = 0.0; xs[1:] = st.x1[:k]
    ys = np.empty(k + 1); ys[0] = 0.0; ys[1:] = st.y1[:k]
    xs = xs[xs + w <= Wc + EPS]
    ys = ys[ys + d <= Dc + EPS]
    if xs.size == 0 or ys.size == 0:
        return None
    xs.sort(); ys.sort()                      # tekrarlar zararsız: argmax ilk geçerli adayı seçer
    if k == 0:
        return float(xs[0]), float(ys[0])
    X0, X1, Y0, Y1 = st.x0[:k], st.x1[:k], st.y0[:k], st.y1[:k]
    A = ((xs[:, None] < X1 - EPS) & (xs[:, None] + w > X0 + EPS)).astype(np.float32)   # (nx, k) x'te örtüşme
    B = ((ys[:, None] < Y1 - EPS) & (ys[:, None] + d > Y0 + EPS)).astype(np.float32)   # (ny, k) y'de örtüşme
    free = (B @ A.T) < 0.5                    # (ny, nx): çakışan dikdörtgen sayısı 0 olan adaylar
    rows = free.any(axis=1)
    if not rows.any():
        return None
    iy = int(rows.argmax())
    ix = int(free[iy].argmax())
    return float(xs[ix]), float(ys[iy])


class RectDecoder:
    rotations = ROTATIONS

    def __init__(self, inst: Instance, strict: bool = True):
        """strict=False: plakaya hiç sığmayan parça hata vermez, ``fits_empty`` satırı False kalır (E8'de o yazıcı
        / plaka türü bu parça için uygun değil demektir)."""
        self.inst = inst
        W, D, g, m = inst.plate.width, inst.plate.depth, inst.gap, inst.margin
        self.Wc, self.Dc = W - 2 * m + g, D - 2 * m + g
        obs = []
        for fx0, fy0, fx1, fy1 in inst.plate.forbidden:
            ox0, oy0 = max(0.0, fx0 - 2 * m + g), max(0.0, fy0 - 2 * m + g)
            ox1, oy1 = min(self.Wc, fx1), min(self.Dc, fy1)
            if ox1 > ox0 and oy1 > oy0:
                obs.append((ox0, oy0, ox1, oy1))
        self.obstacles = obs
        obs_area = unary_union([box(*o) for o in obs]).area if obs else 0.0
        self.free0 = self.Wc * self.Dc - obs_area
        self.cap = inst.capacity
        self.pack_area = inst.w * inst.d                    # seviye 1'de paketlenen alan = dikdörtgen
        # dönme indeksine göre büyütülmüş ölçüler: dims[r][0] = x, dims[r][1] = y
        self.dims = [(inst.w + g, inst.d + g), (inst.d + g, inst.w + g)]
        self.fits_empty = np.zeros((inst.n, 2), bool)
        for i in range(inst.n):
            for r in (0, 1):
                st = self._new_plate(1)
                self.fits_empty[i, r] = _bl_position(st, self.dims[r][0][i], self.dims[r][1][i],
                                                     self.Wc, self.Dc) is not None
        sigmayan = [inst.part_ids[i] for i in range(inst.n) if not self.fits_empty[i].any()]
        yuksek = [inst.part_ids[i] for i in range(inst.n) if inst.h[i] > inst.plate.height + EPS]
        if strict and (sigmayan or yuksek):
            raise ValueError(f"{inst.name}: plakaya sığmayan parçalar: XY {sorted(set(sigmayan))}, "
                             f"Z {sorted(set(yuksek))}")

    @property
    def lower_bound(self) -> int:
        """Boşluklu alan alt sınırı: büyütülmüş parçalar (w+g)(d+g) çerçeveye (engeller hariç) örtüşmeden girmek
        zorunda olduğundan ceil(toplam büyütülmüş alan / çerçeve serbest alanı) geçerli bir alt sınırdır
        (eksen hizalı boşluk modelinde). Salt alan sınırından (Instance.lower_bound) daha sıkıdır."""
        a = (self.dims[0][0] * self.dims[0][1]).sum()
        return int(np.ceil(a / self.free0 - 1e-9))

    def _new_plate(self, size: int) -> _PlateState:
        return _PlateState(size + len(self.obstacles), self.obstacles, self.free0)

    def decode(self, perm: np.ndarray, rot: np.ndarray) -> Layout:
        inst = self.inst
        n = inst.n
        g, m = inst.gap, inst.margin
        plate_of = np.empty(n, np.int32)
        xs = np.empty(n); ys = np.empty(n)
        rot_eff = np.asarray(rot, np.int8).copy()
        plates: list[_PlateState] = []
        for i in perm:
            r = int(rot_eff[i]) & 1
            yer = None
            if self.fits_empty[i, r]:
                w, d = self.dims[r][0][i], self.dims[r][1][i]
                a = w * d
                for pi, st in enumerate(plates):
                    if a > st.free + EPS or st.known_to_fail(w, d):
                        continue
                    pos = _bl_position(st, w, d, self.Wc, self.Dc)
                    if pos is None:
                        st.add_failed(w, d)
                        continue
                    yer = (pi, pos)
                    break
            if yer is None:                       # yeni plaka; gen yönü boş plakaya sığmıyorsa çevir (onarım)
                if not self.fits_empty[i, r]:
                    r = 1 - r
                w, d = self.dims[r][0][i], self.dims[r][1][i]
                plates.append(self._new_plate(n))
                pos = _bl_position(plates[-1], w, d, self.Wc, self.Dc)
                yer = (len(plates) - 1, pos)
            pi, (x, y) = yer
            st = plates[pi]
            st.push(x, y, x + w, y + d)
            st.free -= w * d
            st.packed += self.pack_area[i]
            plate_of[i] = pi
            xs[i], ys[i] = x + m, y + m
            rot_eff[i] = r
        wr = np.where(rot_eff == 1, inst.d, inst.w)
        dr = np.where(rot_eff == 1, inst.w, inst.d)
        fill = np.array([st.packed / self.cap for st in plates])
        return Layout(plate_of, xs, ys, wr, dr, rot_eff, len(plates), fill, objective_value(len(plates), fill))
