"""Sentetik dikdörtgen örnek üreteci (seviye 1).

Boyut dağılımları (kenar uzunlukları, mm, düzgün dağılım):
  kucuk   : 10-50   (anahtarlık / çakmaklık ölçeği)
  buyuk   : 40-120  (açacak / figür ölçeği)
  karisik : %70 kucuk + %30 50-120
Yükseklik 2-80 mm (yalnız Z kısıtı için; amaç fonksiyonuna girmez).

Her örnek kendi sabit tohumuyla üretilir; dosyalar repoya yazılır, üreteç de tekrarlanabilir.

Test örnekleri (S-R-*, instances/synthetic) deneylerde, ayar örnekleri (S-T-*, instances/tuning) yalnız parametre
ayarında kullanılır. Ayar örnekleri aynı dağılımlardan, ayrı tohumlarla üretilir; test örnekleriyle ortak parça yoktur.
Kullanım:  python -m problem.synthetic
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from .instance import save_instance

DAGILIMLAR = ("kucuk", "buyuk", "karisik")
BOYUTLAR = (25, 50, 100, 200)
# kucuk dağılımda n=25 ve n=50 tek plakaya sığıyor (alt sınır 1): bütün çözümler aynı değeri alır,
# karşılaştırma anlamsız olduğundan bu iki örnek üretilmez.
ATLA = {("kucuk", 25), ("kucuk", 50)}
KOK_TOHUM = 20261204
CIKTI = Path(__file__).resolve().parent.parent / "instances" / "synthetic"

# Ayar örnekleri: üç dağılımın her biri bir kez; n=200 ayarda yok (süre), test kümesinde var.
AYAR = (("buyuk", 50), ("karisik", 100), ("kucuk", 100))
AYAR_KOK_TOHUM = KOK_TOHUM + 500_000
AYAR_CIKTI = Path(__file__).resolve().parent.parent / "instances" / "tuning"


def _kenar(dagilim: str, n: int, rng: np.random.Generator) -> np.ndarray:
    if dagilim == "kucuk":
        return rng.uniform(10, 50, n)
    if dagilim == "buyuk":
        return rng.uniform(40, 120, n)
    if dagilim == "karisik":
        buyuk = rng.random(n) < 0.3
        return np.where(buyuk, rng.uniform(50, 120, n), rng.uniform(10, 50, n))
    raise ValueError(dagilim)


def generate(n: int, dagilim: str, seed: int) -> list[dict]:
    rng = np.random.default_rng(seed)
    w = np.round(_kenar(dagilim, n, rng), 1)
    if dagilim == "karisik":
        # aynı parçanın iki kenarı aynı sınıftan gelsin (büyük parça iki yönde de büyük)
        d = np.round(np.where(w >= 50, rng.uniform(50, 120, n), rng.uniform(10, 50, n)), 1)
    else:
        d = np.round(_kenar(dagilim, n, rng), 1)
    h = np.round(rng.uniform(2, 80, n), 1)
    return [{"id": f"p{i:03d}", "w": float(w[i]), "d": float(d[i]), "h": float(h[i]), "qty": 1} for i in range(n)]


def instance_name(n: int, dagilim: str, onek: str = "S-R") -> str:
    return f"{onek}-n{n:03d}-{dagilim}"


def _yaz(klasor: Path, onek: str, dag: str, n: int, seed: int, amac: str) -> None:
    ad = instance_name(n, dag, onek)
    save_instance(klasor / f"{ad}.json", ad, "CC2", generate(n, dag, seed), gap=3.0, margin=3.0,
                  description=f"Sentetik dikdörtgen ({amac}), n={n}, dağılım={dag}",
                  meta={"generator": "problem.synthetic", "seed": seed, "dagilim": dag, "amac": amac})
    print(ad)


def main() -> None:
    CIKTI.mkdir(parents=True, exist_ok=True)
    AYAR_CIKTI.mkdir(parents=True, exist_ok=True)
    for j, dag in enumerate(DAGILIMLAR):
        for n in BOYUTLAR:
            if (dag, n) in ATLA:
                continue
            _yaz(CIKTI, "S-R", dag, n, KOK_TOHUM + 1000 * j + n, "test")
    for dag, n in AYAR:
        j = DAGILIMLAR.index(dag)
        _yaz(AYAR_CIKTI, "S-T", dag, n, AYAR_KOK_TOHUM + 1000 * j + n, "ayar")


if __name__ == "__main__":
    main()
