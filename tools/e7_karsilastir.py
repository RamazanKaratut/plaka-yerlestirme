"""E7 karşılaştırması: kulenin etkisi (aynı yazıcı, kulesiz vs kuleli) ve yazıcılar arası plaka sayısı.

Kullanım:  python -m tools.e7_karsilastir   ->  results/e7_karsilastirma/OZET.md + plaka_sayisi.csv

Kulesiz CC2 kolu ayrı koşulmadı: E1'in GA/SA koşuları birebir aynı (plaka, tohum, ayar, 20 000 FE).
Eşleşme (instance, label, seed) üzerinden; testler eşli Wilcoxon, örnek başına Holm, etki A12.
Test PLAKA SAYISI (N) üzerinde yapılır, f üzerinde değil: kule kullanılabilir alanı küçültünce aynı yerleşimin
doluluk oranı (u) büyür ve f yapay olarak düşer; f yalnız aynı plaka içinde karşılaştırılabilir.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from experiments import stats

KOK = Path(__file__).resolve().parents[1]
SONUC = KOK / "results"
CIKTI = SONUC / "e7_karsilastirma"

KOSULLAR = {  # (yazıcı, kule) -> deney klasörü
    ("CC2", "kulesiz"): "e1",
    ("CC2", "kuleli"): "e7b_cc2_kule",
    ("Kobra X", "kulesiz"): "e7a_kobra_x",
    ("Kobra X", "kuleli"): "e7b_kobra_x_kule",
    ("U1", "kulesiz"): "e7a_u1",
    ("U1", "kuleli"): "e7b_u1_kule",
}
ALGOLAR = ["GA", "SA"]


def yukle() -> pd.DataFrame:
    parcalar = []
    for (yazici, kule), klasor in KOSULLAR.items():
        d = pd.read_csv(SONUC / klasor / "runs.csv")
        d = d[d.label.isin(ALGOLAR)].copy()
        d["yazici"], d["kule"] = yazici, kule
        parcalar.append(d)
    return pd.concat(parcalar, ignore_index=True)


def md_tablo(df: pd.DataFrame) -> str:
    kol = [str(c) for c in df.columns]
    satir = ["| " + " | ".join(kol) + " |", "|" + "---|" * len(kol)]
    for _, r in df.iterrows():
        h = []
        for v in r.values:
            h.append(f"{v:.4g}" if isinstance(v, (float, np.floating)) else str(v))
        satir.append("| " + " | ".join(h) + " |")
    return "\n".join(satir)


def kule_testleri(d: pd.DataFrame) -> pd.DataFrame:
    """Her yazıcı × algoritma × örnek: kulesiz (A) vs kuleli (B), plaka sayısı N üzerinde eşli Wilcoxon."""
    kayit = []
    for (yazici, algo, inst), g in d.groupby(["yazici", "label", "instance"]):
        a = g[g.kule == "kulesiz"].sort_values("seed")
        b = g[g.kule == "kuleli"].sort_values("seed")
        assert list(a.seed) == list(b.seed), (yazici, algo, inst)
        fa, fb = a.n_plates.to_numpy(float), b.n_plates.to_numpy(float)
        w, p = stats.wilcoxon(fa, fb)
        kayit.append(dict(yazici=yazici, algo=algo, instance=inst,
                          N_kulesiz=a.n_plates.mean(), N_kuleli=b.n_plates.mean(),
                          ek_plaka=b.n_plates.mean() - a.n_plates.mean(),
                          p=p, A12=stats.a12(fa, fb)))
    t = pd.DataFrame(kayit)
    t["p_holm"] = np.nan
    for _, idx in t.groupby(["yazici", "algo"]).groups.items():
        t.loc[idx, "p_holm"] = stats.holm(t.loc[idx, "p"].to_numpy())
    t["sonuc"] = np.where(t.p_holm < 0.05,
                          np.where(t.ek_plaka > 0, "kule plaka ekliyor", "kuleli daha az plaka"),
                          np.where(np.isclose(t.ek_plaka, 0), "aynı (hep eşit)", "fark yok"))
    return t


def main() -> None:
    CIKTI.mkdir(parents=True, exist_ok=True)
    d = yukle()
    n_seed = d.groupby(["yazici", "kule", "label", "instance"]).size()
    assert (n_seed == 30).all(), n_seed[n_seed != 30]

    # 1) Plaka sayısı tablosu (SA, ortalama N)
    plaka = (d.groupby(["instance", "yazici", "kule", "label"]).n_plates.mean()
             .unstack(["yazici", "kule", "label"]))
    plaka.to_csv(CIKTI / "plaka_sayisi.csv")

    # 2) Toplam plaka (10 örneğin ortalama N'lerinin toplamı) — bir "sipariş yükü" için kaç tabla
    toplam = (d.groupby(["yazici", "kule", "label", "instance"]).n_plates.mean()
              .groupby(["yazici", "kule", "label"]).sum().unstack("label").reset_index())

    # 3) Kule testleri
    t = kule_testleri(d)
    t.to_csv(CIKTI / "kule_testleri.csv", index=False)

    sa = d[d.label == "SA"].groupby(["instance", "yazici", "kule"]).n_plates.mean().unstack(["yazici", "kule"])
    sa.columns = [f"{y} {k}" for y, k in sa.columns]
    sa = sa.reset_index()

    ozet = t.groupby(["yazici", "algo"]).agg(
        anlamli_ornek=("p_holm", lambda s: int((s < 0.05).sum())),
        plaka_eklenen_ornek=("ek_plaka", lambda s: int((s > 0.05).sum())),
        toplam_ek_plaka=("ek_plaka", "sum")).reset_index()

    md = [
        "# E7 karşılaştırması — kule etkisi ve yazıcılar",
        "",
        "Kaynak: `e1` (CC2 kulesiz), `e7a_*` (kulesiz), `e7b_*` (kuleli); GA + SA, 10 örnek × 30 tohum, 20 000 FE.",
        "Üretim: `python -m tools.e7_karsilastir`.",
        "",
        "## Ortalama plaka sayısı (SA)",
        "",
        md_tablo(sa),
        "",
        "## Toplam plaka (10 örneğin ortalama N toplamı)",
        "",
        md_tablo(toplam),
        "",
        "## Kule etkisi özeti (örnek başına eşli Wilcoxon, yazıcı × algoritma içinde Holm)",
        "",
        md_tablo(ozet),
        "",
        "## Kule etkisi ayrıntı",
        "",
        "N üzerinde; A12 = P(N_kulesiz < N_kuleli); 0,5 üstü kulesiz daha az plaka.",
        "",
        md_tablo(t[["yazici", "algo", "instance", "N_kulesiz", "N_kuleli", "ek_plaka", "p_holm", "A12", "sonuc"]]),
        "",
    ]
    (CIKTI / "OZET.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
