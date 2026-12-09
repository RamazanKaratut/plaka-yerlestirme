"""Makale tabloları ve şekilleri: results/ altındaki özetlerden report/tablolar/*.tex ve report/sekiller/*.pdf üretir.

Kullanım:  python -m tools.rapor_tablolari
Elle sayı kopyalanmaz; deney yeniden koşulursa bu betik yeniden çalıştırılır. Ondalık ayırıcı virgül (Türkçe).
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import pandas as pd

KOK = Path(__file__).resolve().parents[1]
R = KOK / "results"
TAB = KOK / "report" / "tablolar"
SEK = KOK / "report" / "sekiller"

ORNEK_AD = {"S-R-n025-buyuk": "n25-büyük", "S-R-n025-karisik": "n25-karışık", "S-R-n050-buyuk": "n50-büyük",
            "S-R-n050-karisik": "n50-karışık", "S-R-n100-buyuk": "n100-büyük", "S-R-n100-karisik": "n100-karışık",
            "S-R-n100-kucuk": "n100-küçük", "S-R-n200-buyuk": "n200-büyük", "S-R-n200-karisik": "n200-karışık",
            "S-R-n200-kucuk": "n200-küçük"}
GERCEK_AD = {"R1-cakmaklik": "R1 çakmaklık", "R2-anahtarlik": "R2 anahtarlık", "R3-acacak": "R3 açacak",
             "R4-karisik-siparis": "R4 karışık sipariş", "R5-buyuk-kafa": "R5 büyük kafa"}


def say(x, b: int = 2) -> str:
    """Türkçe ondalık: 12,34 (LaTeX'te virgül boşluksuz kalsın diye {,})."""
    if pd.isna(x):
        return "--"
    s = f"{x:.{b}f}"
    return s.replace(".", "{,}")


def tablo(ad: str, baslik: str, etiket: str, sutun: str, satirlar: list[str], basliklar: str,
          yildiz: bool = False, dipnot: str = "") -> None:
    ortam = "table*" if yildiz else "table"
    govde = "\n".join(satirlar)
    dn = f"\n\\par\\smallskip\\footnotesize {dipnot}" if dipnot else ""
    tex = (f"% Otomatik: python -m tools.rapor_tablolari — elle düzenlemeyin\n"
           f"\\begin{{{ortam}}}[!t]\n\\centering\n\\caption{{{baslik}}}\n\\label{{{etiket}}}\n"
           f"\\footnotesize\\setlength{{\\tabcolsep}}{{4pt}}\n\\begin{{tabular}}{{{sutun}}}\n\\toprule\n{basliklar} \\\\\n"
           f"\\midrule\n{govde}\n\\bottomrule\n\\end{{tabular}}{dn}\n\\end{{{ortam}}}\n")
    (TAB / f"{ad}.tex").write_text(tex, encoding="utf-8")


def e1() -> None:
    o = pd.read_csv(R / "e1/tables/ozet.csv")
    fr = pd.read_csv(R / "e1/tables/friedman_ornek.csv").set_index("instance")
    alg = ["RS", "HC", "SA", "GA", "GA-T", "BRKGA"]
    satir = []
    for inst in ORNEK_AD:
        d = o[o.instance == inst].set_index("algo")
        en_iyi = min(d.loc[a, "f_mean"] for a in alg)
        hucre = []
        for a in alg:
            s = f"{say(d.loc[a, 'f_mean'], 3)}"
            hucre.append(f"\\textbf{{{s}}}" if abs(d.loc[a, "f_mean"] - en_iyi) < 1e-9 else s)
        lb, hz = int(d["LB"].iloc[0]), int(d["sezgisel_N"].iloc[0])
        satir.append(f"{ORNEK_AD[inst]} & {lb} & {hz} & " + " & ".join(hucre) + " \\\\")
    sr = pd.read_csv(R / "e1/tables/siralar_ornekler_uzerinden.csv").set_index("algo")
    satir.append("\\midrule")
    satir.append("Ort. sıra & & & " + " & ".join(say(sr.loc[a, "ortalama_sira"], 2) for a in alg) + " \\\\")
    satir.append("$p_{\\text{Holm}}$ & & & " + " & ".join(
        "kontrol" if pd.isna(sr.loc[a, "p_holm"]) else say(sr.loc[a, "p_holm"], 3) for a in alg) + " \\\\")
    tablo("e1", "E1: sentetik örneklerde ortalama amaç değeri $f$ (30 koşu, 20\\,000 FE, CC2). "
          "LB alt sınır, Sz.\\ alan-azalan BLF sezgiselinin plaka sayısı. Kalın: örnekteki en iyi ortalama.",
          "tab:e1", "lrr rrrrrr", satir,
          "Örnek & LB & Sz. & RS & HC & SA & GA & GA-T & BRKGA", yildiz=True,
          dipnot="Alt satırlar: örnekler üzerinden Friedman ortalama sırası ve kontrole (GA-T) karşı Holm düzeltmeli "
                 "$p$. n25-karışık örneğinde bütün yöntemler aynı çözümü bulur.")


def e7() -> None:
    d = pd.read_csv(R / "e7_karsilastirma/plaka_sayisi.csv", header=[0, 1, 2], index_col=0)
    satir = []
    for yaz in ["CC2", "Kobra X", "U1"]:
        hucre = []
        for alg in ["GA", "SA"]:
            a = d[(yaz, "kulesiz", alg)].sum(); b = d[(yaz, "kuleli", alg)].sum()
            hucre += [say(a, 1), say(b, 1), f"+{say(b - a, 1)}"]
        satir.append(f"{yaz} & " + " & ".join(hucre) + " \\\\")
    tablo("e7", "E7: 10 sentetik örnekte toplam ortalama plaka sayısı; renk değişimi kulesinin maliyeti.",
          "tab:e7", "l rrr rrr", satir,
          "& \\multicolumn{3}{c}{GA} & \\multicolumn{3}{c}{SA} \\\\\n\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}\n"
          "Yazıcı & kulesiz & kuleli & fark & kulesiz & kuleli & fark")


def e9() -> None:
    d = pd.read_csv(R / "e9_karsilastirma/plaka_sayisi.csv")
    satir = []
    for inst, ad in GERCEK_AD.items():
        x = d[d.instance == inst].set_index(["seviye", "label"])["mean"]
        satir.append(f"{ad} & {say(x[('dikdortgen', 'GA')], 1)} & {say(x[('dikdortgen', 'SA')], 1)} & "
                     f"{say(x[('cokgen', 'GA')], 1)} & {say(x[('cokgen', 'SA')], 1)} \\\\")
    tablo("e9", "E9: gerçek setlerde ortalama plaka sayısı, sınırlayıcı dikdörtgen (seviye 1) ve gerçek ayak izi "
          "(seviye 2); CC2, 30 koşu.", "tab:e9", "l rr rr", satir,
          "& \\multicolumn{2}{c}{Dikdörtgen} & \\multicolumn{2}{c}{Çokgen} \\\\\n"
          "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\nÖrnek & GA & SA & GA & SA")


def e8() -> None:
    d = pd.read_csv(R / "e8_karsilastirma_v2/ozet_rect.csv")
    yon = [("GA", "GA"), ("BRKGA", "BRKGA"), ("SA", "SA"), ("RS", "RS"), ("sezgisel (LPT+renk)", "LPT+renk"),
           ("GA-siparis", "Siparişe göre"), ("GA-tek-U1", "Yalnız U1")]
    satir = []
    for inst in ["R1", "R2", "R3", "R4", "R5"]:
        x = d[d.instance == inst].set_index("label")
        en_iyi = min(x.loc[k, "f"] for k, _ in yon)
        hucre = []
        for k, _ in yon:
            s = say(x.loc[k, "f"], 1)
            hucre.append(f"\\textbf{{{s}}}" if abs(x.loc[k, "f"] - en_iyi) < 1e-9 else s)
        satir.append(f"{inst} & " + " & ".join(hucre) + f" & {say(x.loc['GA', 'P'], 1)} & "
                     f"{say(x.loc['GA-siparis', 'P'], 1)} \\\\")
    tablo("e8", "E8: çok yazıcılı atama, ortalama $f = M + 0{,}5Y + 0{,}25P$ (saat; 30 koşu, 20\\,000 FE, seviye 1). "
          "Son iki sütun: renge göre (GA) ve siparişe göre gruplamada ortalama plaka sayısı.", "tab:e8",
          "l rrrrrrr rr", satir,
          "Örnek & " + " & ".join(a for _, a in yon) + " & $P_{\\text{renk}}$ & $P_{\\text{sip.}}$", yildiz=True,
          dipnot="Siparişe göre ve Yalnız U1 aynı GA ve bütçeyle optimize edilir; fark yalnız gruplama/atama "
                 "kuralındadır. LPT+renk tek çözümdür.")


def dogrulama() -> None:
    md = (R / "e8_rect_v2_dogrulama/OZET.md").read_text(encoding="utf-8")
    satir = []
    for l in md.splitlines():
        h = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(h) == 9 and h[0] in ("CC2", "KOBRA_X", "U1"):
            yaz = {"KOBRA_X": "Kobra X"}.get(h[0], h[0])
            parca = re.match(r"(\d+)", h[2]).group(1)
            satir.append(f"{yaz} & {h[1]} & {parca} & {h[4]} & {h[5].replace('.', '{,}')} & "
                         f"{h[6].replace('.', '{,}')} & {h[7].replace('.', '{,}')} & {h[8].replace(' / ', '/')} \\\\")
    tablo("dogrulama", "Süre modelinin doğrulanması: R4 en iyi GA çözümünün 8 plakası dilimleyicide dilimlendi. "
          "Süreler saat; Değişim: renk değişimi sayısı, model/G-code.",
          "tab:dogrulama", "l l r r rr r r", satir,
          "Yazıcı & Kule & Parça & Renk & Model & Slicer & Hata\\% & Değişim")


def e8b() -> None:
    d = pd.read_csv(R / "e8b_rect/bekleme_ozet.csv")
    satir = []
    for inst in ["R1", "R2", "R3", "R4", "R5"]:
        x = d[d.instance == inst].set_index("label")
        for lab, ad in [("GA-E8", "E8 ($w_B{=}0$)"), ("GA", "Bekleme cezalı"), ("GA-FIFO", "FIFO")]:
            r = x.loc[lab]
            satir.append(f"{inst if lab == 'GA-E8' else ''} & {ad} & {say(r.f_ortak, 1)} & {say(r.B, 0)} & "
                         f"{say(r.F_max_gun, 1)} & {say(r['F>5g'], 1)} & {say(r.Y, 1)} & {say(r.P, 1)} & {say(r.M_sa, 1)} \\\\")
        if inst != "R5":
            satir.append("\\addlinespace")
    tablo("e8b", "Sipariş bekleme: ortak amaç $f + 0{,}05B$, $B=\\sum_s (F_s/24)^2$ (gün$^2$), en uzun akış "
          "süresi $F_{\\max}$ (gün), 5 günü geçen sipariş sayısı; 30 koşu ortalaması.", "tab:e8b",
          "ll rrrrrrr", satir,
          "Örnek & Yöntem & $f_{\\text{ortak}}$ & $B$ & $F_{\\max}$ & $F{>}5$g & $Y$ & $P$ & $M$ (sa)", yildiz=True)


def duyarlilik() -> None:
    p = R / "e8b_duyarlilik/duyarlilik.csv"
    if not p.exists():
        print("duyarlılık sonucu yok, tablo atlandı")
        return
    t = pd.read_csv(p)
    olcu = [("B", "$B$"), ("F_max", "$F_{\\max}$"), ("F>5g", "$F{>}5$g"), ("Y", "$Y$"), ("P", "$P$"), ("M_sa", "$M$")]
    satir = []
    for k in t.kosul.unique():
        x = t[t.kosul == k].set_index("olcu")
        hucre = []
        for o, _ in olcu:
            v = x.loc[o, "degisim_yuzde"]; s = ("+" if v > 0 else "") + say(v, 1)
            hucre.append(s + ("" if x.loc[o, "p_holm"] < 0.05 else "$^{\\dagger}$"))
        satir.append(k.replace("w_B", "$w_B$").replace("0,", "0{,}") + " & " + " & ".join(hucre) + " \\\\")
    tablo("duyarlilik", "Bekleme cezasının duyarlılığı (R4, 30 koşu): bekleme cezalı GA'nın E8'e göre değişimi (\\%).",
          "tab:duyarlilik", "l rrrrrr", satir, "Koşul & " + " & ".join(a for _, a in olcu),
          dipnot="$^{\\dagger}$ Holm düzeltmeli eşli Wilcoxon ile anlamlı değil ($p \\geq 0{,}05$).")


def sekiller() -> None:
    for kaynak, hedef in [("e1/figures/yakinsama_S-R-n200-buyuk.pdf", "e1_yakinsama_n200.pdf"),
                          ("e1/figures/cesitlilik_S-R-n200-buyuk.pdf", "e1_cesitlilik_n200.pdf"),
                          ("e8_rect_v2/figures/yakinsama_R4-karisik-siparis.pdf", "e8_yakinsama_R4.pdf"),
                          ("e8b_rect/figures/kutu_R4-karisik-siparis.pdf", "e8b_kutu_R4.pdf")]:
        k = R / kaynak
        if k.exists():
            shutil.copy(k, SEK / hedef)
        else:
            print("şekil yok:", kaynak)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    TAB.mkdir(parents=True, exist_ok=True); SEK.mkdir(parents=True, exist_ok=True)
    for f in (e1, e7, e9, e8, dogrulama, e8b, duyarlilik, sekiller):
        f()
    print("tablolar:", sorted(p.name for p in TAB.glob("*.tex")))


if __name__ == "__main__":
    main()
