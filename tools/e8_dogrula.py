"""E8 adım 10: süre modelinin tam plaka dilimlemesiyle doğrulanması.

Yöntem (raporda "doğrulama"): R4'ün en iyi GA çözümü (e8_rect, en küçük f) çözülür. Her yazıcıdan bir kulesiz
(tek filament) ve bir kuleli (çok renk) plaka seçilir. Plakanın parçaları çözümleyicinin verdiği konum ve dönmeyle
(plaka koordinatı = slicer yatak koordinatı) tek bir 3MF'e dizilir ve yazıcının slicer'ında dilimlenir.

Renk: kaynak dosyaların kendi boyası parça başına ölçüm STL'lerine taşınmadığı için (sure_olc tek filament ölçer)
kuleli plakada her parça bütünüyle tek renge, parçanın ilk rengine boyanır; yuva sırası çözümleyicinin plaka
yuvalarıdır. Model tahmini aynı varsayımla hesaplanır:

    t_model = hazırlık + Σ parça süresi + değişim × renk değişim süresi,  değişim = kat dilimi modeli (boyanan renkler)

Böylece toplama varsayımı (parça süreleri plakada toplanır) ve kat dilimi kule modeli birlikte sınanır. Çözümleyicinin
gerçek renk kümeleriyle hesapladığı plaka süresi de bilgi olarak yazılır.

İşlem profili: plakada figür (FIG) çoğunluktaysa Yula-Figur, değilse Yula-Dekor (karışık plakada tahmin parçaların
kendi profilleriyle yapılmıştır; raporda belirtilir). Kobra X kulesi kule ölçümündeki konumda (y 185).

Kullanım:  python -m tools.e8_dogrula [--yazici CC2,KOBRA_X,U1]
Çıktı:     results/e8_dogrulama/dogrulama.json ve OZET.md; ara dosyalar data_local/e8_dogrulama/.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

from problem.decoder_e8 import YAZICILAR as E8_YAZICILAR, load_e8
from problem.problem_e8 import E8Problem
from problem.problem import Chromosome
from tools.kule_olc import YAZICILAR
from tools.renk_degisim_olc import KULE_ANAHTAR, KULE_EK, gcode_ozet
from tools.sure_olc import profiller

KOK = Path(__file__).resolve().parents[1]
IS = KOK / "data_local" / "e8_dogrulama"
STL = KOK / "data_local" / "sure" / "stl"
CIKTI = KOK / "results" / "e8_dogrulama"
ORNEK = "instances/real/R4-karisik-siparis.json"
KOD = ("4", "8", "0C", "1C")   # boya kodu: filament 1..4


def kosular(deney: str = "e8_rect") -> list[dict]:
    """R4 GA koşuları, en iyiden kötüye."""
    return sorted((json.loads(f.read_text(encoding="utf-8"))
                   for f in (KOK / f"results/{deney}/raw/R4-karisik-siparis/GA").glob("seed_*.json")),
                  key=lambda r: r["best_f"])


def en_iyi_cozum() -> dict:
    return kosular()[0]


def kat_dilimi(kat: np.ndarray, renk: list[set]) -> int:
    """decoder_e8.degisim_sayisi ile aynı model, verilen renk kümeleriyle."""
    sira = np.argsort(-kat, kind="stable")
    top, U = 0, set()
    for a, j in enumerate(sira):
        U |= renk[j]
        alt = kat[sira[a + 1]] if a + 1 < len(sira) else 0
        top += int(kat[j] - alt) * max(len(U) - 1, 0)
    return top


def plaka_3mf(yol: Path, parcalar: list[tuple[str, float, float, int, str]], proje_ek: dict) -> None:
    """parcalar: (parça kimliği, x, y, dönme, boya kodu). Her parça ayrı nesne (Anycubic kule çakışmasını nesne
    kutusuyla denetliyor; tek birleşik nesne bütün plakayı kaplayıp kuleyle "çakışıyordu"), üçgen başına boya
    (kule_olc.kup_3mf biçimi). Köşeler yatak koordinatında, dönüşümler birim."""
    import trimesh
    import zipfile
    from tools import kule_olc
    N = len(parcalar)
    nesneler, ana, yapi, ayar, ornek = [], [], [], [], []
    for n, (pid, x, y, r, kod) in enumerate(parcalar, 1):
        m = trimesh.load(STL / f"{pid}.stl", force="mesh")
        if r:
            m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 0, 1)))
        m.apply_translation(-m.bounds[0] + (x, y, 0))
        nesneler.append(f'<object id="{n}" type="model"><mesh><vertices>'
                        + "".join(f'<vertex x="{a:.4f}" y="{b:.4f}" z="{c:.4f}"/>' for a, b, c in m.vertices)
                        + "</vertices><triangles>"
                        + "".join(f'<triangle v1="{i}" v2="{j}" v3="{k}" paint_color="{kod}"/>' for i, j, k in m.faces)
                        + "</triangles></mesh></object>")
        ana.append(f'<object id="{N + n}" type="model"><components><component p:path="/3D/Objects/object_1.model" '
                   f'objectid="{n}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/></components></object>')
        yapi.append(f'<item objectid="{N + n}" transform="1 0 0 0 1 0 0 0 1 0 0 0" printable="1"/>')
        ayar.append(f'<object id="{N + n}"><metadata key="name" value="{pid}_{n}"/><metadata key="extruder" value="1"/>'
                    f'<part id="{n}" subtype="normal_part"><metadata key="name" value="{pid}_{n}"/>'
                    '<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/></part></object>')
        ornek.append(f'<model_instance><metadata key="object_id" value="{N + n}"/><metadata key="instance_id" '
                     f'value="0"/><metadata key="identify_id" value="{n}"/></model_instance>')
    # kup_3mf'in kabuğu (içerik türleri, ilişkiler, proje ayarı) yeniden kullanılır
    gecici = yol.with_suffix(".kabuk.3mf")
    kule_olc.kup_3mf(gecici, 10.0, 1.0, 0.0, 0.0, proje_ek)
    ns = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
          'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
    bas = f'<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" {ns}>'
    nesne = bas + '<metadata name="BambuStudio:3mfVersion">2</metadata><resources>' + "".join(nesneler) +         "</resources><build/></model>"
    model = (bas + '<metadata name="BambuStudio:3mfVersion">2</metadata><metadata name="BambuStudio:MmPaintingVersion">'
             '1</metadata><resources>' + "".join(ana) + "</resources><build>" + "".join(yapi) + "</build></model>")
    ayarlar = ('<?xml version="1.0" encoding="UTF-8"?><config>' + "".join(ayar)
               + '<plate><metadata key="plater_id" value="1"/><metadata key="plater_name" value=""/>'
               '<metadata key="locked" value="false"/>' + "".join(ornek) + "</plate><assemble></assemble></config>")
    with zipfile.ZipFile(gecici) as zi, zipfile.ZipFile(yol, "w", zipfile.ZIP_DEFLATED) as zo:
        for ad in zi.namelist():
            veri = {"3D/Objects/object_1.model": nesne, "3D/3dmodel.model": model,
                    "Metadata/model_settings.config": ayarlar}.get(ad) or zi.read(ad).decode("utf-8")
            zo.writestr(ad, veri)
    gecici.unlink()


def bos_kule_yeri(yazici: str, kutular: list[tuple[float, float, float, float]]) -> dict:
    """Kobra X kulesinin ayak izi renk sayısıyla değişiyor (4 renk x 15–45, 2 renk x 15–52; ölçüm 2026-12-08), bu
    yüzden doğrulamada kule parçalardan uzak, 45 × 85 mm'lik boş bir yere taşınır (süre konumdan pratikte bağımsız)."""
    gx, gy = 260.0, 260.0
    for y0 in np.arange(5, gy - 90, 5):
        for x0 in np.arange(5, gx - 50, 5):
            if all(x0 + 45 + 3 <= a or a2 + 3 <= x0 or y0 + 85 + 3 <= b or b2 + 3 <= y0 for a, b, a2, b2 in kutular):
                return {"wipe_tower_x": [f"{x0 + 3:g}"], "wipe_tower_y": [f"{y0 + 10:g}"]}  # kule ~x+0..37, y−8..+65
    return KULE_EK.get(yazici, {})


def dilimle(yazici: str, islem: str, d: Path, parcalar: list, kuleli: bool, kule_ek: dict | None = None) -> dict:
    Y = YAZICILAR[yazici]
    M, P, F = profiller(yazici, islem, d / "_profil")
    p = json.loads(Path(P).read_text(encoding="utf-8"))
    ek = kule_ek if kule_ek is not None else KULE_EK.get(yazici, {})
    if ek:
        p.update(ek); Path(P).write_text(json.dumps(p, indent=1), encoding="utf-8")
    for g in d.glob("*.gcode"):
        g.unlink()
    plaka_3mf(d / "plaka.3mf", parcalar, {**{k: p[k] for k in KULE_ANAHTAR if k in p}, **ek})
    cmd = [Y["exe"], "--load-settings", f"{M};{P}", "--load-filaments", ";".join([F] * 4),
           "--arrange", "0", "--orient", "0", "--slice", "0", "--outputdir", d.as_posix(), "plaka.3mf"]
    with open(d / "log.txt", "w", encoding="utf-8") as lg:
        kod = subprocess.run(cmd, cwd=d, stdout=lg, stderr=subprocess.STDOUT, timeout=3600).returncode
    g = sorted(d.glob("*.gcode"))
    if g:
        return {"cikis_kodu": kod, **gcode_ozet(g[0])}
    hata = [s.split("[error]")[-1].strip() for s in (d / "log.txt").read_text(encoding="utf-8", errors="replace")
            .splitlines() if "[error]" in s and "exclude triangles" not in s]
    return {"cikis_kodu": kod, "sure_s": None, "slicer_hata": hata[0] if hata else "G-code yok"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yazici", default="CC2,KOBRA_X,U1")
    ap.add_argument("--deney", default="e8_rect", help="e8_rect (v1) ya da e8_rect_v2; e8 ayarları configten")
    a = ap.parse_args()
    e8 = dict(json.loads((KOK / f"experiments/configs/{a.deney}.json").read_text(encoding="utf-8"))["e8"])
    for k in ("mod", "w_takma", "w_plaka"):
        e8.pop(k, None)
    pay = float(e8.pop("destek_pay", 0.0))
    veri = load_e8(KOK / ORNEK, destek_pay=pay)
    pr = E8Problem(veri, 1, "rect", **e8)
    cikti = CIKTI if a.deney == "e8_rect" else KOK / "results" / f"{a.deney}_dogrulama"
    is_kok = IS / a.deney

    def coz(r):
        lay = pr.decode(Chromosome(np.array(r["best_perm"]), np.array(r["best_rot"]), np.array(r["best_asg"], np.int8)))
        assert abs(lay.objective - r["best_f"]) < 1e-6, (lay.objective, r["best_f"])
        return lay
    tum = kosular(a.deney)
    r = tum[0]
    lay = coz(r)
    inst = veri.inst
    sonuc = {"ornek": ORNEK, "tohum": r["seed"], "f": r["best_f"], "plakalar": []}

    def plaka_dogrula(lay, k, y, yi, kuleli, tohum):
        o = lay.plakalar[k]
        idx = np.flatnonzero(lay.plate == k)
        yuva = o["yuvalar"]
        boya = [veri.renk[i][0] for i in idx]
        ofs = [pay if inst.part_ids[i].startswith("K-FIG-") else 0.0 for i in idx]   # parça zarfın ortasında
        parcalar = [(inst.part_ids[i], float(lay.x[i]) + o_, float(lay.y[i]) + o_, int(lay.rot[i]),
                     KOD[yuva.index(c)] if kuleli else KOD[0]) for i, c, o_ in zip(idx, boya, ofs)]
        fig = int(sum(inst.part_ids[i].startswith("K-FIG-") for i in idx))
        islemler = ["Figur"] if fig == len(idx) else ["Dekor"] if fig == 0 else ["Dekor", "Figur"]
        degisim = kat_dilimi(veri.katman[idx], [{c} for c in boya]) if kuleli else 0
        model = float(veri.hazirlik[yi] + veri.sure[idx, yi].sum() + degisim * veri.degisim[yi])
        kule_ek = None   # kule profildeki (ölçülen) konumunda kalır: yasak bölge böyle sınanır
        for islem in islemler:
            d = is_kok / f"{y}_{'kule' if kuleli else 'tek'}_p{k}_{islem}"
            d.mkdir(parents=True, exist_ok=True)
            s = dilimle(y, islem, d, parcalar, kuleli, kule_ek)
            kayit = {"yazici": y, "kule": kuleli, "plaka": k, "tohum": tohum, "parca": len(idx), "figur": fig, "islem": islem,
                     "karisik": len(islemler) > 1, "kule_konum": kule_ek,
                     "boyanan_renk": sorted(set(boya)), "cozumleyici_renk": o["renkler"],
                     "model_s": round(model, 1), "cozumleyici_s": o["sure_s"], "model_degisim": degisim, **s}
            if s.get("sure_s"):
                kayit["hata_yuzde"] = round(100 * (model - s["sure_s"]) / s["sure_s"], 1)
            sonuc["plakalar"].append(kayit)
            print(json.dumps(kayit, ensure_ascii=False), flush=True)
            cikti.mkdir(parents=True, exist_ok=True)
            (cikti / "dogrulama.json").write_text(json.dumps(sonuc, indent=1, ensure_ascii=False), encoding="utf-8")

    for y in a.yazici.split(","):
        yi = E8_YAZICILAR.index(y)
        for kuleli in (False, True):
            aday = [k for k, o in enumerate(lay.plakalar) if o["yazici"] == y and o["kule"] == kuleli]
            L, rr = lay, r
            if not aday and not kuleli:   # en iyi çözümde bu yazıcının tek filament plakası yok: sıradaki koşulardan
                for rr in tum[1:]:
                    L = coz(rr)
                    aday = [k for k, o in enumerate(L.plakalar) if o["yazici"] == y and not o["kule"]]
                    if aday:
                        break
            if not aday:
                continue
            if kuleli:   # en çok boyanan renk, sonra en çok parça: kule modelini en zorlayan iki plaka
                def zor(k):
                    i = np.flatnonzero(L.plate == k)
                    return len({veri.renk[j][0] for j in i}), len(i)
                secim = sorted(aday, key=zor, reverse=True)[:2]
            else:        # ortanca süreli tek filament plakası
                secim = [sorted(aday, key=lambda k: L.plakalar[k]["sure_s"])[len(aday) // 2]]
            for k in secim:
                plaka_dogrula(L, k, y, yi, kuleli, rr["seed"])


    satir = ["# E8 doğrulama — süre modeli ↔ tam plaka dilimleme", "",
             f"R4, {a.deney} en iyi GA çözümü (tohum {r['seed']}, f = {r['best_f']:.2f}). Kuleli plakada her parça ilk "
             "rengine boyandı; model aynı renklerle hesaplandı (`python -m tools.e8_dogrula`).", "",
             "| yazıcı | kule | parça | işlem | renk | model (sa) | slicer (sa) | hata % | değişim model / G-code |",
             "|---|---|---|---|---|---|---|---|---|"]
    for p in sonuc["plakalar"]:
        sl = f"{p['sure_s'] / 3600:.2f}" if p.get("sure_s") else "—"
        satir.append(f"| {p['yazici']} | {'evet' if p['kule'] else 'hayır'} | {p['parca']} ({p['figur']} figür) | "
                     f"{p['islem']}{' (karışık)' if p['karisik'] else ''} | "
                     f"{len(p['boyanan_renk'])} | {p['model_s'] / 3600:.2f} | {sl} | {p.get('hata_yuzde', '—')} | "
                     f"{p['model_degisim']} / {p.get('takim_degisimi', '—')} |")
    for p in sonuc["plakalar"]:
        if p.get("slicer_hata"):
            satir.append(f"- {p['yazici']} plaka {p['plaka']} ({p['islem']}): dilimlenemedi — {p['slicer_hata']}")
    hata = [abs(p["hata_yuzde"]) for p in sonuc["plakalar"] if "hata_yuzde" in p and not p["karisik"]]
    if hata:
        satir += ["", f"Tek profilli plakalarda ortalama mutlak hata %{np.mean(hata):.1f}, en büyük %{max(hata):.1f} "
                  f"({len(hata)} dilimleme). Karışık plakada (figür + dekor) model parçaları kendi profilleriyle "
                  "toplar; slicer tek profil kullanır, iki profilin sonucu ayrı satırda."]
    (cikti / "OZET.md").write_text("\n".join(satir) + "\n", encoding="utf-8")
    print("\n".join(satir))


if __name__ == "__main__":
    main()
