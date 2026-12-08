"""E8 için gerçek örneklerdeki her fiziksel parça kopyasına filament rengi ve sipariş atar (tohumlu, tekrarlanabilir).

Katalogda yalnız renk SAYISI var (`instances/real/sureler.json`, 3MF boya kodundan; en çok 4). Gerçek renk müşterinin
seçimidir ve kaynak dosyada yoktur; bu yüzden atölye stoğundan rastgele atanır (raporda sınırlılık):

  * Palet = atölye stoğu, 13 renk (öğrenci, 2026-12-07). Sık kullanılan dört renk (beyaz, siyah, ten, kırmızı)
    3 kat ağırlıklı, gerisi eşit (varsayım). Duyarlılık için palet ilk 5 / 8 renge daraltılabilir (``palet_n``).
  * k renkli parça → k farklı renk (ağırlıklı, yerine koymadan). Çok renkli figürde ten ve siyah zorunlu.
  * Aynı siparişteki aynı parça türünün kopyaları aynı rengi alır.

Sipariş: R4'te `meta.siparisler` (gercek_setler.py). R5'te 8 sipariş × her türden 1 kopya. R1–R3'te sipariş yok;
her tür, R4'teki adet dağılımından ({1,1,1,2,2,3,4,5}) çekilen büyüklüklerde sahte siparişlere bölünür.

Örnek dosyasındaki her parça kaydına iki liste eklenir (uzunluk = qty, `load_instance`'ın kopya sırasıyla aynı):
``renkler`` (kopya başına renk adları) ve ``siparis`` (kopya başına sipariş kimliği). Eski alanlar değişmez.

Kullanım: python -m tools.renk_ata
"""
from __future__ import annotations

import json
import zlib
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[1]
REAL = KOK / "instances" / "real"
SETLER = ("R1-cakmaklik", "R2-anahtarlik", "R3-acacak", "R4-karisik-siparis", "R5-buyuk-kafa")
# Sıra önemli: duyarlılıkta palet ilk palet_n renge daraltılır (sık dört renk başta).
PALET = ("beyaz", "siyah", "ten", "kırmızı", "gri", "sarı", "turuncu", "pembe", "açık mavi", "mavi", "lacivert",
         "yeşil", "kahverengi")
SIK = {"beyaz", "siyah", "ten", "kırmızı"}
SIK_AGIRLIK = 3.0
ADET_DAGILIMI = (1, 1, 1, 2, 2, 3, 4, 5)
TOHUM = 20261208
KOPYA_SIPARIS = {"R5-buyuk-kafa": 8}   # n sipariş, her sipariş her türden 1 kopya


def renk_sec(rng: np.random.Generator, k: int, figur: bool, palet: tuple[str, ...]) -> list[str]:
    k = min(k, len(palet))
    zorunlu = [r for r in ("ten", "siyah") if r in palet] if figur and k >= 2 else []
    aday = [r for r in palet if r not in zorunlu]
    w = np.array([SIK_AGIRLIK if r in SIK else 1.0 for r in aday])
    ek = list(rng.choice(aday, size=k - len(zorunlu), replace=False, p=w / w.sum())) if k > len(zorunlu) else []
    return sorted(zorunlu + [str(r) for r in ek], key=palet.index)


def siparis_listesi(veri: dict, rng: np.random.Generator) -> dict[str, list[str]]:
    """Parça kimliği → kopya başına sipariş kimliği (load_instance kopya sırasıyla)."""
    parts = veri["parts"]
    out: dict[str, list[str]] = {p["id"]: [] for p in parts}
    if "siparisler" in veri.get("meta", {}):
        grup = {}
        kat = json.loads((REAL / "katalog.json").read_text(encoding="utf-8"))["parcalar"]
        for p in kat:
            grup.setdefault(p["grup"], []).append(p["id"])
        for s in veri["meta"]["siparisler"]:
            for pid in grup[s["grup"]]:
                out[pid] += [s["siparis"]] * s["adet"]
    elif veri["name"] in KOPYA_SIPARIS:
        for p in parts:
            out[p["id"]] = [f"S{j + 1:02d}" for j in range(p["qty"])]
    else:
        no = 0
        for p in parts:
            kalan = p["qty"]
            while kalan > 0:
                q = min(int(rng.choice(ADET_DAGILIMI)), kalan)
                no += 1
                out[p["id"]] += [f"S{no:02d}"] * q
                kalan -= q
    for p in parts:
        assert len(out[p["id"]]) == p["qty"], (veri["name"], p["id"], len(out[p["id"]]), p["qty"])
    return out


def ata(veri: dict, renk_sayisi: dict[str, int], palet_n: int = len(PALET), tohum: int = TOHUM) -> dict:
    """Örnek sözlüğüne (yerinde) ``renkler`` ve ``siparis`` alanlarını ekler; aynı girdi + tohum → aynı sonuç."""
    palet = PALET[:palet_n]
    rng = np.random.default_rng([tohum, zlib.crc32(veri["name"].encode())])
    sip = siparis_listesi(veri, rng)
    for p in veri["parts"]:
        figur = p["id"].startswith("K-FIG-")
        secim: dict[str, list[str]] = {}
        p["siparis"] = sip[p["id"]]
        p["renkler"] = []
        for s in p["siparis"]:
            if s not in secim:
                secim[s] = renk_sec(rng, renk_sayisi[p["id"]], figur, palet)
            p["renkler"].append(secim[s])
    veri.setdefault("meta", {})["renk"] = {"uretici": "tools.renk_ata", "tohum": tohum, "palet": list(palet),
                                           "sik_agirlik": SIK_AGIRLIK}
    return veri


def main() -> None:
    sure = json.loads((REAL / "sureler.json").read_text(encoding="utf-8"))["parcalar"]
    renk = {i: v["renk"] for i, v in sure.items()}
    for ad in SETLER:
        yol = REAL / f"{ad}.json"
        veri = ata(json.loads(yol.read_text(encoding="utf-8")), renk)
        yol.write_text(json.dumps(veri, indent=1, ensure_ascii=False), encoding="utf-8")
        kop = [tuple(r) for p in veri["parts"] for r in p["renkler"]]
        tek = [r[0] for r in kop if len(r) == 1]
        print(f"{ad}: {len(kop)} kopya, {len({s for p in veri['parts'] for s in p['siparis']})} sipariş, "
              f"tek renk {len(tek)} ({len(set(tek))} farklı renk), çok renk {len(kop) - len(tek)}")


if __name__ == "__main__":
    main()
