"""E8 adım 12 karşılaştırması: sipariş bekleme (karesel akış süresi) ile renk gruplama arasındaki çatışma.

Kullanım:  python -m tools.e8b_karsilastir <deney> [--kontrol GA-bekleme] [--w 0.05]
           -> results/<deney>/BEKLEME.md + bekleme_ozet.csv (+ kontrol varsa bekleme_testleri.csv)

Her koşunun amacı kendi w_bekleme'siyle (bugünkü E8 için 0) hesaplandığından, karşılaştırma ortak bir ölçekte
yapılır: f_ortak = M + 0,5·Y + 0,25·P + w·B (w varsayılan: deneyin w_bekleme'si). Ayrıca bileşenler ayrı ayrı:
M (sa), Y, P, B (gün²), en uzun ve ortalama akış süresi (gün), 3 / 5 günü geçen sipariş. Kontrol verilirse her
rakiple eşli Wilcoxon (aynı tohumlar), örnek × ölçü içinde Holm, A12 = P(kontrol < rakip).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from experiments import stats
from tools.e7_karsilastir import md_tablo

KOK = Path(__file__).resolve().parents[1]
OLCU = {"f_ortak": "f_ortak", "M_sa": "makespan_h", "Y": "takma", "P": "n_plates", "B": "bekleme_B",
        "F_max_gun": "akis_max_gun", "F_ort_gun": "akis_ort_gun", "F>3g": "akis_3gun", "F>5g": "akis_5gun"}


def yukle(deney: str, w: float | None) -> tuple[pd.DataFrame, float]:
    klasor = KOK / "results" / deney
    d = pd.read_csv(klasor / "runs.csv")
    if w is None:
        w = float(json.loads((klasor / "config.json").read_text(encoding="utf-8"))["e8"].get("w_bekleme", 0.0))
    d["instance"] = d.instance.str.split("-").str[0]
    d["f_ortak"] = d.makespan_h + 0.5 * d.takma + 0.25 * d.n_plates + w * d.bekleme_B
    return d, w


def ozet(d: pd.DataFrame) -> pd.DataFrame:
    t = d.groupby(["instance", "label"]).agg(**{k: (v, "mean") for k, v in OLCU.items()},
                                             f_std=("f_ortak", "std"), n=("seed", "size")).reset_index()
    return t.sort_values(["instance", "f_ortak"]).round(3)


def testler(d: pd.DataFrame, kontrol: str) -> pd.DataFrame:
    kayit = []
    for inst, g in d.groupby("instance"):
        a = g[g.label == kontrol].sort_values("seed")
        for rakip in sorted(set(g.label) - {kontrol}):
            b = g[g.label == rakip].sort_values("seed")
            assert list(a.seed) == list(b.seed), (inst, rakip)
            for olcu, kol in OLCU.items():
                x, y = a[kol].to_numpy(float), b[kol].to_numpy(float)
                p = 1.0 if np.allclose(x, y) else stats.wilcoxon(x, y)[1]
                kayit.append(dict(instance=inst, rakip=rakip, olcu=olcu, kontrol=x.mean(), rakip_ort=y.mean(),
                                  fark_yuzde=100 * (y.mean() - x.mean()) / y.mean() if y.mean() else 0.0,
                                  p=p, A12=stats.a12(x, y)))
    t = pd.DataFrame(kayit)
    t["p_holm"] = np.nan
    for _, idx in t.groupby(["instance", "olcu"]).groups.items():
        t.loc[idx, "p_holm"] = stats.holm(t.loc[idx, "p"].to_numpy())
    t["sonuc"] = np.where(t.p_holm < 0.05, np.where(t.A12 > 0.5, "kontrol iyi", "rakip iyi"), "fark yok")
    return t.round(4)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("deney")
    ap.add_argument("--kontrol")
    ap.add_argument("--w", type=float)
    a = ap.parse_args()
    d, w = yukle(a.deney, a.w)
    cikti = KOK / "results" / a.deney
    oz = ozet(d)
    oz.to_csv(cikti / "bekleme_ozet.csv", index=False)
    md = [f"# {a.deney} — sipariş bekleme karşılaştırması", "",
          f"f_ortak = M + 0,5·Y + 0,25·P + {w:g}·B (B = Σ(F_s/24)², gün²); F_s = sipariş bitişi + hazır yaşı (gün).",
          f"Üretim: `python -m tools.e8b_karsilastir {a.deney}" + (f" --kontrol {a.kontrol}`" if a.kontrol else "`"),
          "", "## Ortalamalar", "", md_tablo(oz), ""]
    if a.kontrol:
        kt = testler(d, a.kontrol)
        kt.to_csv(cikti / "bekleme_testleri.csv", index=False)
        md += [f"## Kontrol ({a.kontrol}) vs rakipler — eşli Wilcoxon, örnek × ölçü içinde Holm", "",
               "fark_yuzde = (rakip − kontrol) / rakip; pozitif: kontrol küçük (iyi). A12 = P(kontrol < rakip).", "",
               md_tablo(kt[["instance", "rakip", "olcu", "kontrol", "rakip_ort", "fark_yuzde", "p_holm", "A12",
                            "sonuc"]]), ""]
    (cikti / "BEKLEME.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
