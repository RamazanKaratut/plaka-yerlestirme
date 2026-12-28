"""Makale şekilleri: results/ altındaki koşulardan sütun genişliğinde, baskıda okunur PDF'ler (report/sekiller/);
aynı şekillerin PNG'si README için docs/sekiller/ altına yazılır.

Kullanım:  python -m tools.rapor_sekilleri

``experiments.analyze`` örnek başına inceleme grafikleri çizer; buradakiler makaleye özeldir (IEEE sütunu 3,5 inç,
çift sütun 7,1 inç, yazı 7 punto). Seriler renk + çizgi biçimi + ad ile ayrılır: siyah-beyaz çıktıda da okunur.
Yerleşim şekilleri ham koşu dosyalarındaki en iyi kromozomdan yeniden çözülür (raw/ yalnız koşan bilgisayarda vardır;
yoksa o şekil atlanır, repodaki PDF kalır).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import PathPatch, Rectangle  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402
from matplotlib.ticker import FuncFormatter, NullFormatter  # noqa: E402

from experiments.analyze import IZGARA, METIN, METIN2, SABIT_RENK  # noqa: E402

KOK = Path(__file__).resolve().parents[1]
R = KOK / "results"
SEK = KOK / "report" / "sekiller"
PNG = KOK / "docs" / "sekiller"
CIFT, TEK = 7.1, 3.45
STIL = {"RS": ":", "HC": (0, (5, 1.5)), "SA": "-.", "GA": "-", "GA-T": "-", "BRKGA": (0, (3, 1, 1, 1, 1, 1)),
        "GA-k2": ":", "GA-k4": "--", "GA-k8": "-", "GA-siparis": "--"}
ORNEK = {"S-R-n100-buyuk": "n100-büyük", "S-R-n200-buyuk": "n200-büyük", "S-R-n200-karisik": "n200-karışık",
         "S-R-n100-karisik": "n100-karışık", "S-R-n200-kucuk": "n200-küçük"}

plt.rcParams.update({"font.size": 7, "axes.titlesize": 7.5, "axes.labelsize": 7, "xtick.labelsize": 6.5,
                     "ytick.labelsize": 6.5, "legend.fontsize": 6.5, "pdf.fonttype": 42, "font.family": "DejaVu Sans"})


def tr(x: float, b: int) -> str:
    return f"{x:.{b}f}".replace(".", ",")


def stil(ax) -> None:
    ax.grid(True, color=IZGARA, linewidth=0.5)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(METIN2); ax.spines[s].set_linewidth(0.6)
    ax.tick_params(colors=METIN2, width=0.6, length=2.5)
    ax.xaxis.label.set_color(METIN); ax.yaxis.label.set_color(METIN)


def bin_fe(ax) -> None:
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v / 1000:g}"))
    ax.set_xticks(range(0, 20001, 5000))
    ax.set_xlabel("FE (bin)")


def log_y(ax, degerler: list[float], b: int = 2) -> None:
    ax.set_yscale("log")
    ax.set_yticks(degerler)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: tr(v, b)))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.minorticks_off()


def bant(ax, g, ad: str, renk: str, kalin: float = 1.4, golge: bool = True) -> None:
    m, q1, q3 = g.mean(), g.quantile(0.25), g.quantile(0.75)
    if golge:
        ax.fill_between(m.index, q1.values, q3.values, color=renk, alpha=0.15, linewidth=0)
    ax.plot(m.index, m.values, color=renk, linewidth=kalin, linestyle=STIL.get(ad, "-"), label=ad)


def kaydet(fig, ad: str) -> None:
    SEK.mkdir(parents=True, exist_ok=True)
    fig.savefig(SEK / f"{ad}.pdf", bbox_inches="tight", pad_inches=0.02, metadata={"CreationDate": None})
    PNG.mkdir(parents=True, exist_ok=True)
    fig.savefig(PNG / f"{ad}.png", bbox_inches="tight", pad_inches=0.04, dpi=170)      # README'de gösterilir
    plt.close(fig)
    print("şekil:", ad)


def e1_yakinsama() -> None:
    """Üç örnekte f − LB, log y, x = FE; ortalama + çeyrekler arası bant; kesik gri çizgi sezgisel."""
    c = pd.read_csv(R / "e1/convergence.csv.gz")
    runs = pd.read_csv(R / "e1/runs.csv")
    # n100-karışıkta eksen 0,36'da kesilir: ilk ~200 FE'deki düşüş (f − LB > 1) sonraki farkları görünmez yapıyordu
    paneller = [("S-R-n100-karisik", [0.29, 0.30, 0.31, 0.32, 0.33, 0.34], (0.288, 0.345)),
                ("S-R-n200-buyuk", [2.5, 3, 3.5, 4, 5, 6], None), ("S-R-n200-kucuk", [0.4, 0.6, 0.8, 1.0, 1.5], None)]
    fig, axs = plt.subplots(1, 3, figsize=(CIFT, 2.15))
    for ax, (inst, ty, sinir) in zip(axs, paneller):
        d = c[c.instance == inst]
        for l in ["RS", "HC", "SA", "BRKGA", "GA", "GA-T"]:
            x = d[d.label == l]
            bant(ax, (x.best_f - x.lower_bound).groupby(x.fes), l, SABIT_RENK[l])
        h = runs[runs.instance == inst].iloc[0]
        ax.axhline(h.heuristic_f - h.lower_bound, color=METIN2, linewidth=0.8, linestyle=(0, (1, 1)), label="sezgisel")
        log_y(ax, ty, 2 if max(ty) < 2 else 1)
        if sinir:
            ax.set_ylim(*sinir)
        ax.set_title(ORNEK[inst], loc="left", color=METIN)
        stil(ax); bin_fe(ax)
    axs[0].set_ylabel("$f-$LB (log)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=7, frameon=False, bbox_to_anchor=(0.5, 1.07), handlelength=2.6)
    fig.tight_layout(w_pad=1.0)
    kaydet(fig, "e1_yakinsama")


def e1_kutu() -> None:
    """Son f'nin 30 koşudaki dağılımı; her nokta bir koşu."""
    r = pd.read_csv(R / "e1/runs.csv")
    alg = ["RS", "HC", "SA", "GA", "GA-T", "BRKGA"]
    fig, axs = plt.subplots(1, 4, figsize=(CIFT, 1.95))
    rng = np.random.default_rng(0)
    for ax, inst in zip(axs, ["S-R-n100-karisik", "S-R-n100-buyuk", "S-R-n200-buyuk", "S-R-n200-kucuk"]):
        x = r[r.instance == inst]
        veri = [x[x.label == a].best_f.values for a in alg]
        bp = ax.boxplot(veri, widths=0.55, patch_artist=True, showfliers=False,
                        medianprops={"color": METIN, "linewidth": 1.1}, boxprops={"linewidth": 0.6},
                        whiskerprops={"color": METIN2, "linewidth": 0.6}, capprops={"color": METIN2, "linewidth": 0.6})
        for p, a in zip(bp["boxes"], alg):
            p.set_facecolor(SABIT_RENK[a]); p.set_alpha(0.35); p.set_edgecolor(SABIT_RENK[a])
        for k, (v, a) in enumerate(zip(veri, alg), 1):
            ax.scatter(k + rng.uniform(-0.16, 0.16, v.size), v, s=4, color=SABIT_RENK[a], linewidth=0, zorder=3)
        ax.axhline(float(x.heuristic_f.iloc[0]), color=METIN2, linewidth=0.8, linestyle=(0, (1, 1)))
        ax.set_xticks(range(1, 7), alg, rotation=45, ha="right", rotation_mode="anchor")
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: tr(v, 2)))
        ax.set_title(ORNEK[inst], loc="left", color=METIN)
        stil(ax)
    axs[0].set_ylabel("son en iyi $f$")
    fig.tight_layout(w_pad=0.6)
    kaydet(fig, "e1_kutu")


def e4() -> None:
    """Seçim baskısı: yakınsama, genotip ve fenotip çeşitliliği yan yana (n100-büyük)."""
    inst = "S-R-n100-buyuk"
    c = pd.read_csv(R / "e4_secim_baskisi/convergence.csv.gz"); c = c[c.instance == inst]
    d = pd.read_csv(R / "e4_secim_baskisi/diversity.csv.gz"); d = d[d.instance == inst]
    fig, axs = plt.subplots(1, 3, figsize=(CIFT, 1.95))
    for l in ["GA-k2", "GA-k4", "GA-k8"]:
        x, y = c[c.label == l], d[d.label == l]
        bant(axs[0], (x.best_f - x.lower_bound).groupby(x.fes), l, SABIT_RENK[l])
        bant(axs[1], y.groupby("fes").div_perm, l, SABIT_RENK[l])
        bant(axs[2], y.groupby("fes").fen_benzersiz, l, SABIT_RENK[l])
    log_y(axs[0], [2.5, 3, 3.5, 4], 1)
    for ax, b, a in zip(axs, ["(a) yakınsama", "(b) genotip çeşitliliği", "(c) fenotip çeşitliliği"],
                        ["$f-$LB (log)", "ort. ikili Hamming", "farklı yerleşim oranı"]):
        ax.set_title(b, loc="left", color=METIN); ax.set_ylabel(a)
        stil(ax); bin_fe(ax)
    axs[1].set_ylim(0, 1.05)
    for ax, k in ((axs[1], 1), (axs[2], 2)):
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _, k=k: tr(v, k)))
    h = axs[0].get_legend_handles_labels()[0]
    fig.legend(h, ["$k=2$", "$k=4$", "$k=8$"], loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.07),
               handlelength=2.6)
    fig.tight_layout(w_pad=1.0)
    kaydet(fig, "e4_secim")


def _en_iyi(klasor: Path) -> dict | None:
    f = [json.loads(p.read_text(encoding="utf-8")) for p in klasor.glob("seed_*.json")]
    return min(f, key=lambda r: (r["best_f"], r["seed_index"])) if f else None


def _cokgen_yama(geo) -> PathPatch:
    kos, kod = [], []
    for g in getattr(geo, "geoms", [geo]):
        for halka in [g.exterior, *g.interiors]:
            p = np.asarray(halka.coords)
            kos.append(p); kod += [MPath.MOVETO] + [MPath.LINETO] * (len(p) - 2) + [MPath.CLOSEPOLY]
    return PathPatch(MPath(np.concatenate(kos), kod), facecolor="#257de0", alpha=0.55, edgecolor="#174f8f", linewidth=0.3)


def r3_yerlesim() -> None:
    """R3'ün iki seviyede en iyi GA yerleşimi: üst satır dikdörtgen (6 plaka), alt satır gerçek ayak izi (5)."""
    from problem.decoder_poly import PolyDecoder, part_geometry
    from problem.decoder_rect import RectDecoder
    from problem.instance import load_instance
    satirlar = []
    for ad, sinif in (("e9_rect", RectDecoder), ("e9_poly", PolyDecoder)):
        k = _en_iyi(R / ad / "raw/R3-acacak/GA")
        if k is None:
            print("ham koşu yok, atlandı:", ad); return
        inst = load_instance(KOK / "instances/real/R3-acacak.json", plate="CC2")
        dec = sinif(inst)
        lay = dec.decode(np.array(k["best_perm"], np.int32), np.array(k["best_rot"], np.int8))
        if abs(lay.objective - k["best_f"]) > 1e-9:
            raise RuntimeError(f"{ad}: yeniden çözülen f {lay.objective} ≠ kayıtlı {k['best_f']}")
        satirlar.append((dec, lay, inst))
    sut = max(l.n_plates for _, l, _ in satirlar)
    fig, axs = plt.subplots(2, sut, figsize=(CIFT, 2.62))
    for (dec, lay, inst), sira, ad in zip(satirlar, axs, ("dikdörtgen", "gerçek ayak izi")):
        geo = dec.geometries(lay) if hasattr(dec, "geometries") else None
        alan = np.array([part_geometry(q).area for q in inst.polys])      # iki seviyede de gerçek ayak izi alanı
        for p, ax in enumerate(sira):
            ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
            if p >= lay.n_plates:
                ax.axis("off"); continue
            W, D = inst.plate.width, inst.plate.depth
            ax.set_xlim(0, W); ax.set_ylim(0, D)
            for s in ax.spines.values():
                s.set_color(METIN2); s.set_linewidth(0.6)
            for x0, y0, x1, y1 in inst.plate.forbidden:
                ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor="#bdbdbd", linewidth=0))
            for i in np.flatnonzero(lay.plate == p):
                ax.add_patch(_cokgen_yama(geo[i]) if geo else
                             Rectangle((lay.x[i], lay.y[i]), lay.w[i], lay.d[i], facecolor="#257de0", alpha=0.55,
                                       edgecolor="#174f8f", linewidth=0.3))
            ax.set_title(f"{p + 1}: %{tr(100 * alan[lay.plate == p].sum() / inst.capacity, 0)}", fontsize=6.5, color=METIN, pad=2)
        sira[0].set_ylabel(ad, fontsize=7, color=METIN)
    fig.subplots_adjust(wspace=0.06, hspace=0.16)
    kaydet(fig, "r3_yerlesim")


def e8_yakinsama() -> None:
    c = pd.read_csv(R / "e8_rect_v2/convergence.csv.gz"); c = c[c.instance == "R4-karisik-siparis"]
    r = pd.read_csv(R / "e8_rect_v2/runs.csv"); r = r[r.instance == "R4-karisik-siparis"]
    fig, ax = plt.subplots(figsize=(TEK, 2.15))
    for l in ["RS", "GA-siparis", "SA", "GA", "BRKGA"]:
        x = c[c.label == l]
        bant(ax, x.best_f.groupby(x.fes), l, SABIT_RENK.get(l, "#008a17"))
    ax.axhline(float(r[r.label == "GA"].heuristic_f.iloc[0]), color=METIN2, linewidth=0.8, linestyle=(0, (1, 1)),
               label="LPT+renk")
    log_y(ax, [110, 120, 140, 170, 210], 0)
    ax.set_ylabel("$f$ (saat, log)")
    stil(ax); bin_fe(ax)
    h, l = ax.get_legend_handles_labels()
    ax.legend(h, ["siparişe göre (GA)" if a == "GA-siparis" else a for a in l], frameon=False, ncol=2, loc="upper right",
              handlelength=2.6)
    kaydet(fig, "e8_yakinsama_R4")


def e8_cizelge() -> None:
    """R4'ün en iyi GA çözümü: üç yazıcıda plakaların zaman çizelgesi, siparişe göre ve renge göre."""
    satir = []
    for lab, ad in (("GA-siparis", "siparişe göre"), ("GA", "renge göre")):
        k = _en_iyi(R / "e8_rect_v2/raw/R4-karisik-siparis" / lab)
        if k is None:
            print("ham koşu yok, atlandı:", lab); return
        satir.append((ad, k))
    if "sure_s" not in satir[0][1]["plakalar"][0] and "sure" not in satir[0][1]["plakalar"][0]:
        raise RuntimeError(f"plaka alanları: {list(satir[0][1]['plakalar'][0])}")
    fig, axs = plt.subplots(2, 1, figsize=(TEK, 2.5), sharex=True)
    for ax, (ad, k) in zip(axs, satir):
        for y, yaz in enumerate(["CC2", "KOBRA_X", "U1"]):
            t = 0.0
            for p in (q for q in k["plakalar"] if q["yazici"] == yaz):
                hazirlik = 180.0 * len(p["takilan"]) / 3600
                s = p.get("sure_s", p.get("sure")) / 3600
                ax.barh(y, s, left=t + hazirlik, height=0.62, linewidth=0.5, edgecolor="white",
                        color="#257de0" if p["kule"] else "#9cc4ef")
                t += hazirlik + s
        ax.set_yticks(range(3), ["CC2", "Kobra X", "U1"]); ax.invert_yaxis()
        ax.set_title(f"{ad}: {k['n_plates']} plaka, {k['takma']} takma, $f$ = {tr(k['best_f'], 1)}", loc="left", color=METIN)
        stil(ax); ax.grid(False, axis="y")
    axs[1].set_xlabel("süre (saat)")
    fig.legend([Rectangle((0, 0), 1, 1, color="#257de0"), Rectangle((0, 0), 1, 1, color="#9cc4ef")],
               ["çok renkli (kuleli) plaka", "tek renkli plaka"], loc="lower center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, -0.07))
    fig.tight_layout(h_pad=0.6)
    kaydet(fig, "e8_cizelge_R4")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for f in (e1_yakinsama, e1_kutu, e4, r3_yerlesim, e8_yakinsama, e8_cizelge):
        f()


if __name__ == "__main__":
    main()
