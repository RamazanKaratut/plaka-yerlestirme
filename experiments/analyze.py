"""Deney analizi: özet tablolar, eşleşmiş testler, yakınsama / kutu / çeşitlilik grafikleri.

Kullanım:  python -m experiments.analyze results/<ad>
"""
from __future__ import annotations

import itertools
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from .stats import (a12, a12_magnitude, describe, friedman, holm, posthoc_vs_control,  # noqa: E402
                    ranks_min, wilcoxon)

# Renk varlığı izler, sırayı değil: her algoritmanın rengi bütün grafiklerde sabittir (doğrulanmış kategorik palet).
SABIT_RENK = {"GA": "#257de0", "RS": "#f47230", "HC": "#00b894", "SA": "#f2a600", "GA-T": "#6a4ce2",
              "BRKGA": "#ee7fac", "GA-k2": "#008a17", "GA-k4": "#ec4647", "GA-k8": "#ee7fac"}
YEDEK = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
METIN, METIN2, IZGARA = "#1f1f1f", "#6b6b6b", "#e6e6e6"


def renkler(labels: list[str]) -> dict[str, str]:
    r, bos = {}, [c for c in YEDEK if c not in {SABIT_RENK.get(l) for l in labels}]
    for l in labels:
        r[l] = SABIT_RENK.get(l) or bos.pop(0)
    return r


def _stil(ax):
    ax.grid(True, color=IZGARA, linewidth=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(METIN2)
    ax.tick_params(colors=METIN2, labelsize=8)
    ax.xaxis.label.set_color(METIN); ax.yaxis.label.set_color(METIN)


def _kaydet(fig, yol: Path):
    yol.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(yol.with_suffix(".png"), dpi=200, bbox_inches="tight")
    fig.savefig(yol.with_suffix(".pdf"), bbox_inches="tight")
    plt.close(fig)


REF = "#6b6b6b"


def plot_convergence(conv: pd.DataFrame, inst: str, labels: list[str], out: Path, sezgisel: float | None = None) -> None:
    c = conv[conv.instance == inst].copy()
    c["gap"] = c.best_f - c.lower_bound
    renk = renkler(labels)
    n_kosu = c.seed_index.nunique()
    fig, ax = plt.subplots(figsize=(6.0, 3.6))
    sonlar = []
    for l in labels:
        g = c[c.label == l].groupby("fes")["gap"]
        m, q1, q3 = g.mean(), g.quantile(0.25), g.quantile(0.75)
        ax.fill_between(m.index, q1.values, q3.values, color=renk[l], alpha=0.18, linewidth=0)
        ax.plot(m.index, m.values, color=renk[l], linewidth=2, label=l)
        sonlar.append((float(m.values[-1]), l, m.index[-1]))
    # satır sonu etiketleri: log eksende birbirine çok yakınsa dikeyde aç (üst üste binmesin)
    sonlar.sort()
    onceki = None
    for k, (v, l, x) in enumerate(sonlar):
        kay = 0
        if onceki is not None and abs(np.log10(v) - np.log10(onceki[0])) < 0.03:
            kay = onceki[1] + 9
        ax.annotate(l, (x, v), xytext=(4, kay), textcoords="offset points", va="center", fontsize=8, color=METIN)
        onceki = (v, kay)
    if sezgisel is not None:
        lb = c.lower_bound.iloc[0]
        ax.axhline(sezgisel - lb, color=REF, linewidth=1.2, linestyle="--")
        ax.annotate("sezgisel (alan azalan, 1 çözüm)", (0, sezgisel - lb), xytext=(2, 3), textcoords="offset points",
                    fontsize=7, color=METIN2)
    ax.set_yscale("log")
    ax.set_xlabel("FEs (uygunluk değerlendirmesi)")
    ax.set_ylabel("f − alt sınır (log)")
    ax.set_title(f"{inst}: yakınsama ({n_kosu} koşu ortalaması, gölge = çeyrekler arası)", fontsize=9, color=METIN, loc="left")
    _stil(ax)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    _kaydet(fig, out / "figures" / f"yakinsama_{inst}")


def plot_box(runs: pd.DataFrame, inst: str, labels: list[str], out: Path) -> None:
    r = runs[runs.instance == inst]
    sezgisel = float(r.heuristic_f.iloc[0])
    renk = renkler(labels)
    fig, ax = plt.subplots(figsize=(1.2 + 1.1 * len(labels), 3.4))
    veri = [r[r.label == l].best_f.values for l in labels]
    bp = ax.boxplot(veri, widths=0.5, patch_artist=True, medianprops={"color": METIN, "linewidth": 1.5},
                    whiskerprops={"color": METIN2}, capprops={"color": METIN2}, showfliers=False)
    for p, l in zip(bp["boxes"], labels):
        p.set_facecolor(renk[l]); p.set_alpha(0.35); p.set_edgecolor(renk[l])
    rng = np.random.default_rng(0)
    for k, (v, l) in enumerate(zip(veri, labels), 1):
        ax.scatter(k + rng.uniform(-0.12, 0.12, v.size), v, s=10, color=renk[l], edgecolor="white", linewidth=0.5,
                   zorder=3)
    ax.axhline(sezgisel, color=REF, linewidth=1.2, linestyle="--")
    ax.annotate("sezgisel", (0.55, sezgisel), xytext=(0, 3), textcoords="offset points", fontsize=7, color=METIN2)
    ax.set_xticks(range(1, len(labels) + 1), labels)
    ax.set_ylabel("son en iyi f (küçük iyi)")
    ax.set_title(f"{inst}: {r.seed_index.nunique()} koşunun dağılımı", fontsize=9, color=METIN, loc="left")
    _stil(ax)
    _kaydet(fig, out / "figures" / f"kutu_{inst}")


def plot_diversity(div: pd.DataFrame, inst: str, out: Path) -> None:
    """Genotip ve fenotip çeşitliliği ayrı panellerde. Genotipte düz çizgi = permütasyon Hamming, kesikli =
    kopya simetrisinden arındırılmış (tip, dönme) dizisi Hamming (bütün parçalar farklıysa ikisi üst üste)."""
    d = div[div.instance == inst]
    labels = list(dict.fromkeys(d.label))
    renk = renkler(labels)
    paneller = [("div_perm", "genotip: ortalama ikili Hamming (düz: permütasyon, kesikli: tip dizisi)")]
    if "fen_benzersiz" in d:
        paneller.append(("fen_benzersiz", "fenotip: farklı yerleşim oranı (kopya ve plaka sırası simetrisi hariç)"))
    paneller.append(("fit_std", "fenotip: uygunluk standart sapması"))
    fig, axs = plt.subplots(len(paneller), 1, figsize=(6.0, 2.3 * len(paneller)), sharex=True)
    for ax, (kol, baslik) in zip(axs, paneller):
        for l in labels:
            dl = d[d.label == l]
            ciz = [(kol, "-")] + ([("div_tip", "--")] if kol == "div_perm" and "div_tip" in d else [])
            for k, stil in ciz:
                g = dl.groupby("fes")[k]
                m, q1, q3 = g.mean(), g.quantile(0.25), g.quantile(0.75)
                if stil == "-":
                    ax.fill_between(m.index, q1.values, q3.values, color=renk[l], alpha=0.18, linewidth=0)
                ax.plot(m.index, m.values, color=renk[l], linewidth=2 if stil == "-" else 1.2, linestyle=stil,
                        label=l if stil == "-" else None)
        ax.set_title(baslik, fontsize=9, color=METIN, loc="left")
        _stil(ax)
    axs[-1].set_xlabel("FEs")
    axs[0].legend(frameon=False, fontsize=8)
    _kaydet(fig, out / "figures" / f"cesitlilik_{inst}")


def _eslesik(r: pd.DataFrame, labels: list[str]) -> pd.DataFrame:
    """(tohum, algoritma) best_f matrisi; tohumlar bütün algoritmalarda aynı olmalı."""
    M = r.pivot_table(index="seed", columns="label", values="best_f")
    M = M[[l for l in labels if l in M.columns]]
    if M.isna().any().any():
        raise ValueError("eşleşmiş test için tohumlar bütün algoritmalarda aynı olmalı")
    return M


def summary_tables(runs: pd.DataFrame, labels: list[str]) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Özet; ikili Wilcoxon + A12 (örnek içinde çiftler üzerinden Holm düzeltmesi); ≥3 algoritmada örnek başına
    Friedman (bloklar = tohumlar)."""
    ozet, testler, fr = [], [], []
    for inst, r in runs.groupby("instance", sort=False):
        for l in labels:
            x = r[r.label == l].sort_values("seed_index")
            if x.empty:
                continue
            s = describe(x.best_f)
            ozet.append({"instance": inst, "algo": l, **{f"f_{k}": v for k, v in s.items()},
                         "N_mean": x.n_plates.mean(), "N_median": x.n_plates.median(), "N_best": x.n_plates.min(),
                         "N_worst": x.n_plates.max(), "LB": int(x.lower_bound.iloc[0]),
                         "sezgisel_f": float(x.heuristic_f.iloc[0]), "sezgisel_N": int(x.heuristic_N.iloc[0]),
                         "bos_alan_cm2_mean": x.empty_area_mm2.mean() / 100, "son_plaka_doluluk_mean": x.last_fill.mean(),
                         "sure_s_mean": x.runtime_s.mean()})
        M = _eslesik(r, labels)
        mevcut = list(M.columns)
        satirlar = []
        for a, b in itertools.combinations(mevcut, 2):
            stat, p = wilcoxon(M[a].values, M[b].values)
            e = a12(M[a].values, M[b].values)
            satirlar.append({"instance": inst, "A": a, "B": b, "wilcoxon_W": stat, "p": p, "A12(A<B)": e,
                             "etki": a12_magnitude(e)})
        if satirlar:
            ph = holm([t["p"] for t in satirlar])
            for t, q in zip(satirlar, ph):
                t["p_holm"] = q
                t["sonuc"] = ("fark yok (p_holm>=0.05)" if q >= 0.05 else
                              (f"{t['A']} daha iyi" if t["A12(A<B)"] > 0.5 else f"{t['B']} daha iyi"))
            testler += satirlar
        if len(mevcut) >= 3:
            chi2, p = friedman(M.values)
            R = ranks_min(M.values).mean(axis=0)
            fr.append({"instance": inst, "friedman_chi2": chi2, "p": p, "bloklar": len(M),
                       **{f"sira_{l}": v for l, v in zip(mevcut, R)}})
    return pd.DataFrame(ozet), pd.DataFrame(testler), pd.DataFrame(fr)


def across_instances(runs: pd.DataFrame, labels: list[str]) -> tuple[pd.DataFrame, dict] | None:
    """Örnekler üzerinden Friedman (bloklar = örnekler, değer = 30 koşunun ortalama f'si), ortalama sıralar ve
    en iyi sıradaki algoritmaya (kontrol) karşı Holm düzeltmeli post-hoc (Demšar 2006)."""
    T = runs.pivot_table(index="instance", columns="label", values="best_f", aggfunc="mean")
    T = T[[l for l in labels if l in T.columns]].dropna()
    if T.shape[0] < 2 or T.shape[1] < 3:
        return None
    chi2, p = friedman(T.values)
    R = ranks_min(T.values).mean(axis=0)
    c = int(np.argmin(R))
    z, pz, ph = posthoc_vs_control(R, T.shape[0], c)
    tablo = pd.DataFrame({"algo": T.columns, "ortalama_sira": R, "z": z, "p": pz, "p_holm": ph})
    tablo["sonuc"] = ["kontrol" if i == c else ("kontrolden kötü" if q < 0.05 else "fark yok (p_holm>=0.05)")
                      for i, q in enumerate(ph)]
    return tablo.sort_values("ortalama_sira"), {"chi2": chi2, "p": p, "ornek": T.shape[0], "kontrol": T.columns[c]}


def _md(df: pd.DataFrame, fmt: str = "{:.4g}") -> str:
    kol = list(df.columns)
    satirlar = ["| " + " | ".join(kol) + " |", "|" + "---|" * len(kol)]
    for _, s in df.iterrows():
        satirlar.append("| " + " | ".join(fmt.format(v) if isinstance(v, float) else str(v) for v in s) + " |")
    return "\n".join(satirlar)


def analyze(out: Path) -> None:
    out = Path(out)
    runs = pd.read_csv(out / "runs.csv")
    conv = pd.read_csv(out / "convergence.csv.gz")
    labels = list(dict.fromkeys(runs.label))
    ozet, testler, fr = summary_tables(runs, labels)
    (out / "tables").mkdir(exist_ok=True)
    ozet.to_csv(out / "tables" / "ozet.csv", index=False)
    testler.to_csv(out / "tables" / "testler.csv", index=False)
    if len(fr):
        fr.to_csv(out / "tables" / "friedman_ornek.csv", index=False)
    genel = across_instances(runs, labels)
    if genel:
        genel[0].to_csv(out / "tables" / "siralar_ornekler_uzerinden.csv", index=False)
    for inst in dict.fromkeys(runs.instance):
        plot_convergence(conv, inst, labels, out, float(runs[runs.instance == inst].heuristic_f.iloc[0]))
        plot_box(runs, inst, labels, out)
    if (out / "diversity.csv.gz").exists():
        div = pd.read_csv(out / "diversity.csv.gz")
        for inst in dict.fromkeys(div.instance):
            plot_diversity(div, inst, out)
    goster = ozet[["instance", "algo", "f_mean", "f_std", "f_median", "f_best", "f_worst", "N_mean", "N_best",
                   "N_worst", "LB", "sezgisel_f", "sezgisel_N", "son_plaka_doluluk_mean", "sure_s_mean"]]
    if "makespan_h" in runs.columns:  # E8: amaç ağırlıklı süre, N = plaka sayısı P
        aciklama = ("f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka "
                    "sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).")
    else:
        aciklama = ("f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, "
                    "sezgisel = alan azalan sıra + BLF (1 çözüm, referans).")
    md = [f"# {out.name} — özet", "", aciklama, "",
          _md(goster), "", "## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12", "",
          "p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.", "",
          _md(testler) if len(testler) else "(tek algoritma)", ""]
    if len(fr):
        md += ["## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)", "", _md(fr), ""]
    if genel:
        t, g = genel
        md += ["## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)", "",
               f"χ² = {g['chi2']:.3f}, p = {g['p']:.3g}, {g['ornek']} örnek; kontrol = en iyi ortalama sıra ({g['kontrol']}).", "",
               _md(t), ""]
    (out / "OZET.md").write_text("\n".join(md), encoding="utf-8")
    print((out / "OZET.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    analyze(Path(sys.argv[1]))
