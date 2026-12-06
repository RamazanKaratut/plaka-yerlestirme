"""Plaka ve problem örneği (instance) tanımı, JSON okuma/yazma.

Koordinatlar mm. Orca tabanlı slicer'lardaki gibi orijin plakanın sol ön köşesi, x sağa, y arkaya doğru.

Boşluk kuralları (raporda "sınır/yerleşim işleme" bölümü):
  * parçalar arası en az ``gap`` mm,
  * plaka kenarına ve yasak bölgelere en az ``margin`` mm.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from shapely.geometry import box
from shapely.ops import unary_union


@dataclass(frozen=True)
class Plate:
    name: str
    width: float          # x (mm)
    depth: float          # y (mm)
    height: float         # z sınırı (mm)
    forbidden: tuple[tuple[float, float, float, float], ...] = ()   # (x0, y0, x1, y1) yasak dikdörtgenler


# Ölçüler üreticilerin slicer sistem profillerinden (printable_area, printable_height, bed_exclude_area).
PLATES: dict[str, Plate] = {
    "CC2": Plate("Elegoo Centauri Carbon 2", 256.0, 256.0, 256.0, ((246.0, 0.0, 256.0, 20.0),)),
    "KOBRA_X": Plate("Anycubic Kobra X", 260.0, 260.0, 260.0, ()),
    # Snapmaker U1: 270 x 270 x 270 (slicer printable_area 0.5..270.5 x 1..271, printable_height 270).
    "U1": Plate("Snapmaker U1", 270.0, 270.0, 270.0, ()),
    # Çok renkli baskı: prime (wipe) tower yasak bölgesi. Snapmaker Orca 2.4.2 komut satırıyla ölçüldü (2026-12-04):
    # Yula-Dekor profili (0.20 mm, prime_volume 25, kule genişliği 30, brim 5, rib duvar), 4 renk, 40 ve 120 mm
    # yükseklikte aynı ayak izi: G-code x 26.1-71.6, y 130.1-175.2 -> plaka koordinatı (dışa yuvarlanmış)
    # x 25.5-71.5, y 129-174.5. Konum slicer varsayılanı (wipe_tower_x = 31, y = 135; sol kenar ortası).
    "U1_KULE": Plate("Snapmaker U1 (çok renk, kule)", 270.0, 270.0, 270.0, ((25.5, 129.0, 71.5, 174.5),)),
    # CC2 ve Kobra X kuleleri aynı yöntemle ölçüldü (tools/kule_olc.py, 2026-12-05; sonuçlar results/kule/*.json):
    # Yula-Dekor işlem profili, 4 renk, katman başına 3 renk değişimi (en kötü durum), 280 mm³ temizleme matrisi ×
    # makinenin çarpanı; 40 ve 120 mm'de aynı ayak izi. İki yazıcıda printable_area 0'dan başlar (G-code = plaka).
    # CC2 (ElegooSlicer, prime_volume 45, kule genişliği 35, varsayılan konum x 15, y 220 = sol arka):
    # G-code x 9.84-55.16, y 213.14-255.16. bed_exclude_area (sağ ön) her zaman yasak.
    "CC2_KULE": Plate("Elegoo Centauri Carbon 2 (çok renk, kule)", 256.0, 256.0, 256.0,
                      ((246.0, 0.0, 256.0, 20.0), (9.5, 213.0, 55.5, 255.5))),
    # Kobra X (Anycubic Slicer Next, prime_volume 90, kule genişliği 30): varsayılan konum (x 15, y 220) bu hacimde
    # plakadan taşıyor (y 215-284; 120 mm'de slicer kuleyi kendiliğinden kapattı). Kule plakaya sığan en yakın
    # konuma (y 185, yine sol arka) alınarak ölçüldü: G-code x 15.25-44.75, y 179.97-249.33.
    "KOBRA_X_KULE": Plate("Anycubic Kobra X (çok renk, kule)", 260.0, 260.0, 260.0, ((15.0, 179.5, 45.0, 249.5),)),
}


@dataclass
class Instance:
    """Genişletilmiş (adet açılmış) parça listesi. i. öğe = tek bir fiziksel parça kopyası."""
    name: str
    plate: Plate
    gap: float
    margin: float
    w: np.ndarray          # x ölçüsü (0° dönmede)
    d: np.ndarray          # y ölçüsü
    h: np.ndarray          # yükseklik
    area: np.ndarray       # gerçek ayak izi alanı (dikdörtgen örnekte w*d)
    part_ids: list[str]
    description: str = ""
    meta: dict = field(default_factory=dict)
    polys: list | None = None   # parça başına ayak izi halkaları [[(x, y), ...], ...] (seviye 2); yoksa None

    @property
    def n(self) -> int:
        return len(self.w)

    @property
    def type_ids(self) -> np.ndarray:
        """Özdeş parçaların (aynı w, d, h, alan) ortak tip numarası. Aynı modelin kopyaları birbirinin yerine
        geçebildiğinden permütasyonda simetri doğurur: tipleri aynı, sırası farklı iki genotip aynı yerleşimi verir."""
        _, inv = np.unique(np.c_[self.w, self.d, self.h, self.area], axis=0, return_inverse=True)
        return inv.reshape(-1).astype(np.int32)

    # --- kullanılabilir alan -------------------------------------------------
    def usable_region(self, oklid: bool = False):
        """Parça malzemesinin bulunabileceği bölge: kenardan margin içeride, yasak bölgelerden margin uzakta.
        Seviye 1 (eksen hizalı) yasak bölgeyi kare köşeli büyütür; ``oklid=True`` (seviye 2, çokgen) gerçek
        Öklid uzaklığını kullanır (köşeler yuvarlak)."""
        W, D, m = self.plate.width, self.plate.depth, self.margin
        reg = box(m, m, W - m, D - m)
        if self.plate.forbidden:
            if oklid:
                yasak = unary_union([box(*f).buffer(m, quad_segs=32) for f in self.plate.forbidden])
            else:
                yasak = unary_union([box(x0 - m, y0 - m, x1 + m, y1 + m) for x0, y0, x1, y1 in self.plate.forbidden])
            reg = reg.difference(yasak)
        return reg

    @property
    def capacity(self) -> float:
        """Bir plakanın kullanılabilir alanı (mm²); doluluk oranının paydası."""
        return float(self.usable_region().area)

    def lower_bound(self, areas: np.ndarray | None = None) -> int:
        """Sürekli alt sınır: ceil(toplam alan / plaka kapasitesi)."""
        a = self.area if areas is None else areas
        return int(np.ceil(a.sum() / self.capacity - 1e-9))

    def with_plate(self, plate: Plate) -> "Instance":
        return Instance(self.name, plate, self.gap, self.margin, self.w, self.d, self.h, self.area,
                        self.part_ids, self.description, dict(self.meta), self.polys)


def load_instance(path: str | Path, plate: str | None = None, gap: float | None = None,
                  margin: float | None = None) -> Instance:
    """JSON örneğini okur; plate/gap/margin verilirse dosyadakini ezer (parametre deneyi için)."""
    path = Path(path)
    veri = json.loads(path.read_text(encoding="utf-8"))
    pl = PLATES[plate or veri["plate"]]
    w, d, h, a, ids, polys = [], [], [], [], [], []
    for p in veri["parts"]:
        for _ in range(int(p.get("qty", 1))):
            w.append(p["w"]); d.append(p["d"]); h.append(p["h"])
            a.append(p.get("area", p["w"] * p["d"]))
            ids.append(p["id"])
            polys.append(p.get("poly"))
    if any(q is None for q in polys):
        polys = None
    return Instance(
        name=veri["name"], plate=pl,
        gap=float(veri.get("gap", 3.0) if gap is None else gap),
        margin=float(veri.get("margin", 3.0) if margin is None else margin),
        w=np.asarray(w, float), d=np.asarray(d, float), h=np.asarray(h, float), area=np.asarray(a, float),
        part_ids=ids, description=veri.get("description", ""), meta=veri.get("meta", {}), polys=polys,
    )


def save_instance(path: str | Path, name: str, plate: str, parts: list[dict], gap: float = 3.0,
                  margin: float = 3.0, description: str = "", meta: dict | None = None) -> None:
    veri = {"name": name, "description": description, "plate": plate, "gap": gap, "margin": margin,
            "meta": meta or {}, "parts": parts}
    Path(path).write_text(json.dumps(veri, indent=1, ensure_ascii=False), encoding="utf-8")
