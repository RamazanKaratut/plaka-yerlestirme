"""E8 adım 12: her siparişe *hazır zamanı* atar (tasarımın baskıya hazır olduğu an; şimdiden kaç saat önce).

R1–R5'te gerçek tarih yok (sipariş yapısı R4'te gerçek, diğerlerinde sentetik; tools/renk_ata.py). Bu yüzden her
siparişe tohumlu, eşit dağılımlı 0–``MAX_GUN`` gün (saat cinsinden, 0,1 sa'e yuvarlı) atanır (varsayım; raporda
sınırlılık, duyarlılıkta ölçek ``load_e8(hazir_carpan=...)`` ile değiştirilir).

Örnek dosyasına yalnız ``meta.siparis_hazir_saat`` ({sipariş: saat}) ve ``meta.hazir`` (üretici, tohum, dağılım)
eklenir; eski alanlar değişmez, E1–E9 ve E8 (w_bekleme = 0) sonuçları etkilenmez.

Kullanım: python -m tools.hazir_ata
"""
from __future__ import annotations

import json
import zlib

import numpy as np

from tools.renk_ata import REAL, SETLER

TOHUM = 20261209
MAX_GUN = 7.0


def ata(veri: dict, max_gun: float = MAX_GUN, tohum: int = TOHUM) -> dict:
    """Örnek sözlüğüne (yerinde) ``meta.siparis_hazir_saat`` ekler; aynı girdi + tohum → aynı sonuç. Siparişler
    ilk görülme sırasıyla (parça kayıtları sırasıyla) çekilir."""
    siparisler = list(dict.fromkeys(s for p in veri["parts"] for s in p["siparis"]))
    rng = np.random.default_rng([tohum, zlib.crc32(veri["name"].encode())])
    saat = rng.uniform(0.0, 24.0 * max_gun, len(siparisler))
    meta = veri.setdefault("meta", {})
    meta["siparis_hazir_saat"] = {s: round(float(h), 1) for s, h in zip(siparisler, saat)}
    meta["hazir"] = {"uretici": "tools.hazir_ata", "tohum": tohum, "dagilim": f"esit 0-{max_gun:g} gun (saat)"}
    return veri


def main() -> None:
    for ad in SETLER:
        yol = REAL / f"{ad}.json"
        veri = ata(json.loads(yol.read_text(encoding="utf-8")))
        yol.write_text(json.dumps(veri, indent=1, ensure_ascii=False), encoding="utf-8")
        h = np.array(list(veri["meta"]["siparis_hazir_saat"].values())) / 24
        print(f"{ad}: {len(h)} sipariş, hazır yaşı ort {h.mean():.2f} gün, en eski {h.max():.2f} gün, "
              f">3 gün {int((h > 3).sum())}")


if __name__ == "__main__":
    main()
