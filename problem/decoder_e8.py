"""E8 çözümleyicisi: çok yazıcılı atama + renge göre gruplama + plaka sırası + filament takma sayımı.

Kromozom = (perm, rot, asg). ``asg`` iş kalemi (aynı model + aynı renkler) başına yazıcı genidir; aynı kalemin
kopyaları aynı yazıcıda basılır. Çözümleme (docs/PLAN_E8.md adım 3 ve 5):

1. Kalem, geni gösterdiği yazıcıya uygun değilse (plakaya sığmıyor ya da renk sayısı yuva sayısını aşıyor)
   sıradaki uygun yazıcıya kaydırılır (onarım; her kromozom geçerli çözüme çözülür).
2. Her yazıcıda çok renkli kopyalar perm sırasıyla kuleli plakalara (``<yazıcı>_KULE``) first-fit dizilir: kopya,
   renk kümesiyle birleşimi yuva sayısını aşmayan ve geometrik olarak sığdığı ilk plakaya girer; yoksa yeni kuleli
   plaka açılır.
3. Tek renkli kopyalar perm sırasıyla önce rengi kümesinde olan kuleli plakalara, sonra aynı renkteki kulesiz
   plakalara first-fit; yoksa o renkte yeni kulesiz plaka. Böylece aynı renkteki parçalar siparişten bağımsız aynı
   plakada toplanır ("siyahı takınca öbür siparişin siyahını da koy").
4. Yerleştirme seviye 1'de BL (``decoder_rect``), seviye 2'de raster çokgen BL (``decoder_poly``) ile.
5. Plaka sırası (yazıcı başına, açgözlü): sıradaki plaka en az filament takma gerektiren; eşitlikte süresi uzun
   olan. Yuvalar başta 1 beyaz, 2 siyah, 3 ten, 4 kırmızı; eksik renk, plakada kullanılmayan ve en uzun süredir
   kullanılmayan yuvaya takılır (1 takma).

Süre (s): plaka = hazırlık + Σ parça süresi + [kuleli] renk değişimi sayısı × değişim süresi; değişim sayısı kat
dilimi modeliyle (``degisim_sayisi``): her katta o kata ulaşan parçaların renk birleşimi − 1.
Yazıcı bitişi = Σ plaka + takma sayısı × takma süresi; makespan M = en geç biten yazıcı.
Amaç (ağırlıklı süre, saat; öğrenci kararı 2026-12-08): f = M + w_takma · Y + w_plaka · P, varsayılan w_takma 0,5 sa,
w_plaka 0,25 sa (operatör zahmetinin süre karşılığı; duyarlılık analizinde değişir). P plaka, Y filament takma sayısı.
Not: önce onaylanan sözlük sırası (P > Y > M) işi tek yazıcıya yığmayı ödüllendiriyordu (aynı renkler tek yazıcıda
daha iyi toplanır); R4'te çok yazıcılı ve yalnız-U1 çözüm aynı P'yi veriyor, M tohuma göre 2 kat oynuyordu.

Adım 12 (sipariş bekleme, öğrenci kararı 2026-12-08): her siparişin hazır zamanı r_s (saat, şimdiden önce;
``meta.siparis_hazir_saat``, tools/hazir_ata.py). Sipariş bitişi C_s = parçalarının bulunduğu plakaların en geç
bitişi; akış süresi F_s = C_s + r_s; bekleme B = Σ_s (F_s / 24)² (gün²). Amaç f = M + w_takma·Y + w_plaka·P +
w_bekleme·B. Plaka sırası kuralı ``sira``: "takma" (yukarıdaki açgözlü, varsayılan), "yas" (takma maliyeti −
w_yas × plakadaki en eski siparişin yaşı), "perm" (plakalar ilk parçalarının perm konumuna göre; sırayı GA belirler),
"fifo" (en eski sipariş önce; siparişe göre kiple FIFO rakibi). w_bekleme = 0 ve sira = "takma" iken sonuç eski E8
ile birebir aynı; bekleme ölçüleri yine de hesaplanır.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .decoder_poly import PolyDecoder, _bl_ara, _koy, _Plaka, rotated
from .decoder_rect import EPS, RectDecoder, _bl_position
from .instance import PLATES, Instance, Plate, load_instance

KOK = Path(__file__).resolve().parents[1]
YAZICILAR = ("CC2", "KOBRA_X", "U1")
YUVA = {"CC2": 4, "KOBRA_X": 4, "U1": 4}
BASLANGIC_YUVA = ("beyaz", "siyah", "ten", "kırmızı")
KATMAN_MM = {"FIG": 0.16}          # Yula-Figur; diğerleri Yula-Dekor 0,2 mm
KATMAN_VARSAYILAN = 0.2


@dataclass
class E8Veri:
    inst: Instance                     # parça geometrisi (plaka alanı kullanılmaz)
    renk: list[tuple[str, ...]]        # kopya başına renkler
    siparis: list[str]                 # kopya başına sipariş
    kalem: np.ndarray                  # kopya → iş kalemi
    kalemler: list[tuple[str, tuple[str, ...]]]   # (parça kimliği, renkler)
    sure: np.ndarray                   # (n, Y) parça baskı süresi, hazırlık hariç (s)
    hazirlik: np.ndarray               # (Y,)
    degisim: np.ndarray                # (Y,) kule renk değişimi başına (s)
    takma_s: float                     # operatörün makara değiştirmesi (s)
    katman: np.ndarray                 # (n,) kat sayısı
    yazicilar: tuple[str, ...] = YAZICILAR
    yuva: dict = field(default_factory=lambda: dict(YUVA))
    hazir: np.ndarray | None = None    # (n,) kopyanın siparişinin hazır yaşı (saat); yoksa 0

    @property
    def n(self) -> int:
        return self.inst.n


def destek_zarfi(inst: Instance, pay: float) -> Instance:
    """Figür (K-FIG-*) parçalarının ayak izini her yönde ``pay`` mm büyütür (Yula-Figur ağaç desteği parça kutusunun
    dışına taşar; adım 10b ölçümü results/destek_pay). Parça zarfın içinde (pay, pay) ofsetle durur; gerçek alan
    (doluluk için) değişmez."""
    if pay <= 0:
        return inst
    fig = np.array([pid.startswith("K-FIG-") for pid in inst.part_ids])
    w = inst.w + 2 * pay * fig
    d = inst.d + 2 * pay * fig
    polys = None
    if inst.polys is not None:
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        polys = []
        for f, rings in zip(fig, inst.polys):
            if not f:
                polys.append(rings); continue
            g = unary_union([Polygon(r) for r in rings]).buffer(pay, join_style=2)
            parca = getattr(g, "geoms", [g])
            polys.append([[(float(x) + pay, float(y) + pay) for x, y in q.exterior.coords] for q in parca])
    return Instance(inst.name, inst.plate, inst.gap, inst.margin, w, d, inst.h, inst.area, inst.part_ids,
                    inst.description, dict(inst.meta), polys)


def load_e8(path: str | Path, sureler: str | Path | None = None, yuva: dict | None = None,
            takma_s: float | None = None, destek_pay: float = 0.0, hazir_carpan: float = 1.0) -> E8Veri:
    """Örnek (renkler + siparis alanlı, tools/renk_ata.py) + sureler.json → E8 verisi. destek_pay: figür zarfı (mm).
    hazir_carpan: sipariş hazır yaşlarının ölçeği (duyarlılık; 1 = tools/hazir_ata.py, 0–7 gün)."""
    path = Path(path)
    inst = destek_zarfi(load_instance(path), float(destek_pay))
    veri = json.loads(path.read_text(encoding="utf-8"))
    renk, sip = [], []
    for p in veri["parts"]:
        if "renkler" not in p:
            raise ValueError(f"{inst.name}: 'renkler' yok; önce python -m tools.renk_ata")
        renk += [tuple(r) for r in p["renkler"]]
        sip += list(p["siparis"])
    hz = veri.get("meta", {}).get("siparis_hazir_saat")
    hazir = None if hz is None else np.array([float(hz[k]) * float(hazir_carpan) for k in sip])
    s = json.loads(Path(sureler or KOK / "instances/real/sureler.json").read_text(encoding="utf-8"))
    anahtar = list(dict.fromkeys(zip(inst.part_ids, renk)))
    idx = {k: j for j, k in enumerate(anahtar)}
    kalem = np.array([idx[k] for k in zip(inst.part_ids, renk)], np.int32)
    sure = np.array([[s["parcalar"][pid][y] for y in YAZICILAR] for pid in inst.part_ids], float)
    kat = np.array([int(np.ceil(h / KATMAN_MM.get(pid.split("-")[1], KATMAN_VARSAYILAN) - 1e-9))
                    for pid, h in zip(inst.part_ids, inst.h)])
    return E8Veri(inst, renk, sip, kalem, anahtar, sure, np.array([s["hazirlik_s"][y] for y in YAZICILAR], float),
                  np.array([s["renk_degisim_s"][y] for y in YAZICILAR], float),
                  float(s["filament_takma_s"] if takma_s is None else takma_s), kat,
                  yuva={**YUVA, **(yuva or {})}, hazir=hazir)


# --- plaka türü başına yerleştirici (mevcut decoder'ların durum nesneleriyle) -------------------------------------

class _RectPaket:
    def __init__(self, inst: Instance):
        self.d = RectDecoder(inst, strict=False)
        self.inst = inst
        self.uygun = self.d.fits_empty.any(1) & (inst.h <= inst.plate.height + EPS)
        self.cap = self.d.cap
        self.pack_area = self.d.pack_area

    def yon(self, i: int, r: int) -> int:
        r &= 1
        return r if self.d.fits_empty[i, r] else 1 - r

    def yeni(self):
        return self.d._new_plate(self.inst.n)

    def dene(self, st, i: int, r: int, yeni: bool = False):
        d = self.d
        w, dd = d.dims[r][0][i], d.dims[r][1][i]
        if not yeni and (w * dd > st.free + EPS or st.known_to_fail(w, dd)):
            return None
        pos = _bl_position(st, w, dd, d.Wc, d.Dc)
        if pos is None:
            st.add_failed(w, dd)
            return None
        x, y = pos
        st.push(x, y, x + w, y + dd)
        st.free -= w * dd
        st.packed += self.pack_area[i]
        m = self.inst.margin
        return x + m, y + m

    def olcu(self, i: int, r: int) -> tuple[float, float]:
        return (self.inst.d[i], self.inst.w[i]) if r == 1 else (self.inst.w[i], self.inst.d[i])


class _PolyPaket:
    def __init__(self, inst: Instance):
        self.d = PolyDecoder(inst, strict=False)
        self.inst = inst
        self.uygun = self.d.fits_empty.any(1) & (inst.h <= inst.plate.height + EPS)
        self.cap = self.d.cap
        self.pack_area = self.d.pack_area

    def yon(self, i: int, r: int) -> int:
        k = r & 3
        if self.d.fits_empty[i, k]:
            return k
        return next((k + j) & 3 for j in range(1, 4) if self.d.fits_empty[i, (k + j) & 3])

    def yeni(self):
        return _Plaka(self.d.G0, self.d.serbest0)

    def dene(self, pl, i: int, k: int, yeni: bool = False):
        d = self.d
        t = int(d.types[i])
        dy, dx, h, w, nc = d.mask[(t, k)]
        if not yeni and (nc > pl.serbest or (t, k) in pl.basarisiz):
            return None
        y, x = _bl_ara(pl.G, dy, dx, h, w, pl.y_bas)
        if y < 0:
            pl.basarisiz.add((t, k))
            return None
        _koy(pl.G, dy, dx, y, x)
        pl.serbest -= nc
        pl.packed += self.pack_area[i]
        while pl.y_bas < pl.G.shape[0] and pl.G[pl.y_bas].all():
            pl.y_bas += 1
        return x * d.res + d.ofset[i, k, 0], y * d.res + d.ofset[i, k, 1]

    def olcu(self, i: int, k: int) -> tuple[float, float]:
        return tuple(self.d.boyut[i, k])


PAKET = {"rect": _RectPaket, "poly": _PolyPaket}


@dataclass
class _Plaka8:
    yazici: int
    kule: bool
    renk: set
    st: object
    parca: list = field(default_factory=list)
    sure: float = 0.0
    takilan: list = field(default_factory=list)     # [(yuva no 1.., renk), ...]
    degisim: int = 0                                # kule renk değişimi sayısı (kat dilimi modeli)
    siparis: str | None = None                      # mod="siparis"te plakanın siparişi
    profil: bool | None = None                      # tek_profil'de plakanın işlem profili (True = figür)
    yuvalar: tuple = ()                             # baskı anındaki yuva dizilimi
    bitis: float = 0.0                              # yazıcıda plakanın bitiş anı (s, şimdi = 0)


@dataclass
class E8Layout:
    plate: np.ndarray            # (n,) global plaka no (yazıcı sırası CC2, KOBRA_X, U1; yazıcı içinde baskı sırası)
    yazici: np.ndarray           # (n,) yazıcı indeksi
    x: np.ndarray
    y: np.ndarray
    w: np.ndarray
    d: np.ndarray
    rot: np.ndarray
    n_plates: int
    fill: np.ndarray             # (P,) paketlenen alan / o plaka türünün kapasitesi
    objective: float
    plakalar: list               # plaka başına özet sözlük (yazıcı, kule, renkler, süre, takılan)
    takma: int                   # Y
    makespan: float              # M (s)
    yazici_bitis: np.ndarray     # (Y,) s
    asg: np.ndarray              # onarılmış yazıcı genleri
    bekleme: float = 0.0         # B = Σ_s (F_s / 24)², gün²
    akis_gun: np.ndarray | None = None   # (S,) sipariş akış süresi F_s (gün), sipariş sırası ``E8Decoder.siparisler``


class E8Decoder:
    def __init__(self, veri: E8Veri, level: str = "rect", mod: str = "renk", sabit_yazici: str | None = None,
                 w_takma: float = 0.5, w_plaka: float = 0.25, tek_profil: bool = False,
                 kule_yasak: dict | None = None, w_bekleme: float = 0.0, sira: str = "takma",
                 w_yas: float = 1.0):
        """mod="renk": renge göre gruplama (öğrencinin yöntemi). mod="siparis": bugünkü atölye yöntemi, plaka yalnız
        kendi siparişinin parçalarını alır (sipariş içinde aynı renk kuralları). sabit_yazici: tek yazıcı kıyası;
        yazıcı geni yok sayılır, her kalem o yazıcıya (uygun değilse onarımla sıradakine)."""
        # tek_profil (adım 10b): figür (Yula-Figur) ve diğer parçalar (Yula-Dekor) aynı plakaya girmez; slicer bir
        # plakayı tek işlem profiliyle dilimler. kule_yasak: {"KOBRA_X": [x0, y0, x1, y1], ...} kuleli plakanın kule
        # yasak bölgesini ölçülen ayak izi birleşimiyle değiştirir (results/kule/renk_*.json).
        if mod not in ("renk", "siparis"):
            raise ValueError(f"bilinmeyen mod: {mod}")
        if sira not in ("takma", "yas", "perm", "fifo"):
            raise ValueError(f"bilinmeyen sira: {sira}")
        if sira != "takma" and veri.hazir is None and sira != "perm":
            raise ValueError(f"sira={sira} için siparis_hazir_saat gerekli (python -m tools.hazir_ata)")
        self.veri, self.level, self.mod = veri, level, mod
        self.w_bekleme, self.sira, self.w_yas = float(w_bekleme), sira, float(w_yas)
        self.siparisler = list(dict.fromkeys(veri.siparis))
        sno = {s: k for k, s in enumerate(self.siparisler)}
        self.sip_no = np.array([sno[s] for s in veri.siparis], np.int64)
        self.hazir = np.zeros(veri.n) if veri.hazir is None else np.asarray(veri.hazir, float)
        self.sip_hazir = np.zeros(len(self.siparisler))
        self.sip_hazir[self.sip_no] = self.hazir
        self.w_takma, self.w_plaka = float(w_takma), float(w_plaka)
        self.sabit = None if sabit_yazici is None else veri.yazicilar.index(sabit_yazici)
        inst = veri.inst
        Y = len(veri.yazicilar)
        self.paket = {}
        for p, ad in enumerate(veri.yazicilar):
            for kule in (False, True):
                pl = PLATES[ad + ("_KULE" if kule else "")]
                if kule and kule_yasak and ad in kule_yasak:
                    sabit = tuple(f for f in PLATES[ad].forbidden)
                    pl = Plate(pl.name, pl.width, pl.depth, pl.height, sabit + (tuple(map(float, kule_yasak[ad])),))
                self.paket[(p, kule)] = PAKET[level](inst.with_plate(pl))
        self.rotations = self.paket[(0, False)].d.rotations
        self.renkset = [frozenset(r) for r in veri.renk]
        self.cok = np.array([len(r) > 1 for r in veri.renk])
        self.tek_profil = bool(tek_profil)
        self.figur = np.array([pid.startswith("K-FIG-") for pid in inst.part_ids])
        # kopya × yazıcı uygunluğu: çok renk → kuleli plakaya sığar ve renk ≤ yuva; tek renk → kulesiz plakaya sığar
        U = np.zeros((inst.n, Y), bool)
        for p, ad in enumerate(veri.yazicilar):
            kule = self.paket[(p, True)].uygun & np.array([len(r) <= veri.yuva[ad] for r in veri.renk])
            U[:, p] = np.where(self.cok, kule, self.paket[(p, False)].uygun)
        m = len(veri.kalemler)
        self.uygun_kalem = np.ones((m, Y), bool)
        for i in range(inst.n):
            self.uygun_kalem[veri.kalem[i]] &= U[i]
        yok = [veri.kalemler[j][0] for j in range(m) if not self.uygun_kalem[j].any()]
        if yok:
            raise ValueError(f"{inst.name}: hiçbir yazıcıya uymayan kalemler: {sorted(set(yok))}")

    @property
    def lower_bound(self) -> int:
        """Alan alt sınırı: en büyük kulesiz plakanın (U1) çözümleyicisine göre ceil(Σ büyütülmüş alan / serbest)."""
        p = max(range(len(self.veri.yazicilar)), key=lambda q: self.paket[(q, False)].cap)
        return int(self.paket[(p, False)].d.lower_bound)

    def onar(self, asg: np.ndarray) -> np.ndarray:
        a = np.asarray(asg, np.int64).copy()
        Y = self.uygun_kalem.shape[1]
        for j in np.flatnonzero(~self.uygun_kalem[np.arange(len(a)), a]):
            a[j] = next((a[j] + k) % Y for k in range(1, Y) if self.uygun_kalem[j, (a[j] + k) % Y])
        return a

    def decode(self, perm: np.ndarray, rot: np.ndarray, asg: np.ndarray) -> E8Layout:
        v = self.veri
        n = v.n
        asg = self.onar(asg if self.sabit is None else np.full(len(v.kalemler), self.sabit))
        yaz = asg[v.kalem]
        sip = v.siparis if self.mod == "siparis" else [None] * n
        prof = list(self.figur) if self.tek_profil else [None] * n
        px = np.empty(n); py = np.empty(n); rot_eff = np.asarray(rot, np.int8).copy()
        plaka_of: list = [None] * n
        plakalar: list[list[_Plaka8]] = [[] for _ in v.yazicilar]

        def koy(i: int, adaylar, kule: bool, renk: set) -> None:
            p = int(yaz[i])
            pk = self.paket[(p, kule)]
            r = pk.yon(i, int(rot_eff[i]))
            for pl in adaylar:
                pos = self.paket[(p, pl.kule)].dene(pl.st, i, r)
                if pos is not None:
                    break
            else:
                pl = _Plaka8(p, kule, set(renk), pk.yeni(), siparis=sip[i], profil=prof[i])
                plakalar[p].append(pl)
                pos = pk.dene(pl.st, i, r, yeni=True)
            pl.renk |= renk
            pl.parca.append(i)
            px[i], py[i] = pos
            rot_eff[i] = r
            plaka_of[i] = pl

        for i in perm:
            if self.cok[i]:
                p, C = int(yaz[i]), self.renkset[i]
                lim = v.yuva[v.yazicilar[p]]
                koy(i, (pl for pl in plakalar[p] if pl.kule and pl.siparis == sip[i] and pl.profil == prof[i]
                            and len(pl.renk | C) <= lim),
                    True, C)
        for i in perm:
            if not self.cok[i]:
                p, C = int(yaz[i]), self.renkset[i]
                c = next(iter(C))
                ayni = [pl for pl in plakalar[p] if pl.siparis == sip[i] and pl.profil == prof[i] and c in pl.renk]
                koy(i, [pl for pl in ayni if pl.kule] + [pl for pl in ayni if not pl.kule], False, C)

        # süreler, plaka sırası, filament takma
        konum = np.empty(n, np.int64)
        konum[np.asarray(perm)] = np.arange(n)
        bitis = np.zeros(len(v.yazicilar))
        takma = 0
        sirali: list[_Plaka8] = []
        for p, ad in enumerate(v.yazicilar):
            for pl in plakalar[p]:
                idx = np.asarray(pl.parca)
                pl.sure = float(v.hazirlik[p] + v.sure[idx, p].sum())
                if pl.kule:
                    pl.degisim = self.degisim_sayisi(idx)
                    pl.sure += float(pl.degisim * v.degisim[p])
            yuva = list(BASLANGIC_YUVA[:v.yuva[ad]]) + [None] * max(0, v.yuva[ad] - len(BASLANGIC_YUVA))
            son = [-1] * len(yuva)
            kalan = list(range(len(plakalar[p])))
            yas = [float(self.hazir[pl.parca].max()) / 24.0 for pl in plakalar[p]]       # en eski sipariş (gün)
            if self.sira == "perm":
                kalan.sort(key=lambda q: konum[plakalar[p][q].parca].min())
            c_takma = self.w_takma + v.takma_s / 3600.0
            t = 0
            while kalan:
                mevcut = set(yuva)
                if self.sira == "takma":
                    j = min(kalan, key=lambda q: (len(plakalar[p][q].renk - mevcut), -plakalar[p][q].sure, q))
                elif self.sira == "yas":
                    j = min(kalan, key=lambda q: (len(plakalar[p][q].renk - mevcut) * c_takma - self.w_yas * yas[q],
                                                  -plakalar[p][q].sure, q))
                elif self.sira == "fifo":
                    j = min(kalan, key=lambda q: (-yas[q], len(plakalar[p][q].renk - mevcut), -plakalar[p][q].sure, q))
                else:
                    j = kalan[0]
                kalan.remove(j)
                pl = plakalar[p][j]
                for c in sorted(pl.renk - mevcut):
                    s = min((k for k in range(len(yuva)) if yuva[k] not in pl.renk), key=lambda k: (son[k], k))
                    yuva[s] = c
                    pl.takilan.append((s + 1, c))
                for k in range(len(yuva)):
                    if yuva[k] in pl.renk:
                        son[k] = t
                pl.yuvalar = tuple(yuva)
                takma += len(pl.takilan)
                bitis[p] += pl.sure + len(pl.takilan) * v.takma_s
                pl.bitis = float(bitis[p])
                sirali.append(pl)
                t += 1

        no = {id(pl): k for k, pl in enumerate(sirali)}
        plate = np.array([no[id(plaka_of[i])] for i in range(n)], np.int32)
        wr = np.empty(n); dr = np.empty(n)
        for i in range(n):
            pl = plaka_of[i]
            wr[i], dr[i] = self.paket[(pl.yazici, pl.kule)].olcu(i, int(rot_eff[i]))
        fill = np.array([sum(self.paket[(pl.yazici, pl.kule)].pack_area[i] for i in pl.parca) /
                         self.paket[(pl.yazici, pl.kule)].cap for pl in sirali])
        P = len(sirali)
        M = float(bitis.max())
        C = np.zeros(len(self.siparisler))
        np.maximum.at(C, self.sip_no, np.array([plaka_of[i].bitis for i in range(n)]) / 3600.0)
        akis = (C + self.sip_hazir) / 24.0
        B = float((akis ** 2).sum())
        f = M / 3600.0 + self.w_takma * takma + self.w_plaka * P + self.w_bekleme * B
        ozet = [{"yazici": v.yazicilar[pl.yazici], "kule": pl.kule, "renkler": sorted(pl.renk),
                 "sure_s": round(pl.sure, 1), "degisim": pl.degisim, "takilan": pl.takilan, "yuvalar": list(pl.yuvalar),
                 "parca": len(pl.parca), "bitis_s": round(pl.bitis, 1)} for pl in sirali]
        return E8Layout(plate, yaz.astype(np.int8), px, py, wr, dr, rot_eff, P, fill, float(f), ozet, takma, M,
                        bitis, asg, B, akis)

    def degisim_sayisi(self, idx) -> int:
        """Kuleli plakada renk değişimi sayısı, kat dilimi modeli: her katta o kata ulaşan parçaların renk
        birleşimi kadar renk basılır, kat başına (renk − 1) değişim. Çok renkli parçanın tüm renkleri tüm
        katlarında var sayılır (parça düzeyinde en kötü durum; üst sınır)."""
        kat = self.veri.katman[idx]
        sira = np.argsort(-kat, kind="stable")
        U: set = set()
        top = 0
        for a, j in enumerate(sira):
            U |= self.renkset[idx[j]]
            alt = kat[sira[a + 1]] if a + 1 < len(sira) else 0
            top += int(kat[j] - alt) * max(len(U) - 1, 0)
        return top

    def sezgisel(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Açgözlü referans (LPT + renk): renk grupları (aynı renk kümesi) toplam süreye göre büyükten küçüğe, grubun
        tümüne uygun yazıcılardan grup bitince en erken biten yazıcıya (yük = Σ parça süresi + kulede kat × (renk −
        1) × değişim). Sıra alan azalan, uzun kenar x yönünde (E1–E9'daki sezgiselle aynı). Optimizasyon değil."""
        v = self.veri
        inst = v.inst
        gruplar: dict = {}
        for j, (_, r) in enumerate(v.kalemler):
            gruplar.setdefault(frozenset(r), []).append(j)
        kopya = [np.flatnonzero(np.isin(v.kalem, g)) for g in gruplar.values()]
        ek = np.array([[v.katman[i] * (len(v.renk[i]) - 1) * v.degisim[p] for p in range(len(v.yazicilar))]
                       for i in range(inst.n)])
        yuk = np.zeros(len(v.yazicilar))
        asg = np.zeros(len(v.kalemler), np.int64)
        for gi in np.argsort([-v.sure[k].min(1).sum() for k in kopya], kind="stable"):
            g, k = list(gruplar.values())[gi], kopya[gi]
            uygun = self.uygun_kalem[g].all(0)
            t = v.sure[k].sum(0) + ek[k].sum(0)
            aday = np.where(uygun, yuk + t, np.inf) if uygun.any() else yuk + t
            p = int(np.argmin(aday))
            asg[g] = p
            yuk[p] += t[p]
        perm = np.argsort(-(inst.w * inst.d), kind="stable").astype(np.int32)
        rot = (inst.d > inst.w).astype(np.int8)
        return perm, rot, self.onar(asg)

    def plaka_ornegi(self, lay: E8Layout, k: int) -> tuple[Instance, np.ndarray]:
        """k. plakanın parçaları için alt örnek (doğru plaka türüyle) ve kopya indeksleri; doğrulama için."""
        o = lay.plakalar[k]
        idx = np.flatnonzero(lay.plate == k)
        inst = self.veri.inst
        plaka = self.paket[(self.veri.yazicilar.index(o["yazici"]), bool(o["kule"]))].inst.plate  # kule_yasak dahil
        alt = Instance(f"{inst.name}#{k}", plaka, inst.gap, inst.margin, inst.w[idx], inst.d[idx],
                       inst.h[idx], inst.area[idx], [inst.part_ids[i] for i in idx], "", {},
                       None if inst.polys is None else [inst.polys[i] for i in idx])
        return alt, idx

    def geometries(self, lay: E8Layout, idx: np.ndarray) -> list:
        from shapely.affinity import translate
        d = self.paket[(0, False)].d
        return [translate(rotated(d.geo[i], int(lay.rot[i])), lay.x[i], lay.y[i]) for i in idx]
