"""Makale tabloları: results/ altındaki özetlerden report/tablolar/*.tex üretir (şekiller: tools.rapor_sekilleri).

Kullanım:  python -m tools.rapor_tablolari
Elle sayı kopyalanmaz; deney yeniden koşulursa bu betik yeniden çalıştırılır. Ondalık ayırıcı virgül (Türkçe).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

KOK = Path(__file__).resolve().parents[1]
R = KOK / "results"
TAB = KOK / "report" / "tablolar"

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
        "kontrol" if pd.isna(sr.loc[a, "p_holm"]) else "$<0{,}001$" if sr.loc[a, "p_holm"] < 0.001
        else say(sr.loc[a, "p_holm"], 3) for a in alg) + " \\\\")
    tablo("e1", "E1: sentetik örneklerde ortalama amaç değeri $f$ (30 koşu, 20\\,000 FE, CC2). "
          "LB alt sınır, Sz.\\ alan-azalan BLF sezgiselinin plaka sayısı. Kalın: örnekteki en iyi ortalama.",
          "tab:e1", "lrr rrrrrr", satir,
          "Örnek & LB & Sz. & RS & HC & SA & GA & GA-T & BRKGA", yildiz=True,
          dipnot="Alt satırlar: örnekler üzerinden Friedman ortalama sırası ve kontrole (GA-T) karşı Holm düzeltmeli "
                 "$p$. n25-karışık örneğinde bütün yöntemler aynı çözümü bulur.")


def deneyler() -> None:
    """Deney özeti; koşu sayıları runs.csv'lerden sayılır."""
    liste = [("Ayar", "Parametre seçimi", ["ayar"]), ("E1", "Hangi algoritma daha iyi?", ["e1"]),
             ("E4", "Seçim baskısı ve çeşitlilik", ["e4_secim_baskisi"]), ("Bütçe", "100\\,000 FE eğilimi", ["uzun_n200"]),
             ("E7", "Yazıcı ve renk kulesi etkisi", ["e7a_u1", "e7a_kobra_x", "e7b_cc2_kule", "e7b_kobra_x_kule",
                                                     "e7b_u1_kule"]),
             ("E9", "Gerçek setler, gerçek ayak izi", ["e9_rect", "e9_poly"]),
             ("E8", "Renge göre gruplama, çok yazıcı", ["e8_rect_v2", "e8_poly_v2"]),
             ("E8-D", "E8 duyarlılığı", ["e8_duyarlilik", "e8_palet", "e8_gat"]),
             ("E8b", "Sipariş bekleme ve duyarlılığı", ["e8b_rect", "e8b_duyarlilik"])]
    satir, top = [], 0
    for ad, soru, kl in liste:
        d = [pd.read_csv(R / k / "runs.csv") for k in kl]
        n = sum(len(x) for x in d); top += n
        inst = len({i for x in d for i in x.instance})
        satir.append(f"{ad} & {soru} & {inst} & {d[0].seed.nunique()} & {n} \\\\")
    satir += ["\\midrule", f"Toplam & & & & {top} \\\\"]
    tablo("deneyler", "Deneylerin özeti.", "tab:deneyler", "ll rrr", satir, "Deney & Soru & Örnek & Tohum & Koşu")


def e1_ayrinti() -> None:
    """Ek tablo: örnek × algoritma, ortalama ± std, medyan, en iyi, en kötü, plaka sayısı."""
    o = pd.read_csv(R / "e1/tables/ozet.csv")
    satir = []
    for no, inst in enumerate(ORNEK_AD):
        d = o[o.instance == inst].set_index("algo")
        alg = ["RS", "HC", "SA", "GA", "GA-T", "BRKGA"]
        if d.loc[alg, "f_worst"].max() - d.loc[alg, "f_best"].min() < 1e-9:
            gruplar = [("hepsi", alg[0])]                       # bütün koşular aynı değer: tek satır
        else:
            gruplar = [(a, a) for a in alg]
        if no:
            satir.append("\\addlinespace[2pt]")
        for k, (ad, a) in enumerate(gruplar):
            r = d.loc[a]
            std = 0.0 if ad == "hepsi" else r.f_std
            satir.append(f"{ORNEK_AD[inst] if k == 0 else ''} & {ad} & {say(r.f_mean, 3)} $\\pm$ {say(std, 3)} & "
                         f"{say(r.f_median, 3)} & {say(r.f_best, 3)} & {say(r.f_worst, 3)} & {say(r.N_mean, 2)} & "
                         f"{int(r.N_best)}--{int(r.N_worst)} & {say(r.sure_s_mean, 0)} \\\\")
    tablo("e1_ayrinti", "E1 ayrıntısı: 30 koşunun son $f$ değerleri, plaka sayısı $N$ ve koşu başına ortalama süre.",
          "tab:e1ayrinti", "ll rrrr rrr", satir,
          "Örnek & Yöntem & ortalama $\\pm$ std & medyan & en iyi & en kötü & ort.\\ $N$ & $N$ aralığı & süre (s)",
          yildiz=True, dipnot="Süreler 15 koşu aynı anda çalışırken ölçülmüştür; yöntemler arasında yalnız kabaca "
                              "karşılaştırılabilir.")


def e1_testler() -> None:
    """GA-T'nin (kontrol) her rakibe karşı eşli testi: A12 ve anlamlılık yönü."""
    t = pd.read_csv(R / "e1/tables/testler.csv")
    rakip = ["RS", "HC", "SA", "GA", "BRKGA"]
    satir, sayac = [], {a: [0, 0, 0] for a in rakip}
    for inst, ad in ORNEK_AD.items():
        d = t[t.instance == inst]
        hucre = []
        for a in rakip:
            x = d[((d.A == a) & (d.B == "GA-T")) | ((d.A == "GA-T") & (d.B == a))].iloc[0]
            e = x["A12(A<B)"] if x.A == "GA-T" else 1 - x["A12(A<B)"]          # P(GA-T < rakip)
            if x.p_holm >= 0.05:
                isaret, j = "=", 1
            elif e > 0.5:
                isaret, j = "+", 0
            else:
                isaret, j = "-", 2
            sayac[a][j] += 1
            p = "<0{,}001" if x.p_holm < 0.001 else say(x.p_holm, 3)
            hucre.append(f"{say(e, 2)} & ${p}$ & ${isaret}$")
        satir.append(f"{ad} & " + " & ".join(hucre) + " \\\\")
    satir.append("\\midrule")
    satir.append("$+$/$=$/$-$ & " + " & ".join("\\multicolumn{3}{c}{" + "/".join(map(str, sayac[a])) + "}" for a in rakip)
                 + " \\\\")
    ust = "& " + " & ".join(f"\\multicolumn{{3}}{{c}}{{{a}}}" for a in rakip) + " \\\\\n"
    ust += "".join(f"\\cmidrule(lr){{{2 + 3 * i}-{4 + 3 * i}}}" for i in range(len(rakip))) + "\n"
    tablo("e1_testler", "E1: GA-T'nin rakiplere karşı örnek başına eşli Wilcoxon testi (30 ortak tohum).",
          "tab:e1testler", "l " + " ".join(["rrc"] * len(rakip)), satir,
          ust + "Örnek & " + " & ".join(["$A_{12}$ & $p_{\\text{Holm}}$ & "] * len(rakip)), yildiz=True,
          dipnot="$A_{12}=P(f_{\\text{GA-T}}<f_{\\text{rakip}})$; 0,5'in üstü GA-T lehinedir. $+$: GA-T anlamlı olarak "
                 "iyi, $-$: anlamlı olarak kötü, $=$: fark yok ($p_{\\text{Holm}}\\geq 0{,}05$; örnek içinde 15 çift "
                 "üzerinden Holm).")


def e4() -> None:
    o = pd.read_csv(R / "e4_secim_baskisi/tables/ozet.csv")
    fr = pd.read_csv(R / "e4_secim_baskisi/tables/friedman_ornek.csv").set_index("instance")
    dv = pd.read_csv(R / "e4_secim_baskisi/diversity.csv.gz")
    satir = []
    for inst in dict.fromkeys(o.instance):
        for k in (2, 4, 8):
            r = o[(o.instance == inst) & (o.algo == f"GA-k{k}")].iloc[0]
            d = dv[(dv.instance == inst) & (dv.label == f"GA-k{k}")]
            son = d[d.fes == d.fes.max()]
            m = f"{say(r.f_mean, 3)} $\\pm$ {say(r.f_std, 3)}"
            satir.append(f"{ORNEK_AD[inst] if k == 2 else ''} & {k} & " + (f"\\textbf{{{m}}}" if k == 8 else m)
                         + f" & {say(r.N_mean, 2)} & {say(fr.loc[inst, f'sira_GA-k{k}'], 2)} & "
                         f"{say(son.div_perm.mean(), 2)} & {say(son.fen_benzersiz.mean(), 2)} \\\\")
        satir.append("\\addlinespace[2pt]")
    tablo("e4", "E4: turnuva büyüklüğü $k$'nin etkisi (30 koşu). Son iki sütun bütçe sonundaki çeşitliliktir.",
          "tab:e4", "lr r r r rr", satir[:-1],
          "Örnek & $k$ & $f$ & $N$ & sıra & genotip & fenotip",
          dipnot="Sıra: tohumlar üzerinden Friedman ortalama sırası (her örnekte $p<10^{-8}$). Genotip: permütasyonların "
                 "ortalama ikili Hamming uzaklığı; fenotip: popülasyondaki farklı yerleşim oranı.")
    if (fr.p >= 1e-8).any():
        raise RuntimeError("e4 dipnotundaki p sınırı artık doğru değil")


def butce() -> None:
    """Bütçe eğilimi: aynı 5 tohumda 20 000 ve 100 000 FE."""
    u, k = pd.read_csv(R / "uzun_n200/runs.csv"), pd.read_csv(R / "e1/runs.csv")
    satir = []
    for inst in ["S-R-n200-kucuk", "S-R-n200-buyuk", "S-R-n200-karisik"]:
        for a in ("GA", "SA"):
            x = u[(u.instance == inst) & (u.label == a)]
            y = k[(k.instance == inst) & (k.label == a) & k.seed.isin(x.seed)]
            if len(x) != len(y):
                raise RuntimeError(f"tohumlar eşleşmiyor: {inst} {a}")
            satir.append(f"{ORNEK_AD[inst] if a == 'GA' else ''} & {a} & {say(y.best_f.mean(), 3)} & {say(y.n_plates.mean(), 1)} & "
                         f"{say(x.best_f.mean(), 3)} & {say(x.n_plates.mean(), 1)} \\\\")
    tablo("butce", f"Bütçenin etkisi: aynı {x.seed.nunique()} tohumda 20\\,000 ve 100\\,000 FE.", "tab:butce", "ll rr rr", satir,
          "& & \\multicolumn{2}{c}{20\\,000 FE} & \\multicolumn{2}{c}{100\\,000 FE} \\\\\n"
          "\\cmidrule(lr){3-4}\\cmidrule(lr){5-6}\nÖrnek & & $f$ & $N$ & $f$ & $N$")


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
    """Gerçek setler: LB, sezgisel, GA ve SA plaka sayısı ve ortalama doluluk; iki seviye."""
    o = {sv: pd.read_csv(R / f"e9_{sv}/tables/ozet.csv").set_index(["instance", "algo"]) for sv in ("rect", "poly")}
    ham = {sv: pd.read_csv(R / f"e9_{sv}/runs.csv") for sv in ("rect", "poly")}
    satir = []
    for inst, ad in GERCEK_AD.items():
        h = []
        for sv in ("rect", "poly"):
            r = ham[sv][(ham[sv].instance == inst)]
            g, s_ = o[sv].loc[(inst, "GA")], o[sv].loc[(inst, "SA")]
            x = r[r.label == "GA"]
            dol = 100 * (1 - x.empty_area_mm2 / (x.n_plates * x.capacity_mm2)).mean()
            h.append(f"{int(g.LB)} & {int(g.sezgisel_N)} & {say(g.N_mean, 0)} & {say(s_.N_mean, 0)} & {say(dol, 0)}")
            if g.N_best != g.N_worst or s_.N_best != s_.N_worst:
                raise RuntimeError(f"{inst} {sv}: plaka sayısı koşular arasında değişiyor, tabloyu ondalıklı yaz")
        satir.append(f"{ad} & {int(ham['rect'][ham['rect'].instance == inst].n.iloc[0])} & " + " & ".join(h) + " \\\\")
    tablo("e9", "E9: gerçek ürün setlerinde plaka sayısı (CC2). LB alt sınır, Sz.\\ büyükten küçüğe yerleştirme "
          "sezgiseli, \\%: GA çözümünde ortalama plaka doluluğu.", "tab:e9", "lr rrrrr rrrrr", satir,
          "& & \\multicolumn{5}{c}{Dikdörtgen (seviye 1)} & \\multicolumn{5}{c}{Gerçek ayak izi (seviye 2)} \\\\\n"
          "\\cmidrule(lr){3-7}\\cmidrule(lr){8-12}\nÖrnek & $n$ & LB & Sz. & GA & SA & \\% & LB & Sz. & GA & SA & \\%",
          yildiz=True, dipnot="GA ve SA'da 30 koşunun hepsi aynı plaka sayısını verir. Doluluk iki seviyede de gerçek ayak "
                              "izi alanıyla hesaplanır; bu yüzden plaka sayısı aynıysa doluluk da aynıdır.")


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


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    TAB.mkdir(parents=True, exist_ok=True)
    for f in (deneyler, e1, e1_ayrinti, e1_testler, e4, butce, e7, e9, e8, dogrulama, e8b, duyarlilik):
        f()
    print("tablolar:", sorted(p.name for p in TAB.glob("*.tex")))


if __name__ == "__main__":
    main()
