"""Seviye 2 yerleştirici: gerçek ayak izi çokgenleri, raster (ızgara) üzerinde çok plakalı first-fit + BLF.

Kromozom seviye 1 ile aynı (perm, rot); dönme geni 4 değerli (0/90/180/270°, saat yönünün tersine).

Raster modeli (raporda "raster nesting"; ör. Babu & Babu 2001, Segenreich & Braga 1986):
  * plaka ``res`` mm'lik hücrelere bölünür;
  * her parçanın çokgeni ``gap/2`` kadar büyütülür ve "dokunan her hücre dolu" kuralıyla rasterlanır
    (all-touched; tutucu). İki büyütülmüş çokgenin hücre kümeleri ayrıksa çokgenlerin içleri ayrıktır, yani
    gerçek parçalar arası Öklid uzaklığı >= gap;
  * plakada bir hücre, ancak tamamen "büyütülmüş parçanın bulunabileceği bölge" içindeyse serbesttir: plaka
    kenarından (margin - gap/2) içeride ve yasak bölgelerden (margin - gap/2) uzakta. Böylece gerçek parça
    kenara ve yasak bölgeye en az margin uzak kalır;
  * yerleşim tamsayı hücre ötelemeleriyle yapılır; maske kökeni büyütülmüş çokgenin sınırlayıcı kutusunun
    sol-ön köşesidir. Aday konumlar arasında en alttaki, eşitlikte en soldaki çakışmasız konum seçilir (BL).

Raster, gerçek çokgenin yerine en fazla ~1 hücre fazladan yer kaplar (tutucu); her yerleşim deney sonunda
``validate.check_layout`` ile decoder'dan bağımsız, gerçek çokgenler üzerinde shapely ile denetlenir.
"""
from __future__ import annotations

import numpy as np
import shapely
from numba import njit
from shapely.affinity import rotate, translate
from shapely.geometry import MultiPolygon, Polygon, box
from shapely.ops import unary_union

from .decoder_rect import Layout, objective_value
from .instance import Instance

ROTATIONS = (0, 90, 180, 270)
RES = 1.0
PAY_EPS = 0.05     # mm; buffer'ın çokgen yaklaşımı (quad_segs=4) gerçek yayın en fazla ~0,03 mm içinde kalır


def part_geometry(rings: list) -> Polygon | MultiPolygon:
    g = unary_union([Polygon(r) for r in rings])
    return g if g.is_valid else g.buffer(0)


def rotated(geo, k: int):
    """90k° döndürüp sınırlayıcı kutunun sol-ön köşesini orijine taşır."""
    r = rotate(geo, 90 * k, origin=(0, 0)) if k else geo
    x0, y0, _, _ = r.bounds
    return translate(r, -x0, -y0)


def _hucreler(nx: int, ny: int, res: float, x0: float = 0.0, y0: float = 0.0):
    xs = x0 + np.arange(nx) * res
    ys = y0 + np.arange(ny) * res
    X, Y = np.meshgrid(xs, ys)
    return shapely.box(X, Y, X + res, Y + res)         # (ny, nx)


def rasterize(geo, res: float) -> np.ndarray:
    """all-touched raster; kökeni geo'nun sınırlayıcı kutusunun sol-ön köşesi. (h, w) bool."""
    x0, y0, x1, y1 = geo.bounds
    nx = int(np.ceil((x1 - x0) / res - 1e-9)); ny = int(np.ceil((y1 - y0) / res - 1e-9))
    hc = _hucreler(nx, ny, res, x0, y0)
    shapely.prepare(geo)
    m = shapely.intersects(geo, hc) & ~shapely.touches(geo, hc)
    return m


def _sirali_hucreler(mask: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Maskenin dolu hücreleri; önce kenar hücreleri (çarpışma genelde orada; erken çıkış için)."""
    p = np.pad(mask, 1)
    ic = p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    kenar = mask & ~ic
    ky, kx = np.nonzero(kenar)
    iy, ix = np.nonzero(ic)
    return np.r_[ky, iy].astype(np.int32), np.r_[kx, ix].astype(np.int32)


@njit(cache=True)
def _bl_ara(G, dy, dx, h, w, y_bas):
    ny, nx = G.shape
    nc = dy.size
    for y in range(y_bas, ny - h + 1):
        for x in range(nx - w + 1):
            ok = True
            for k in range(nc):
                if G[y + dy[k], x + dx[k]]:
                    ok = False
                    break
            if ok:
                return y, x
    return -1, -1


@njit(cache=True)
def _koy(G, dy, dx, y, x):
    for k in range(dy.size):
        G[y + dy[k], x + dx[k]] = 1


class _Plaka:
    __slots__ = ("G", "serbest", "basarisiz", "packed", "y_bas")

    def __init__(self, G0: np.ndarray, serbest: int):
        self.G = G0.copy()
        self.serbest = serbest
        self.basarisiz: set = set()        # sığmadığı görülen (tip, dönme); plaka yalnız dolar
        self.packed = 0.0
        self.y_bas = 0                     # bu satırın altında hiç serbest hücre yok


class PolyDecoder:
    rotations = ROTATIONS

    def __init__(self, inst: Instance, res: float = RES, strict: bool = True):
        if inst.polys is None:
            raise ValueError(f"{inst.name}: çokgen seviyesi için örnekte 'poly' alanı gerekli")
        self.inst, self.res = inst, res
        W, D, g, m = inst.plate.width, inst.plate.depth, inst.gap, inst.margin
        ic = m - g / 2.0
        if ic < 0:
            raise ValueError("margin >= gap/2 olmalı")
        bolge = box(ic, ic, W - ic, D - ic)
        if inst.plate.forbidden:
            # Öklid payı: yasak kutunun ic kadar YUVARLAK büyütülmüşü (çokgen yaklaşımı gerçeği dıştan sarsın diye
            # yarıçapa küçük pay eklenir); büyütülmüş parça (gap/2) bunun dışında -> gerçek uzaklık >= margin
            bolge = bolge.difference(unary_union([box(*f).buffer(ic + PAY_EPS, quad_segs=32)
                                                  for f in inst.plate.forbidden]))
        nx, ny = int(W // res), int(D // res)
        shapely.prepare(bolge)
        serbest = shapely.covers(bolge, _hucreler(nx, ny, res))
        self.G0 = (~serbest).astype(np.uint8)
        self.serbest0 = int(serbest.sum())
        self.cap = inst.capacity

        types = inst.type_ids
        self.types = types
        self.geo = [part_geometry(p) for p in inst.polys]
        self.pack_area = np.array([gm.area for gm in self.geo])
        # tip × dönme başına maske
        self.mask: dict[tuple[int, int], tuple] = {}
        self.boyut = np.zeros((inst.n, 4, 2))            # dönmüş gerçek çokgenin (w, d)
        self.ofset = np.zeros((inst.n, 4, 2))            # maske kökeninden gerçek çokgen kutusuna (mm)
        self.fits_empty = np.zeros((inst.n, 4), bool)
        temsil = {}
        for i in range(inst.n):
            temsil.setdefault(int(types[i]), i)
        bos = _Plaka(self.G0, self.serbest0)
        for t, i in temsil.items():
            for k in range(4):
                gr = rotated(self.geo[i], k)
                self.boyut[types == t, k] = gr.bounds[2:]
                buf = gr.buffer(g / 2.0 + PAY_EPS, quad_segs=4)
                mk = rasterize(buf, res)
                dy, dx = _sirali_hucreler(mk)
                h, w = mk.shape
                # maske kökeni = büyütülmüş çokgenin kutusunun sol-ön köşesi; gerçek çokgenin kutusu ona göre ötede
                self.ofset[types == t, k] = (gr.bounds[0] - buf.bounds[0], gr.bounds[1] - buf.bounds[1])
                self.mask[(t, k)] = (dy, dx, h, w, int(mk.sum()))
                y, _ = _bl_ara(bos.G, dy, dx, h, w, 0) if h <= ny and w <= nx else (-1, -1)
                self.fits_empty[types == t, k] = y >= 0
        sigmayan = sorted({inst.part_ids[i] for i in range(inst.n) if not self.fits_empty[i].any()})
        yuksek = sorted({inst.part_ids[i] for i in range(inst.n) if inst.h[i] > inst.plate.height + 1e-7})
        if strict and (sigmayan or yuksek):
            raise ValueError(f"{inst.name}: plakaya sığmayan parçalar: XY {sigmayan}, Z {yuksek}")

    @property
    def lower_bound(self) -> int:
        """Raster alt sınırı: maskeler hücre düzeyinde ayrık olmak zorunda; her parçanın en küçük maskesi
        (dönmeler arasında) toplamı / boş plakanın serbest hücresi."""
        a = sum(min(self.mask[(int(self.types[i]), k)][4] for k in range(4)) for i in range(self.inst.n))
        return int(np.ceil(a / self.serbest0 - 1e-9))

    def decode(self, perm: np.ndarray, rot: np.ndarray) -> Layout:
        inst, res = self.inst, self.res
        n = inst.n
        plate_of = np.empty(n, np.int32)
        xs = np.empty(n); ys = np.empty(n)
        rot_eff = np.asarray(rot, np.int8).copy() & 3
        plakalar: list[_Plaka] = []
        for i in perm:
            t = int(self.types[i])
            k = int(rot_eff[i])
            if not self.fits_empty[i, k]:                 # onarım: sığan ilk dönme (k+1, k+2, ...)
                k = next((k + j) & 3 for j in range(1, 4) if self.fits_empty[i, (k + j) & 3])
            dy, dx, h, w, nc = self.mask[(t, k)]
            yer = None
            for pi, pl in enumerate(plakalar):
                if nc > pl.serbest or (t, k) in pl.basarisiz:
                    continue
                y, x = _bl_ara(pl.G, dy, dx, h, w, pl.y_bas)
                if y < 0:
                    pl.basarisiz.add((t, k))
                    continue
                yer = (pi, y, x)
                break
            if yer is None:
                plakalar.append(_Plaka(self.G0, self.serbest0))
                pl = plakalar[-1]
                y, x = _bl_ara(pl.G, dy, dx, h, w, 0)
                yer = (len(plakalar) - 1, y, x)
            pi, y, x = yer
            pl = plakalar[pi]
            _koy(pl.G, dy, dx, y, x)
            pl.serbest -= nc
            pl.packed += self.pack_area[i]
            while pl.y_bas < pl.G.shape[0] and pl.G[pl.y_bas].all():
                pl.y_bas += 1
            plate_of[i] = pi
            xs[i] = x * res + self.ofset[i, k, 0]                     # gerçek çokgenin kutusunun sol-ön köşesi
            ys[i] = y * res + self.ofset[i, k, 1]
            rot_eff[i] = k
        fill = np.array([p.packed / self.cap for p in plakalar])
        idx = np.arange(n)
        wr, dr = self.boyut[idx, rot_eff, 0], self.boyut[idx, rot_eff, 1]
        return Layout(plate_of, xs, ys, wr, dr, rot_eff, len(plakalar), fill, objective_value(len(plakalar), fill))

    def geometries(self, lay: Layout) -> list:
        """Yerleşimdeki gerçek çokgenler (plaka koordinatı, mm). Denetim ve çizim için; FE saymaz."""
        return [translate(rotated(self.geo[i], int(lay.rot[i])), lay.x[i], lay.y[i]) for i in range(self.inst.n)]
