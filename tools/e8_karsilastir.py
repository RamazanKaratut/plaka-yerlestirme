"""E8 karşılaştırması: renge göre gruplama + çok yazıcılı atama, rakiplere karşı (gerçek setler R1–R5).

Kullanım:  python -m tools.e8_karsilastir            ->  results/e8_karsilastirma/OZET.md + csv'ler (v1)
           python -m tools.e8_karsilastir --surum v2 ->  results/e8_karsilastirma_v2/ (e8_rect_v2 + e8_poly_v2;
                                                          raporda kullanılan sürüm, adım 10b)

Kontrol = GA (renk, üç yazıcı). Her örnekte kontrol ile her rakip eşli Wilcoxon (aynı tohumlar), örnek içinde Holm,
etki A12 = P(kontrol < rakip) (0,5 üstü kontrol iyi). Ölçüler: amaç f (sa) ve bileşenleri ayrı ayrı: P (plaka),
Y (filament takma), M (makespan, sa). Ayrıca örnek başına Friedman (blok = tohum). Seviye 2 (e8_poly) varsa: GA vs
SA, GA vs GA-siparis ve seviye etkisi (GA rect vs poly). Sezgisel (LPT + renk) deterministik referans satırıdır.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from experiments import stats
from tools.e7_karsilastir import md_tablo

KOK = Path(__file__).resolve().parents[1]
SONUC = KOK / "results"
CIKTI = SONUC / "e8_karsilastirma"
KONTROL = "GA"
OLCULER = {"f": "best_f", "P": "n_plates", "Y": "takma", "M_sa": "makespan_h"}


def yukle(klasor: str) -> pd.DataFrame | None:
    yol = SONUC / klasor / "runs.csv"
    if not yol.exists():
        return None
    d = pd.read_csv(yol)
    d["instance"] = d.instance.str.replace("-", " ", n=1).str.split(" ").str[0]   # R1, R2, ...
    return d


def ozet_tablo(d: pd.DataFrame) -> pd.DataFrame:
    t = d.groupby(["instance", "label"]).agg(
        f=("best_f", "mean"), f_std=("best_f", "std"), P=("n_plates", "mean"), Y=("takma", "mean"),
        M_sa=("makespan_h", "mean"), CC2_sa=("bitis_h_CC2", "mean"), KOBRA_X_sa=("bitis_h_KOBRA_X", "mean"),
        U1_sa=("bitis_h_U1", "mean")).reset_index()
    sez = d.groupby("instance").agg(f=("heuristic_f", "first"), P=("heuristic_N", "first"),
                                    Y=("heuristic_takma", "first"), M_sa=("heuristic_makespan_h", "first")).reset_index()
    sez["label"] = "sezgisel (LPT+renk)"
    return pd.concat([t, sez], ignore_index=True).sort_values(["instance", "f"]).round(3)


def kontrol_testleri(d: pd.DataFrame, kontrol: str = KONTROL) -> pd.DataFrame:
    kayit = []
    for inst, g in d.groupby("instance"):
        a = g[g.label == kontrol].sort_values("seed")
        for rakip in sorted(set(g.label) - {kontrol}):
            b = g[g.label == rakip].sort_values("seed")
            assert list(a.seed) == list(b.seed), (inst, rakip)
            for olcu, kol in OLCULER.items():
                x, y = a[kol].to_numpy(float), b[kol].to_numpy(float)
                _, p = stats.wilcoxon(x, y)
                kayit.append(dict(instance=inst, rakip=rakip, olcu=olcu, kontrol=x.mean(), rakip_ort=y.mean(),
                                  fark=y.mean() - x.mean(), fark_yuzde=100 * (y.mean() - x.mean()) / y.mean(),
                                  p=p, A12=stats.a12(x, y)))
    t = pd.DataFrame(kayit)
    t["p_holm"] = np.nan
    for _, idx in t.groupby(["instance", "olcu"]).groups.items():
        t.loc[idx, "p_holm"] = stats.holm(t.loc[idx, "p"].to_numpy())
    t["sonuc"] = np.where(t.p_holm < 0.05, np.where(t.A12 > 0.5, f"{kontrol} iyi", "rakip iyi"), "fark yok")
    t["etki"] = [stats.a12_magnitude(v) for v in t.A12]
    return t


def friedman_tablo(d: pd.DataFrame) -> pd.DataFrame:
    kayit = []
    for inst, g in d.groupby("instance"):
        M = g.pivot(index="seed", columns="label", values="best_f")
        chi, p = stats.friedman(M.to_numpy())
        sira = pd.Series(stats.ranks_min(M.to_numpy()).mean(0), index=M.columns).sort_values()
        kayit.append(dict(instance=inst, chi2=chi, p=p, sira=", ".join(f"{k} {v:.2f}" for k, v in sira.items())))
    return pd.DataFrame(kayit)


def seviye_testi(r: pd.DataFrame, p_: pd.DataFrame) -> pd.DataFrame:
    kayit = []
    for lab in sorted(set(r.label) & set(p_.label)):
        for inst in sorted(set(r.instance)):
            a = r[(r.label == lab) & (r.instance == inst)].sort_values("seed")
            b = p_[(p_.label == lab) & (p_.instance == inst)].sort_values("seed")
            for olcu, kol in (("f", "best_f"), ("P", "n_plates")):
                x, y = a[kol].to_numpy(float), b[kol].to_numpy(float)
                _, p = stats.wilcoxon(x, y)
                kayit.append(dict(label=lab, instance=inst, olcu=olcu, dikdortgen=x.mean(), cokgen=y.mean(), p=p,
                                  A12_cokgen_iyi=stats.a12(y, x)))
    t = pd.DataFrame(kayit)
    t["p_holm"] = np.nan
    for _, idx in t.groupby(["label", "olcu"]).groups.items():
        t.loc[idx, "p_holm"] = stats.holm(t.loc[idx, "p"].to_numpy())
    return t


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--surum", choices=["v1", "v2"], default="v1")
    surum = ap.parse_args().surum
    ek = "" if surum == "v1" else "_v2"
    cikti = CIKTI.with_name(CIKTI.name + ek)
    cikti.mkdir(parents=True, exist_ok=True)
    r = yukle("e8_rect" + ek)
    if r is None:
        raise SystemExit(f"results/e8_rect{ek}/runs.csv yok")
    n_seed = r.groupby(["label", "instance"]).size()
    assert (n_seed == 30).all(), n_seed[n_seed != 30]
    oz = ozet_tablo(r); oz.to_csv(cikti / "ozet_rect.csv", index=False)
    kt = kontrol_testleri(r); kt.to_csv(cikti / "kontrol_testleri_rect.csv", index=False)
    fr = friedman_tablo(r); fr.to_csv(cikti / "friedman_rect.csv", index=False)
    v2_not = ("v2 (adım 10b): plaka başına tek işlem profili, figür zarfı 6 mm, ölçülen kule yasak bölgesi. "
              "Raporda bu sürüm kullanılır." if surum == "v2" else
              "v1 (ilk model); raporda v2 kullanılır: `--surum v2`.")
    md = [f"# E8 karşılaştırması ({surum}) — renge göre gruplama + çok yazıcılı atama", "",
          f"Kaynak: `e8_rect{ek}` (+ `e8_poly{ek}`); R1–R5 × 30 tohum, 20 000 FE. Amaç f = M (sa) + 0,5·Y + 0,25·P.",
          v2_not, "",
          f"Üretim: `python -m tools.e8_karsilastir{' --surum v2' if ek else ''}`.", "",
          "## Seviye 1 ortalamaları (f, P plaka, Y filament takma, M makespan sa, yazıcı bitişleri sa)", "",
          md_tablo(oz), "",
          "## Kontrol (GA, renk, üç yazıcı) vs rakipler — eşli Wilcoxon, örnek × ölçü içinde Holm", "",
          "fark = rakip − kontrol (pozitif: kontrol daha iyi), fark_yuzde rakibe göre; A12 = P(kontrol < rakip).", "",
          md_tablo(kt[["instance", "rakip", "olcu", "kontrol", "rakip_ort", "fark", "fark_yuzde", "p_holm", "A12",
                       "etki", "sonuc"]]), "",
          "## Friedman (blok = tohum, amaç f), ortalama sıra", "", md_tablo(fr), ""]
    p_ = yukle("e8_poly" + ek)
    if p_ is not None and (p_.groupby(["label", "instance"]).size() == 30).all():
        ozp = ozet_tablo(p_); ozp.to_csv(cikti / "ozet_poly.csv", index=False)
        ktp = kontrol_testleri(p_); ktp.to_csv(cikti / "kontrol_testleri_poly.csv", index=False)
        sv = seviye_testi(r, p_); sv.to_csv(cikti / "seviye_testi.csv", index=False)
        md += ["## Seviye 2 (çokgen) ortalamaları", "", md_tablo(ozp), "",
               "## Seviye 2: kontrol (GA) vs rakipler", "",
               md_tablo(ktp[["instance", "rakip", "olcu", "kontrol", "rakip_ort", "fark", "fark_yuzde", "p_holm",
                             "A12", "etki", "sonuc"]]), "",
               "## Seviye etkisi (aynı algoritma, rect vs poly; A12 = P(çokgen < dikdörtgen))", "",
               md_tablo(sv), ""]
    (cikti / "OZET.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
