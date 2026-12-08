"""E8 adım 10 duyarlılık özeti: renk gruplamasının kazancı (siparişe göre GA'ya karşı) koşullara göre nasıl değişir;
ayrıca tohumlu GA (GA-T) ↔ GA.

Kaynak: results/e8_rect (temel: R4, takma 180 s, palet 13, 4 yuva, w_takma 0,5), e8_duyarlilik, e8_palet, e8_gat.
Her koşulda renge göre GA ile siparişe göre GA aynı 30 tohumla koşulur; eşli Wilcoxon + Holm (koşullar üzerinden).
Not: f'nin ölçeği koşula göre değişir (takma süresi M'ye, w_takma ağırlığa girer), bu yüzden koşullar arası f değil
kazanç yüzdesi ve bileşenler (P, Y, M) karşılaştırılır.

Kullanım: python -m tools.e8_duyarlilik_ozet  →  results/e8_duyarlilik/DUYARLILIK.md
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.stats import wilcoxon

KOK = Path(__file__).resolve().parents[1]
R = KOK / "results"


def oku(deney: str, ornek: str, etiket: str) -> dict[int, dict]:
    out = {}
    for f in (R / deney / "raw" / ornek / etiket).glob("seed_*.json"):
        r = json.loads(f.read_text(encoding="utf-8"))
        out[r["seed_index"]] = {"f": r["best_f"], "P": r["n_plates"], "Y": r["takma"], "M": r["makespan_h"],
                                "sez": r["heuristic_f"]}
    return out


def holm(p: list[float]) -> list[float]:
    s = np.argsort(p); m = len(p); out = np.empty(m); en = 0.0
    for r, i in enumerate(s):
        en = max(en, min(1.0, (m - r) * p[i])); out[i] = en
    return list(out)


def a12(x: np.ndarray, y: np.ndarray) -> float:
    """P(x < y) + 0,5 P(x = y)."""
    return float(((x[:, None] < y[None]).sum() + 0.5 * (x[:, None] == y[None]).sum()) / (len(x) * len(y)))


def main() -> None:
    R4 = "R4-karisik-siparis"
    kosullar = [("temel (180 s, palet 13, 4 yuva, w_Y 0,5)", "e8_rect", R4, ""),
                ("takma 60 s", "e8_duyarlilik", R4, "-takma60"),
                ("takma 300 s", "e8_duyarlilik", R4, "-takma300"),
                ("CC2 tek yuvalı", "e8_duyarlilik", R4, "-CC2tek"),
                ("w_Y = 0,25", "e8_duyarlilik", R4, "-wY025"),
                ("w_Y = 1", "e8_duyarlilik", R4, "-wY1"),
                ("palet 5", "e8_palet", R4 + "_p5", ""),
                ("palet 8", "e8_palet", R4 + "_p8", "")]
    satir, p_list = [], []
    for ad, deney, ornek, son in kosullar:
        g, s = oku(deney, ornek, "GA" + son), oku(deney, ornek, "GA-siparis" + son)
        k = sorted(set(g) & set(s))
        if not k:
            continue
        v = {b: (np.array([g[i][b] for i in k]), np.array([s[i][b] for i in k])) for b in ("f", "P", "Y", "M")}
        x, y = v["f"]
        p = float(wilcoxon(x, y).pvalue) if np.any(x != y) else 1.0
        p_list.append(p)
        satir.append([ad, len(k), x.mean(), y.mean(), 100 * (y.mean() - x.mean()) / y.mean(), p, a12(x, y),
                      *[f"{v[b][0].mean():.1f} / {v[b][1].mean():.1f}" for b in ("P", "Y", "M")],
                      float(np.mean([g[i]["sez"] for i in k]))])
    ph = holm(p_list)
    md = ["# E8 duyarlılık (adım 10)", "",
          "R4, seviye 1, 30 tohum, 20 000 FE. Her koşulda renge göre GA ile siparişe göre GA (bugünkü yöntem) aynı "
          "tohumlarla. kazanç = (siparişe göre − renge göre) / siparişe göre, f üzerinden. p_holm: koşullar üzerinden "
          "Holm. A12 = P(renk < sipariş). Hücrelerde renk / sipariş ortalaması.", "",
          "| koşul | n | f renk | f sipariş | kazanç % | p_holm | A12 | P | Y | M (sa) | sezgisel f |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r, q in zip(satir, ph):
        md.append(f"| {r[0]} | {r[1]} | {r[2]:.2f} | {r[3]:.2f} | {r[4]:.1f} | {q:.2g} | {r[6]:.2f} | {r[7]} | {r[8]} | "
                  f"{r[9]} | {r[10]:.2f} |")
    # tohumlu GA
    md += ["", "## Tohumlu GA (GA-T, ilk bireyi LPT + renk sezgiseli) ↔ GA (rastgele başlangıç)", "",
           "| örnek | GA | GA-T | sezgisel | p (Wilcoxon) | p_holm | A12 = P(GA-T < GA) |", "|---|---|---|---|---|---|---|"]
    tg = []
    for ornek in ("R1-cakmaklik", "R2-anahtarlik", "R3-acacak", R4, "R5-buyuk-kafa"):
        g, t = oku("e8_rect", ornek, "GA"), oku("e8_gat", ornek, "GA-T")
        k = sorted(set(g) & set(t))
        if not k:
            continue
        x = np.array([g[i]["f"] for i in k]); y = np.array([t[i]["f"] for i in k])
        tg.append((ornek, x.mean(), y.mean(), g[k[0]]["sez"], float(wilcoxon(x, y).pvalue), a12(y, x)))
    for r, q in zip(tg, holm([r[4] for r in tg])):
        md.append(f"| {r[0]} | {r[1]:.2f} | {r[2]:.2f} | {r[3]:.2f} | {r[4]:.2g} | {q:.2g} | {r[5]:.2f} |")
    cikti = R / "e8_duyarlilik" / "DUYARLILIK.md"
    cikti.parent.mkdir(exist_ok=True)
    cikti.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
