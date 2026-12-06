"""Gerçek örnek setleri (R1–R5) katalogdan üretir: instances/real/R*.json + önizleme görselleri.

Kaynak yalnız indirilmiş hazır modellerdir (müşteri/kişi verisi yok); katalogda modeller anonim kimliklerle durur.
Seçim kimliklerle bu dosyada sabittir; R4 sabit tohumlu rastgele sipariş üreticisidir.
Adetler, her set CC2'de birkaç plaka tutacak şekilde seçildi (2026-12-06): ilk onaylı adetlerle (40/60/24/16)
R5 tek plakaya sığıyor, R2/R3'te her yöntem alt sınırı buluyordu -> karşılaştırma ayırt edici değildi.

Kullanım: python -m tools.gercek_setler
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon as MPoly  # noqa: E402

from problem.instance import save_instance  # noqa: E402

KOK = Path(__file__).resolve().parents[1]
REAL = KOK / "instances" / "real"
R4_TOHUM = 20261206
R4_SIPARIS = 60

SETLER = {
    "R1-cakmaklik": ("Gerçek: çakmaklık kılıfı, 8 model × 15 adet",
                     {f"K-CAK-{i:03d}": 15 for i in (1, 2, 3, 6, 10, 15, 23, 28)}),
    "R2-anahtarlik": ("Gerçek: anahtarlık, 12 model × 10 adet",
                      {f"K-ANH-{i:03d}": 10 for i in (1, 2, 3, 4, 9, 24, 30, 31, 32, 33, 34, 36)}),
    "R3-acacak": ("Gerçek: gazoz açacağı, 6 model × 12 adet",
                  {f"K-GAZ-{i:03d}": 12 for i in (1, 3, 5, 6, 8, 10)}),
    "R5-buyuk-kafa": ("Gerçek: çok parçalı büyük kafa figür; 8 sipariş × (4 + 2 + 2 parçalı üç figür) = 64 parça",
                      {**{f"K-FIG-{i:03d}": 8 for i in (14, 15, 16, 17, 18, 19, 35, 36)}}),
}


def katalog() -> list[dict]:
    return json.loads((REAL / "katalog.json").read_text(encoding="utf-8"))["parcalar"]


def r4_siparisler(kat: list[dict]) -> tuple[dict, list]:
    """Sabit tohumla rastgele sipariş listesi. Sipariş = bir model (katalog grubu). Çok parçalı model bütün
    parçalarıyla 1 takım; tek parçalı modelde adet {1,1,1,2,2,3,4,5} içinden (100×100 mm'den büyük parça tek adet). Kategoriler eşit olasılıklı
    (küçük kategoriler ezilmesin), kategori içinde model eşit olasılıklı."""
    rng = np.random.default_rng(R4_TOHUM)
    gruplar: dict[str, list] = {}
    for p in kat:
        gruplar.setdefault(p["grup"], []).append(p)
    kategoriler = sorted({p["kategori"] for p in kat})
    adet, siparisler = {}, []
    for s in range(R4_SIPARIS):
        k = kategoriler[rng.integers(len(kategoriler))]
        adaylar = sorted(g for g, ps in gruplar.items() if ps[0]["kategori"] == k)
        g = adaylar[rng.integers(len(adaylar))]
        ps = gruplar[g]
        q = int(rng.choice([1, 1, 1, 2, 2, 3, 4, 5]))       # her siparişte aynı sayıda çekiliş (tohum dizisi sabit)
        if len(ps) > 1 or ps[0]["w"] * ps[0]["d"] > 100 * 100:
            q = 1                                          # çok parçalı takım ya da büyük parça: tek adet
        for p in ps:
            adet[p["id"]] = adet.get(p["id"], 0) + q
        siparisler.append({"siparis": f"S{s + 1:02d}", "kategori": k, "grup": g, "parca": len(ps), "adet": q})
    return adet, siparisler


def yaz(ad: str, aciklama: str, secim: dict, kat_idx: dict, meta: dict) -> list[dict]:
    parts = []
    for kid, q in secim.items():
        p = kat_idx[kid]
        parts.append({"id": kid, "w": p["w"], "d": p["d"], "h": p["h"], "area": p["area"], "qty": int(q),
                      "poly": p["poly"]})
    save_instance(REAL / f"{ad}.json", ad, "CC2", parts, description=aciklama,
                  meta={"generator": "tools.gercek_setler", "kaynak": "instances/real/katalog.json", **meta})
    return parts


def onizle(ad: str, parts: list[dict], yol: Path) -> None:
    n = len(parts)
    sut = min(8, n)
    sat = int(np.ceil(n / sut))
    fig, axs = plt.subplots(sat, sut, figsize=(1.8 * sut, 1.9 * sat), squeeze=False)
    for ax in axs.ravel():
        ax.axis("off")
    for ax, p in zip(axs.ravel(), parts):
        for r in p["poly"]:
            ax.add_patch(MPoly(np.asarray(r), closed=True, fc="#9ec5e8", ec="#1f4e79", lw=0.6))
        ax.add_patch(plt.Rectangle((0, 0), p["w"], p["d"], fill=False, ec="#c00000", lw=0.5, ls="--"))
        ax.set_xlim(-2, max(p["w"], p["d"]) + 2); ax.set_ylim(-2, max(p["w"], p["d"]) + 2)
        ax.set_aspect("equal")
        ax.set_title(f"{p['id'][2:]} ×{p['qty']}\n{p['w']:.0f}×{p['d']:.0f}×{p['h']:.0f}", fontsize=7)
    fig.suptitle(f"{ad}: ayak izi (mavi) ve sınırlayıcı kutu (kırmızı)", fontsize=9)
    fig.tight_layout()
    fig.savefig(yol, dpi=110)
    plt.close(fig)


def main() -> None:
    kat = katalog()
    idx = {p["id"]: p for p in kat}
    (REAL / "onizleme").mkdir(exist_ok=True)
    ozet = []
    for ad, (aciklama, secim) in SETLER.items():
        parts = yaz(ad, aciklama, secim, idx, {})
        onizle(ad, parts, REAL / "onizleme" / f"{ad}.png")
        ozet.append((ad, len(parts), sum(p["qty"] for p in parts)))
    adet, siparisler = r4_siparisler(kat)
    ad = "R4-karisik-siparis"
    parts = yaz(ad, f"Gerçek modellerden rastgele {R4_SIPARIS} sipariş (tohum {R4_TOHUM}, tools/gercek_setler.py)",
                adet, idx, {"tohum": R4_TOHUM, "siparisler": siparisler})
    onizle(ad, parts, REAL / "onizleme" / f"{ad}.png")
    ozet.append((ad, len(parts), sum(p["qty"] for p in parts)))
    for ad, m, n in sorted(ozet):
        print(f"{ad:22s} {m:3d} model, {n:4d} parça")


if __name__ == "__main__":
    main()
