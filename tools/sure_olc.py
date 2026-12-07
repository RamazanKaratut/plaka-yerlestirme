"""E8 için katalog parçalarının baskı süresini üç yazıcının slicer'ının komut satırıyla ölçer.

Yöntem (raporda "süre ölçümü"): her katalog parçasının ağı kaynak dosyadan alınır (katalog.py ile aynı gövde gruplama),
plakanın ortasına tek parça olarak konup tek filamentle dilimlenir. İşlem profili atölyeninki: figür (FIG) Yula-Figur
(ağaç destekli), diğerleri Yula-Dekor. G-code'daki slicer tahmini okunur. Ayrıca her yazıcıda çok küçük bir "boş plaka"
parçası dilimlenir: t_hazirlik = t(küçük). Parça süresi = t(parça) − t_hazirlik; plaka süresi E8'de
t_hazirlik + Σ parça süresi (+ çok renkte renk değişimi) olarak toplanır.

Renk sayısı: STL → 1; 3MF → dosyadaki farklı extruder atamaları (model_settings.config) ve boyama kodları
(paint_color) birleşimi, dosya düzeyinde (çok nesneli dosyada nesne başına ayrıştırılmaz; raporda sınırlılık).

Kullanım:  python -m tools.sure_olc [--yazici CC2,KOBRA_X,U1] [--isci 6] [--ilk 3]
Çıktı:     instances/real/sureler.json (anonim kimlik → yazıcı → saniye; renk sayısı); ara sonuç data_local/sure/.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from tools.kule_olc import YAZICILAR, _oku, duzlestir, profil_dizini

KOK = Path(__file__).resolve().parents[1]
YEREL = KOK / "data_local"
IS = YEREL / "sure"
CIKTI = KOK / "instances" / "real" / "sureler.json"
PROFIL = Path(os.environ.get("SLICER_PROFILLERI", "slicer-profilleri"))   # işlem profillerinin klasörü
PROFIL_AD = {"U1": "SnapmakerU1", "CC2": "ElegooCC2", "KOBRA_X": "AnycubicKobraX"}

_SURE = re.compile(r"estimated printing time[^=]*=\s*(.+)", re.I)


def sure_sn(s: str) -> float:
    t = 0.0
    for v, b in re.findall(r"(\d+)\s*([dhms])", s):
        t += int(v) * {"d": 86400, "h": 3600, "m": 60, "s": 1}[b]
    return t


def gcode_sure(g: Path) -> float | None:
    for s in g.read_text(encoding="utf-8", errors="replace").splitlines():
        m = _SURE.search(s)
        if m:
            return sure_sn(m.group(1))
    return None


def boya_durumlari(kod: str) -> set[int]:
    """Orca/Bambu TriangleSelector boya kodundaki yaprak durumları (0 = boyasız, k = k. filament).
    Kod onaltılık basamaklar ters sırada okunur; basamağın alt 2 biti bölünme sayısı (0 = yaprak), üst 2 biti
    yaprakta durum; durum 3 ise sonraki basamak + 3 durumdur. Bölünmüş üçgenin çocukları ardından gelir."""
    b = [int(c, 16) for c in reversed(kod)]
    out, i = set(), 0
    while i < len(b):
        n = b[i]; i += 1
        if n & 3:
            continue
        st = n >> 2
        if st == 3:
            st = b[i] + 3; i += 1
        out.add(st)
    return out


def renk_sayisi(dosya: str) -> int:
    if not dosya.lower().endswith(".3mf"):
        return 1
    ext, boya = set(), set()
    with zipfile.ZipFile(dosya) as z:
        for ad in z.namelist():
            if ad.endswith("model_settings.config"):
                ext |= {int(v) for v in re.findall(r'key="extruder" value="(\d+)"',
                                                    z.read(ad).decode("utf-8", "replace"))}
            elif ad.endswith(".model"):
                with z.open(ad) as f:
                    for satir in f:
                        if b"paint_color" in satir:
                            for k in set(re.findall(rb'paint_color="([0-9A-Fa-f]+)"', satir)):
                                boya |= boya_durumlari(k.decode())
    # boyasız üçgen (0) nesnenin extruder'ında kalır; extruder 0/yok = 1. filament
    renkler = {e or 1 for e in ext} | {d for d in boya if d > 0}
    return max(1, len(renkler))


def parca_agi(kaynak: dict, kat: dict):
    """Katalogdaki parçanın ağı: dosyadaki nesnelerden yüksekliği ve XY ölçüsü katalogla en iyi eşleşen."""
    from tools.ayak_izi import govdeler, nesnelere_grupla
    ms = nesnelere_grupla(govdeler(kaynak["dosya"]))
    hedef = np.array([kat["w"], kat["d"], kat["h"]])
    fark = [np.abs(np.r_[m.extents[:2], m.extents[2]] - hedef).sum() for m in ms]
    m = ms[int(np.argmin(fark))].copy()
    return m, float(min(fark))


def profiller(yazici: str, islem: str, d: Path) -> tuple[str, str, str]:
    Y = YAZICILAR[yazici]
    idx = profil_dizini(Path(Y["profil"]), Y["tercih"])
    p = duzlestir(_oku(PROFIL / f"Yula-{islem}_{PROFIL_AD[yazici]}.json"), idx); p["type"] = "process"
    if Y.get("sistem_yolu"):
        p.update({"from": "User", "compatible_printers": [Y["makine"]], "compatible_printers_condition": ""})
    d.mkdir(parents=True, exist_ok=True)
    (d / f"process_{islem}.json").write_text(json.dumps(p, indent=1), encoding="utf-8")
    # Tek filamentte üç yazıcıda da düzleştirilmiş profil verilir. ElegooSlicer'a sistem dosyası yolu verilince
    # inherits çözülmüyor ve makine sınırları genel varsayılana düşüyor (ivme 1000 yerine 20000; süre ~2 kat).
    # (Kule ölçümünde sistem yolu kullanılmıştı: orada yalnız geometri ölçüldüğü için sonuç etkilenmez.)
    m = duzlestir(_oku(idx[Y["makine"]]), idx); m["type"] = "machine"
    f = duzlestir(_oku(idx[Y["filament"]]), idx); f["type"] = "filament"
    (d / "machine.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    (d / "filament.json").write_text(json.dumps(f, indent=1), encoding="utf-8")
    M, F = (d / "machine.json").as_posix(), (d / "filament.json").as_posix()
    return M, (d / f"process_{islem}.json").as_posix(), F


def dilimle(yazici: str, stl: Path, ayar: tuple[str, str, str], d: Path) -> float | None:
    Y = YAZICILAR[yazici]
    d.mkdir(parents=True, exist_ok=True)
    for g in d.glob("*.gcode"):
        g.unlink()
    M, P, F = ayar
    cmd = [Y["exe"], "--load-settings", f"{M};{P}", "--load-filaments", F, "--arrange", "1",
           "--orient", "0", "--slice", "0", "--outputdir", d.as_posix(), stl.as_posix()]
    with open(d / "log.txt", "w", encoding="utf-8") as lg:
        try:
            subprocess.run(cmd, cwd=d, stdout=lg, stderr=subprocess.STDOUT, timeout=1800)
        except subprocess.TimeoutExpired:
            return None
    g = sorted(d.glob("*.gcode"))
    return gcode_sure(g[0]) if g else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yazici", default="CC2,KOBRA_X,U1")
    ap.add_argument("--isci", type=int, default=6)
    ap.add_argument("--ilk", type=int, default=0, help="yalnız ilk k parça (deneme)")
    a = ap.parse_args()
    import trimesh
    kat = {p["id"]: p for p in json.loads((KOK / "instances/real/katalog.json").read_text(encoding="utf-8"))["parcalar"]}
    kaynak = json.loads((YEREL / "katalog_kaynak.json").read_text(encoding="utf-8"))
    ids = sorted(kat)[: a.ilk or None]
    yazicilar = a.yazici.split(",")
    onb_yol = IS / "onbellek.json"
    IS.mkdir(parents=True, exist_ok=True)
    onb = json.loads(onb_yol.read_text(encoding="utf-8")) if onb_yol.exists() else {}

    # 1) ağlar (STL, plaka ortasına slicer arrange ile) + renk sayısı
    for i in ids:
        stl = IS / "stl" / f"{i}.stl"
        if i not in onb.get("renk", {}):
            onb.setdefault("renk", {})[i] = renk_sayisi(kaynak[i]["dosya"])
        if not stl.exists():
            m, fark = parca_agi(kaynak[i], kat[i])
            m.apply_translation(-m.bounds[0])
            stl.parent.mkdir(parents=True, exist_ok=True)
            m.export(stl)
            onb.setdefault("eslesme_fark_mm", {})[i] = round(fark, 2)
        onb_yol.write_text(json.dumps(onb, indent=1), encoding="utf-8")
    kucuk = IS / "stl" / "_hazirlik.stl"
    if not kucuk.exists():
        trimesh.creation.box((10, 10, 0.4)).apply_translation((5, 5, 0.2)).export(kucuk)

    # 2) dilimleme
    for y in yazicilar:
        ayar = {k: profiller(y, k, IS / y / "_profil") for k in ("Dekor", "Figur")}
        s = onb.setdefault("sure", {}).setdefault(y, {})
        if "_hazirlik" not in s:
            s["_hazirlik"] = dilimle(y, kucuk, ayar["Dekor"], IS / y / "_hazirlik")
            print(y, "hazırlık", s["_hazirlik"], flush=True)

        def is_(i):
            islem = "Figur" if kat[i]["kategori"] == "FIG" else "Dekor"
            return i, dilimle(y, IS / "stl" / f"{i}.stl", ayar[islem], IS / y / i)

        bekle = [i for i in ids if s.get(i) is None]
        with ThreadPoolExecutor(a.isci) as ex:
            for i, t in ex.map(is_, bekle):
                s[i] = t
                print(y, i, t, flush=True)
                onb_yol.write_text(json.dumps(onb, indent=1), encoding="utf-8")

    # 3) anonim çıktı (yalnız kimlik, saniye, renk)
    tam = [i for i in sorted(kat) if all(onb.get("sure", {}).get(y, {}).get(i) for y in ("CC2", "KOBRA_X", "U1"))]
    if len(tam) == len(kat):
        cikti = {"aciklama": "Parça × yazıcı slicer baskı süresi tahmini (s), hazırlık düşülmüş; renk = min(dosyadaki renk, 4) "
                             "(ham değer renk_ham); tools/sure_olc.py",
                 "hazirlik_s": {y: onb["sure"][y]["_hazirlik"] for y in ("CC2", "KOBRA_X", "U1")},
                 "parcalar": {i: {"renk": min(onb["renk"][i], 4), "renk_ham": onb["renk"][i],
                                  **{y: round(onb["sure"][y][i] - onb["sure"][y]["_hazirlik"], 1)
                                     for y in ("CC2", "KOBRA_X", "U1")}} for i in tam}}
        CIKTI.write_text(json.dumps(cikti, indent=1), encoding="utf-8")
        print("->", CIKTI.relative_to(KOK))
    else:
        print(f"{len(tam)}/{len(kat)} parça tam; sureler.json yazılmadı")


if __name__ == "__main__":
    main()
