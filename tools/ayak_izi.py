"""Gerçek model dosyalarından (STL / 3MF) parça ayak izi çıkarma.

Bir "parça" = plakaya ayrı konan tek fiziksel nesne. Bir dosyada birden çok nesne olabilir (3MF'te birden çok
nesne, STL'de birbirinden kopuk gövdeler). XY izdüşümleri kesişen gövdeler aynı nesnenin parçasıdır (çok renkli
3MF'te renk parçaları üst üste durur) ve tek parça sayılır.

Ayak izi = gövdenin bütün yüksekliği boyunca XY izdüşümü (yalnız tablaya değen yüz değil): nozul ve kafa, tabladaki
başka parçanın üstünden geçemeyeceği için yerleşimde parçanın tüm gölgesi yer kaplar. Dosyadaki baskı yönü korunur
(tasarımcının/dilimleyicinin seçtiği yön); yalnız tabanı z = 0'a indirilir.

Yöntem (raster, tutucu): yüzey örnek noktaları + köşeler ``res`` mm ızgaraya düşürülür, morfolojik kapama ile
boşluklar kapanır, iç delikler doldurulur, bir hücre dışa büyütülür; hücreler çokgene çevrilip ``res`` toleransla
sadeleştirilir. Çokgen gerçek izdüşümü en fazla ~2·res kadar dıştan sarar (asla içinden geçmez).
Delikler doldurulur: dilimleyicilerin otomatik yerleşimi de parçayı başka parçanın deliğine koymaz.
"""
from __future__ import annotations

import numpy as np
import shapely
from scipy import ndimage
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union

import trimesh

RES = 0.25          # mm, raster çözünürlüğü
MAX_ORNEK = 3_000_000
SPLIT_SINIR = 300_000   # daha büyük ağlar (figür taramaları) bölünmez; 3MF nesneleri zaten ayrı gelir


def govdeler(path: str) -> list[trimesh.Trimesh]:
    """Dosyadaki bütün gövdeler, sahne dönüşümleri uygulanmış (mm)."""
    sahne = trimesh.load(path, force="scene")
    out = []
    for dugum in sahne.graph.nodes_geometry:
        T, ad = sahne.graph[dugum]
        g = sahne.geometry[ad]
        if not isinstance(g, trimesh.Trimesh) or len(g.faces) == 0:
            continue
        m = g.copy()
        m.apply_transform(T)
        out.extend(m.split(only_watertight=False) if len(m.faces) < SPLIT_SINIR else [m])
    return [m for m in out if len(m.faces) >= 4 and m.area > 1.0]


def nesnelere_grupla(gov: list[trimesh.Trimesh], tol: float = 0.05) -> list[trimesh.Trimesh]:
    """XY sınırlayıcı kutuları kesişen gövdeleri birleştirir (birleşim-bul)."""
    n = len(gov)
    b = np.array([m.bounds[:, :2].ravel() for m in gov])          # x0 y0 x1 y1
    ata = list(range(n))

    def bul(i):
        while ata[i] != i:
            ata[i] = ata[ata[i]]
            i = ata[i]
        return i

    for i in range(n):
        ort = ((b[i, 0] < b[:, 2] + tol) & (b[:, 0] < b[i, 2] + tol) &
               (b[i, 1] < b[:, 3] + tol) & (b[:, 1] < b[i, 3] + tol))
        for j in np.nonzero(ort)[0]:
            if j > i:
                ata[bul(j)] = bul(i)
    gruplar: dict[int, list] = {}
    for i in range(n):
        gruplar.setdefault(bul(i), []).append(gov[i])
    return [trimesh.util.concatenate(g) if len(g) > 1 else g[0] for g in gruplar.values()]


def izdusum(m: trimesh.Trimesh, res: float = RES) -> Polygon | MultiPolygon:
    v = m.vertices[:, :2]
    k = int(min(MAX_ORNEK, max(50_000, m.area / (res * 0.5) ** 2)))
    ornek, _ = trimesh.sample.sample_surface(m, k, seed=0)
    p = np.vstack([v, ornek[:, :2]])
    lo = p.min(axis=0) - 2 * res
    ij = np.floor((p - lo) / res).astype(np.int64)
    nx, ny = ij[:, 0].max() + 3, ij[:, 1].max() + 3
    izgara = np.zeros((ny, nx), bool)
    izgara[ij[:, 1], ij[:, 0]] = True
    izgara = ndimage.binary_closing(izgara, iterations=2, border_value=0)
    izgara = ndimage.binary_fill_holes(izgara)
    izgara = ndimage.binary_dilation(izgara, iterations=1)
    # satır koşularını kutulara çevir
    kutular = []
    for y in range(ny):
        satir = izgara[y]
        if not satir.any():
            continue
        d = np.diff(np.r_[0, satir.astype(np.int8), 0])
        bas, son = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
        for a, s in zip(bas, son):
            kutular.append((a, y, s, y + 1))
    k = np.array(kutular, float) * res
    k[:, [0, 2]] += lo[0]
    k[:, [1, 3]] += lo[1]
    geo = shapely.union_all(shapely.box(k[:, 0], k[:, 1], k[:, 2], k[:, 3]))
    geo = geo.simplify(res, preserve_topology=True)
    # delikleri at
    if isinstance(geo, Polygon):
        return Polygon(geo.exterior)
    return unary_union([Polygon(g.exterior) for g in geo.geoms])


def parcalar(path: str) -> list[dict]:
    """Dosyadaki her nesne için {w, d, h, area, poly (halka listesi, sol-ön köşe orijinde), faces}."""
    out = []
    for m in nesnelere_grupla(govdeler(path)):
        z0, z1 = m.bounds[0, 2], m.bounds[1, 2]
        geo = izdusum(m)
        x0, y0, x1, y1 = geo.bounds
        geo = shapely.affinity.translate(geo, -x0, -y0)
        halkalar = [np.round(np.asarray(g.exterior.coords)[:-1], 2).tolist()
                    for g in (geo.geoms if isinstance(geo, MultiPolygon) else [geo])]
        out.append(dict(w=round(x1 - x0, 2), d=round(y1 - y0, 2), h=round(z1 - z0, 2),
                        area=round(geo.area, 1), poly=halkalar, faces=int(len(m.faces))))
    return out


def ayni_parca(a: dict, b: dict, tol: float = 0.01) -> bool:
    """Aynı dosyadaki kopyalar (ör. tablada 5 adet): ölçü ve alan %1 içinde eşit."""
    return all(abs(a[k] - b[k]) <= tol * max(abs(a[k]), 1.0) for k in ("w", "d", "h", "area"))


if __name__ == "__main__":
    import sys
    import time
    for f in sys.argv[1:]:
        t = time.time()
        ps = parcalar(f)
        print(f"== {f.split('/')[-1]}  {len(ps)} nesne  {time.time() - t:.1f} s")
        for p in ps:
            print(f"   {p['w']:7.1f} x {p['d']:7.1f} x h {p['h']:6.1f}  alan {p['area']:8.0f} "
                  f"(kutu %{100 * p['area'] / (p['w'] * p['d']):.0f})  halka {len(p['poly'])}  yüz {p['faces']}")
