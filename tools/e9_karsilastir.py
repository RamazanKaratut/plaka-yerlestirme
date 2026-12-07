"""E9 karşılaştırması: Seviye 1 (dikdörtgen kutu) vs Seviye 2 (gerçek ayak izi çokgeni), gerçek setler R1–R5.

Kullanım:  python -m tools.e9_karsilastir   ->  results/e9_karsilastirma/OZET.md + csv'ler

Eşleşme (instance, label, seed) üzerinden; testler eşli Wilcoxon, algoritma içinde 5 örnek için Holm, etki A12.
Test PLAKA SAYISI (N) üzerinde yapılır, f üzerinde değil: seviye 1'de paketlenen alan kutu alanı, seviye 2'de
çokgen alanı olduğundan f'in doluluk terimi seviyeler arasında karşılaştırılamaz.
Ayrıca seviye 2 içinde GA vs SA (N ve f; aynı seviyede f karşılaştırılabilir) ve süre oranı.
"""
from __future__ import annotations

from pathlib import Path

import sys

import numpy as np
import pandas as pd

from experiments import stats
from tools.e7_karsilastir import md_tablo

KOK = Path(__file__).resolve().parents[1]
SONUC = KOK / "results"
CIKTI = SONUC / "e9_karsilastirma"

SEVIYELER = {"dikdortgen": "e9_rect", "cokgen": "e9_poly"}
ALGOLAR = ["GA", "SA"]


def yukle() -> pd.DataFrame:
    parcalar = []
    for sev, klasor in SEVIYELER.items():
        d = pd.read_csv(SONUC / klasor / "runs.csv")
        d = d[d.label.isin(ALGOLAR)].copy()
        d["seviye"] = sev
        parcalar.append(d)
    return pd.concat(parcalar, ignore_index=True)


def _holm_grup(t: pd.DataFrame, grup: list[str]) -> pd.DataFrame:
    t["p_holm"] = np.nan
    for _, idx in t.groupby(grup).groups.items():
        t.loc[idx, "p_holm"] = stats.holm(t.loc[idx, "p"].to_numpy())
    return t


def seviye_testleri(d: pd.DataFrame) -> pd.DataFrame:
    """Her algoritma × örnek: dikdörtgen (A) vs çokgen (B), N üzerinde eşli Wilcoxon."""
    kayit = []
    for (algo, inst), g in d.groupby(["label", "instance"]):
        a = g[g.seviye == "dikdortgen"].sort_values("seed")
        b = g[g.seviye == "cokgen"].sort_values("seed")
        assert list(a.seed) == list(b.seed), (algo, inst)
        na, nb = a.n_plates.to_numpy(float), b.n_plates.to_numpy(float)
        _, p = stats.wilcoxon(na, nb)
        kayit.append(dict(algo=algo, instance=inst, n=int(a.n.iloc[0]),
                          N_dikdortgen=na.mean(), N_cokgen=nb.mean(),
                          kazanc=na.mean() - nb.mean(),
                          kazanc_yuzde=100 * (na.mean() - nb.mean()) / na.mean(),
                          LB_dikdortgen=a.lower_bound.iloc[0], LB_cokgen=b.lower_bound.iloc[0],
                          p=p, A12=stats.a12(nb, na),
                          sure_orani=b.runtime_s.mean() / a.runtime_s.mean()))
    t = _holm_grup(pd.DataFrame(kayit), ["algo"])
    t["sonuc"] = np.where(t.p_holm < 0.05,
                          np.where(t.kazanc > 0, "çokgen daha az plaka", "çokgen daha çok plaka"),
                          np.where(np.isclose(t.kazanc, 0), "aynı (hep eşit)", "fark yok"))
    return t


def algo_testleri(d: pd.DataFrame) -> pd.DataFrame:
    """Her seviye × örnek: GA (A) vs SA (B); N ve f üzerinde eşli Wilcoxon (f aynı seviye içinde geçerli)."""
    kayit = []
    for (sev, inst), g in d.groupby(["seviye", "instance"]):
        a = g[g.label == "GA"].sort_values("seed")
        b = g[g.label == "SA"].sort_values("seed")
        assert list(a.seed) == list(b.seed), (sev, inst)
        for olcu, kol in (("N", "n_plates"), ("f", "best_f")):
            fa, fb = a[kol].to_numpy(float), b[kol].to_numpy(float)
            _, p = stats.wilcoxon(fa, fb)
            kayit.append(dict(seviye=sev, olcu=olcu, instance=inst, GA=fa.mean(), SA=fb.mean(),
                              p=p, A12=stats.a12(fa, fb)))
    t = _holm_grup(pd.DataFrame(kayit), ["seviye", "olcu"])
    t["kazanan"] = np.where(t.p_holm < 0.05, np.where(t.A12 > 0.5, "GA", "SA"), "fark yok")
    return t


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")  # Windows konsolu (cp1254) '−' basamiyor
    CIKTI.mkdir(parents=True, exist_ok=True)
    d = yukle()
    n_seed = d.groupby(["seviye", "label", "instance"]).size()
    assert (n_seed == 30).all(), n_seed[n_seed != 30]

    sv = seviye_testleri(d)
    sv.to_csv(CIKTI / "seviye_testleri.csv", index=False)
    al = algo_testleri(d)
    al.to_csv(CIKTI / "ga_sa_testleri.csv", index=False)

    tablo = (d.groupby(["instance", "seviye", "label"]).n_plates
             .agg(["mean", "std", "min", "max"]).round(3).reset_index())
    tablo.to_csv(CIKTI / "plaka_sayisi.csv", index=False)

    toplam = (d.groupby(["seviye", "label", "instance"]).n_plates.mean()
              .groupby(["seviye", "label"]).sum().unstack("label").reset_index())

    md = [
        "# E9 karşılaştırması — dikdörtgen kutu (Seviye 1) vs gerçek ayak izi (Seviye 2)",
        "",
        "Kaynak: `e9_rect`, `e9_poly`; CC2, ayarlı GA + SA, R1–R5 × 30 tohum, 20 000 FE.",
        "Üretim: `python -m tools.e9_karsilastir`.",
        "",
        "## Toplam plaka (5 örneğin ortalama N toplamı)",
        "",
        md_tablo(toplam),
        "",
        "## Seviye etkisi (N üzerinde eşli Wilcoxon, algoritma içinde Holm)",
        "",
        "kazanc = N_dikdörtgen − N_çokgen (pozitif: gerçek şekil plaka kazandırıyor); "
        "A12 = P(N_çokgen < N_dikdörtgen); sure_orani = çokgen / dikdörtgen koşu süresi.",
        "",
        md_tablo(sv[["algo", "instance", "n", "N_dikdortgen", "N_cokgen", "kazanc", "kazanc_yuzde",
                     "LB_dikdortgen", "LB_cokgen", "p_holm", "A12", "sure_orani", "sonuc"]]),
        "",
        "## GA vs SA (her seviye içinde; A12 = P(GA < SA), 0,5 üstü GA iyi)",
        "",
        md_tablo(al[["seviye", "olcu", "instance", "GA", "SA", "p_holm", "A12", "kazanan"]]),
        "",
    ]
    (CIKTI / "OZET.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
