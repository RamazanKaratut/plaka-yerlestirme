"""Parametre ayarı: eşit ayar bütçesi, yalnız ayar örnekleri ve ayar tohumları.

Kurallar
  * Her ayarlanabilir algoritma (GA, HC, SA) aynı sayıda yapılandırma dener (12) ve her yapılandırma aynı
    ayar örneklerinde (instances/tuning, S-T-*) aynı ayar tohumlarıyla (experiments/seeds_tuning.txt, ilk 5)
    aynı MaxFEs ile koşar -> her algoritmanın ayar bütçesi 12 × 3 × 5 × MaxFEs FE. RS'nin parametresi yok.
  * Test örnekleri (S-R-*, gerçek setler) ve test tohumları (seeds.txt) ayarda HİÇ kullanılmaz.
  * Seçim: her ayar örneğinde yapılandırmalar ortalama f'ye göre sıralanır (küçük iyi, eşitlikte ortalama sıra);
    örnekler üzerinden ortalama sırası en küçük yapılandırma seçilir; eşitlikte ızgaradaki ilk sıra.
  * Tohumlu GA (GA-T) ayrı ayarlanmaz: GA'nın seçilen parametrelerini kullanır, yalnız ilk popülasyonu farklıdır.

Kullanım:
    python -m experiments.tune [--workers 15]      # ızgarayı koşar, seçer, experiments/tuned_params.json yazar
    python -m experiments.tune --analyze-only      # yalnız seçim (ham sonuçlar varsa)
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .stats import friedman, ranks_min

KOK = Path(__file__).resolve().parent.parent
MAX_FES = 20_000
N_RUNS = 5
AYAR_ORNEKLERI = ["instances/tuning/S-T-n050-buyuk.json", "instances/tuning/S-T-n100-karisik.json",
                  "instances/tuning/S-T-n100-kucuk.json"]

GA_SABIT = {"pc": 0.9, "elites": 2, "crossover": "ox", "mutation": "swap", "pm": None}
IZGARA = {
    "GA": ("ga", [dict(GA_SABIT, k=k, pop_size=sp, pm_per_n=pmn)
                  for k, sp, pmn in itertools.product((2, 4, 8), (50, 100), (1.0, 3.0))]),
    "HC": ("hill_climbing", [{"move": m, "p_rot": r}
                             for m, r in itertools.product(("swap", "insert", "inversion", "mixed"), (0.1, 0.2, 0.4))]),
    "SA": ("simulated_annealing", [{"t0": t0, "t_end": te, "move": "mixed", "p_rot": 0.2}
                                   for t0, te in itertools.product((0.1, 0.03, 0.01, 0.003), (1e-3, 1e-4, 1e-5))]),
    # 2026-12-09 yayın hazırlığı: güçlü rakip BRKGA, aynı ayar bütçesi (12 yapılandırma), Gonçalves & Resende 2011
    # önerilen aralıklar (pe 0,10–0,25, pm 0,10–0,30, rho 0,5–0,8)
    "BRKGA": ("brkga", [{"pop_size": sp, "pe": pe, "pm": pmu, "rho": rho}
                        for sp, (pe, pmu), rho in itertools.product((50, 100), ((0.1, 0.1), (0.2, 0.1), (0.2, 0.2)),
                                                                    (0.6, 0.75))]),
}


def etiket(aile: str, p: dict) -> str:
    if aile == "GA":
        return f"GA_k{p['k']}_sp{p['pop_size']}_pm{p['pm_per_n']:g}n"
    if aile == "HC":
        return f"HC_{p['move']}_r{p['p_rot']:g}"
    if aile == "SA":
        return f"SA_t0-{p['t0']:g}_te-{p['t_end']:g}"
    if aile == "BRKGA":
        return f"BRKGA_sp{p['pop_size']}_pe{p['pe']:g}_pm{p['pm']:g}_rho{p['rho']:g}"
    raise ValueError(aile)


def config() -> dict:
    algos = {}
    for aile, (algo, liste) in IZGARA.items():
        for p in liste:
            algos[etiket(aile, p)] = {"algo": algo, "params": p}
    return {"name": "ayar", "analysis": "tuning", "level": "rect", "max_fes": MAX_FES, "n_runs": N_RUNS,
            "seeds_file": "experiments/seeds_tuning.txt", "instances": AYAR_ORNEKLERI, "algorithms": algos,
            "trace_points": 100,
            "description": "Eşit ayar bütçesi: GA, HC, SA, BRKGA için 12'şer yapılandırma × 3 ayar örneği × 5 ayar tohumu."}


def select(out: Path) -> dict:
    out = Path(out)
    runs = pd.read_csv(out / "runs.csv")
    sonuc, md = {}, ["# Parametre ayarı", "",
                     f"Ayar örnekleri: {', '.join(Path(i).stem for i in AYAR_ORNEKLERI)}; "
                     f"{runs.seed.nunique()} ayar tohumu; MaxFEs = {int(runs.max_fes.iloc[0])}. "
                     "Hücre = ortalama f (küçük iyi). Sıra: her örnekte yapılandırmalar arası sıra, örnekler üzerinden ortalama.", ""]
    for aile, (algo, liste) in IZGARA.items():
        etiketler = [etiket(aile, p) for p in liste]
        r = runs[runs.label.isin(etiketler)]
        tablo = r.pivot_table(index="label", columns="instance", values="best_f", aggfunc="mean").loc[etiketler]
        sira = pd.DataFrame(ranks_min(tablo.T.values).T, index=tablo.index, columns=tablo.columns)
        tablo["ort_sira"] = sira.mean(axis=1)
        sec = int(np.argmin(tablo["ort_sira"].values))           # eşitlikte ızgaradaki ilk
        # yapılandırmaların birbirinden farklı olup olmadığı: bloklar = (örnek, tohum)
        blok = r.pivot_table(index=["instance", "seed"], columns="label", values="best_f")[etiketler]
        chi2, p = friedman(blok.values)
        sonuc[aile] = {"algo": algo, "label": etiketler[sec], "params": liste[sec],
                       "ortalama_sira": float(tablo["ort_sira"].iloc[sec]),
                       "friedman_chi2": chi2, "friedman_p": p}
        md += [f"## {aile} — seçilen: `{etiketler[sec]}`", "",
               f"Yapılandırmalar arası Friedman (bloklar = örnek × tohum, {len(blok)} blok): χ² = {chi2:.2f}, p = {p:.3g}.", "",
               "| yapılandırma | " + " | ".join(Path(c).stem for c in tablo.columns[:-1]) + " | ort. sıra |",
               "|---|" + "---|" * len(tablo.columns)]
        for lab, s in tablo.iterrows():
            isaret = " **←**" if lab == etiketler[sec] else ""
            md.append(f"| {lab}{isaret} | " + " | ".join(f"{v:.4f}" for v in s.values[:-1]) + f" | {s['ort_sira']:.2f} |")
        md.append("")
    sonuc["_meta"] = {"kaynak": f"results/{out.name}", "secim": "örnekler üzerinden ortalama sıra (ortalama f)",
                      "ayar_ornekleri": AYAR_ORNEKLERI, "ayar_tohum_sayisi": int(runs.seed.nunique()),
                      "max_fes": int(runs.max_fes.iloc[0])}
    (KOK / "experiments" / "tuned_params.json").write_text(json.dumps(sonuc, indent=1, ensure_ascii=False),
                                                           encoding="utf-8")
    (out / "AYAR.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))
    return sonuc


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--analyze-only", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cfg = config()
    (KOK / "experiments" / "configs" / "ayar.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False),
                                                              encoding="utf-8")
    from .run import execute
    execute(cfg, args.workers, args.analyze_only)


if __name__ == "__main__":
    main()
