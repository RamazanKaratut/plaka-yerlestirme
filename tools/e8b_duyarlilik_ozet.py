"""E8 adım 12 duyarlılık özeti (e8b_duyarlilik): bekleme cezalı GA ↔ bugünkü E8, w_B ve hazır yaşı ölçeğine göre.

Kullanım:  python -m tools.e8b_duyarlilik_ozet  ->  results/e8b_duyarlilik/DUYARLILIK.md + duyarlilik.csv

Her koşulda aynı tohumlarla eşli karşılaştırma (Wilcoxon, ölçü başına koşullar arasında Holm, A12 = P(cezalı < E8)).
Ölçüler: B (gün²), en uzun akış (gün), 3 ve 5 günü geçen sipariş, filament takma Y, plaka P, makespan M (sa).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

from experiments import stats
from tools.e7_karsilastir import md_tablo

KOK = Path(__file__).resolve().parents[1]
KLASOR = KOK / "results" / "e8b_duyarlilik"
KOSUL = [("w_B 0,02 (0–7 gün)", "GA-w0.02", "E8-c1"), ("w_B 0,05 (0–7 gün)", "GA-w0.05", "E8-c1"),
         ("w_B 0,15 (0–7 gün)", "GA-w0.15", "E8-c1"), ("0–3 gün (w_B 0,05)", "GA-c0.43", "E8-c0.43"),
         ("0–14 gün (w_B 0,05)", "GA-c2", "E8-c2")]
OLCU = {"B": "bekleme_B", "F_max": "akis_max_gun", "F>3g": "akis_3gun", "F>5g": "akis_5gun", "Y": "takma",
        "P": "n_plates", "M_sa": "makespan_h"}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    d = pd.read_csv(KLASOR / "runs.csv")
    kayit = []
    for ad, a_lab, e_lab in KOSUL:
        a = d[d.label == a_lab].sort_values("seed"); e = d[d.label == e_lab].sort_values("seed")
        assert list(a.seed) == list(e.seed) and len(a) == 30, (ad, len(a), len(e))
        for o, k in OLCU.items():
            x, y = a[k].to_numpy(float), e[k].to_numpy(float)
            p = 1.0 if np.allclose(x, y) else stats.wilcoxon(x, y)[1]
            kayit.append(dict(kosul=ad, olcu=o, cezali=x.mean(), e8=y.mean(),
                              degisim_yuzde=100 * (x.mean() - y.mean()) / y.mean() if y.mean() else 0.0,
                              p=p, A12=stats.a12(x, y)))
    t = pd.DataFrame(kayit)
    t["p_holm"] = np.nan
    for _, idx in t.groupby("olcu").groups.items():
        t.loc[idx, "p_holm"] = stats.holm(t.loc[idx, "p"].to_numpy())
    t["sonuc"] = np.where(t.p_holm < 0.05, np.where(t.cezali < t.e8, "cezalı az", "cezalı çok"), "fark yok")
    t = t.round(4)
    t.to_csv(KLASOR / "duyarlilik.csv", index=False)
    genis = t.pivot(index="kosul", columns="olcu", values="degisim_yuzde")[list(OLCU)].reindex([k[0] for k in KOSUL])
    md = ["# E8 adım 12 duyarlılığı — bekleme cezalı GA ↔ bugünkü E8 (R4, 30 tohum, 20 000 FE)", "",
          "Üretim: `python -m tools.e8b_duyarlilik_ozet`. Değişim % = (cezalı − E8) / E8; negatif = cezalı daha az.", "",
          "## Değişim yüzdeleri", "", md_tablo(genis.round(1).reset_index()), "",
          "## Ayrıntı (eşli Wilcoxon, ölçü içinde Holm)", "", md_tablo(t.drop(columns="p")), ""]
    (KLASOR / "DUYARLILIK.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md[:8]))


if __name__ == "__main__":
    main()
