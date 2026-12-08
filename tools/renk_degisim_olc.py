"""E8 için renk değişimi (silme kulesi + takım değişimi) süresini slicer komut satırıyla ölçer.

Yöntem (raporda "renk değişimi süresi"): kule ölçümündeki 2 × 2 küplü 3MF (`tools/kule_olc.kup_3mf`) iki koşulda
dilimlenir: dört küp aynı filamente boyalı (tek renk, kule yok) ve dört farklı filamente boyalı (4 renk, kuleli).
Geometri aynı olduğundan süre farkı yalnız renk değişiminden gelir:

    değişim başına süre = (t_4renk − t_tek) / G-code'daki takım değişimi sayısı

İki küp yüksekliğinde (40, 120 mm) ölçülür; tutarlıysa doğrusal model (sabit değişim süresi) yeterlidir. Profiller
düzleştirilmiş verilir (sure_olc ile aynı; ElegooSlicer'da sistem yolu ivmeyi yanlış okur). Kule konumu ve ayarları
kule ölçümündekiyle aynıdır (Kobra X y 185). Ayrıca filament takma (operatör) süresi sabit 180 s (öğrenci onayı).

Kullanım:  python -m tools.renk_degisim_olc [--yazici CC2,KOBRA_X,U1] [--yukseklik 40,120]
Çıktı:     results/renk_degisim/<yazici>.json; instances/real/sureler.json'a renk_degisim_s ve filament_takma_s.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from tools.kule_olc import YAZICILAR, kup_3mf
from tools.sure_olc import _SURE, profiller, sure_sn

KOK = Path(__file__).resolve().parents[1]
IS = KOK / "data_local" / "renk_degisim"
CIKTI = KOK / "results" / "renk_degisim"
SURELER = KOK / "instances" / "real" / "sureler.json"
FILAMENT_TAKMA_S = 180.0
# Kule ölçümündeki konum ayarları (results/kule/*.json "ek_ayar"); Kobra X varsayılanı plakadan taşıyordu.
KULE_EK = {"KOBRA_X": {"wipe_tower_x": ["15"], "wipe_tower_y": ["185"]}}
KULE_ANAHTAR = ("enable_prime_tower", "prime_tower_width", "prime_volume", "prime_tower_brim_width",
                "wipe_tower_wall_type", "wipe_tower_type", "wipe_tower_cone_angle", "flush_into_infill",
                "flush_into_objects")
_TAKIM = re.compile(r"^T(\d+)\b")


def gcode_ozet(g: Path) -> dict:
    """Süre, takım değişimi sayısı (ardışık farklı T komutu), katman sayısı.
    Süre: dosyadaki son "estimated printing time" satırı, normal mod (sure_olc ile aynı; Anycubic sessiz ve spor
    modunu da yazar). Anycubic her renk değişimi bloğunun (FLUSH_START …
    FLUSH_END) içine birikimli ara süre yazar, bunlar atlanır."""
    sure, blokta = None, False
    son, degisim, katman = None, 0, 0
    for s in g.read_text(encoding="utf-8", errors="replace").splitlines():
        if s.startswith("; FLUSH_START"):
            blokta = True
        elif s.startswith("; FLUSH_END"):
            blokta = False
        elif not blokta and "silent mode" not in s and "sport mode" not in s and (ms := _SURE.search(s)):
            sure = sure_sn(ms.group(1).split("=")[0])
        if s.startswith(";LAYER_CHANGE"):
            katman += 1
            continue
        m = _TAKIM.match(s)
        if m:
            t = int(m.group(1))
            if t >= 255:  # bazı makineler T255 / T1000 gibi özel kodlar kullanır
                continue
            if son is not None and t != son:
                degisim += 1
            son = t
    return {"sure_s": sure, "takim_degisimi": degisim, "katman": katman}


def dilimle(yazici: str, ayar: tuple[str, str, str], d: Path, h: float, renkli: bool) -> dict:
    Y = YAZICILAR[yazici]
    M, P, F = ayar
    m = json.loads(Path(M).read_text(encoding="utf-8")); p = json.loads(Path(P).read_text(encoding="utf-8"))
    d.mkdir(parents=True, exist_ok=True)
    for g in d.glob("*.gcode"):
        g.unlink()
    gx, gy = (float(v) for v in m["printable_area"][2].split("x"))
    ek = KULE_EK.get(yazici, {})
    kup_3mf(d / "kupler.3mf", 25.0, h, gx / 2, gy / 2, {**{k: p[k] for k in KULE_ANAHTAR if k in p}, **ek},
            kod=("4", "8", "0C", "1C") if renkli else ("4",) * 4)
    cmd = [Y["exe"], "--load-settings", f"{M};{P}", "--load-filaments", ";".join([F] * 4),
           "--slice", "0", "--outputdir", d.as_posix(), "kupler.3mf"]
    with open(d / "log.txt", "w", encoding="utf-8") as lg:
        kod = subprocess.run(cmd, cwd=d, stdout=lg, stderr=subprocess.STDOUT, timeout=1800).returncode
    g = sorted(d.glob("*.gcode"))
    return {"cikis_kodu": kod, **(gcode_ozet(g[0]) if g else {"sure_s": None})}


def olc(yazici: str, yukseklikler: list[float]) -> dict:
    ayar = profiller(yazici, "Dekor", IS / yazici / "_profil")
    p = json.loads(Path(ayar[1]).read_text(encoding="utf-8"))
    ek = KULE_EK.get(yazici, {})
    if ek:  # kule konumu işlem profiline de yazılır (3MF proje ayarı ile aynı)
        p.update(ek); Path(ayar[1]).write_text(json.dumps(p, indent=1), encoding="utf-8")
    rapor = {"yazici": yazici, "islem": "Yula-Dekor (düzleştirilmiş)", "kule_ek_ayar": ek, "olcum": {}}
    for h in yukseklikler:
        r = {k: dilimle(yazici, ayar, IS / yazici / f"h{int(h)}_{k}", h, k == "renkli") for k in ("tek", "renkli")}
        t, c = r["tek"], r["renkli"]
        if t.get("sure_s") and c.get("sure_s") and c.get("takim_degisimi"):
            r["fark_s"] = c["sure_s"] - t["sure_s"]
            r["degisim_basina_s"] = round(r["fark_s"] / c["takim_degisimi"], 2)
            r["katman_basina_degisim"] = round(c["takim_degisimi"] / max(c["katman"], 1), 3)
        rapor["olcum"][f"{int(h)}mm"] = r
        print(yazici, f"{int(h)} mm:", json.dumps(r, ensure_ascii=False), flush=True)
    v = [o["degisim_basina_s"] for o in rapor["olcum"].values() if "degisim_basina_s" in o]
    if v:
        rapor["renk_degisim_s"] = round(sum(v) / len(v), 2)
        rapor["yukseklikler_arasi_fark_yuzde"] = round(100 * (max(v) - min(v)) / (sum(v) / len(v)), 1)
    return rapor


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yazici", default="CC2,KOBRA_X,U1")
    ap.add_argument("--yukseklik", default="40,120")
    a = ap.parse_args()
    CIKTI.mkdir(parents=True, exist_ok=True)
    sonuc = {}
    for y in a.yazici.split(","):
        r = olc(y, [float(t) for t in a.yukseklik.split(",")])
        (CIKTI / f"{y}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf-8")
    for y in ("CC2", "KOBRA_X", "U1"):   # bu koşuda olmayan yazıcılar önceki ölçümden
        f = CIKTI / f"{y}.json"
        if f.exists():
            sonuc[y] = json.loads(f.read_text(encoding="utf-8")).get("renk_degisim_s")
    if SURELER.exists() and all((sonuc.get(y) or 0) > 0 for y in ("CC2", "KOBRA_X", "U1")):
        s = json.loads(SURELER.read_text(encoding="utf-8"))
        s["renk_degisim_s"] = sonuc
        s["filament_takma_s"] = FILAMENT_TAKMA_S
        SURELER.write_text(json.dumps(s, indent=1), encoding="utf-8")
        print("->", SURELER.relative_to(KOK), sonuc)
    else:
        print("sureler.json yazılmadı (eksik ya da pozitif olmayan ölçüm):", sonuc)


if __name__ == "__main__":
    main()
