"""E8 adım 10b: kule ayak izinin renk sayısına ve yüksekliğe bağlılığı (doğrulamada Kobra X kulesi çakıştı).

kule_olc.kup_3mf'in 4 küpü 2 / 3 / 4 farklı filamente boyanır (küp yüksekliği 20 / 60 / 120 mm), yazıcının işlem
profili (Yula-Dekor, düzleştirilmiş; renk_degisim_olc ile aynı kule ayarları ve konumu) ile dilimlenir; G-code'dan
kule ayak izi (kule_olc.kule_izi) okunur. Çözümleyicinin yasak bölgesi bu ölçümlerin birleşimi olmalı.

Kullanım: python -m tools.kule_renk_olc [--yazici KOBRA_X,CC2,U1]  →  results/kule/renk_<yazici>.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from tools.kule_olc import YAZICILAR, kule_izi, kup_3mf
from tools.renk_degisim_olc import KULE_ANAHTAR, KULE_EK
from tools.sure_olc import profiller

KOK = Path(__file__).resolve().parents[1]
IS = KOK / "data_local" / "kule_renk"
KODLAR = {2: ("4", "8", "4", "8"), 3: ("4", "8", "0C", "4"), 4: ("4", "8", "0C", "1C")}


def olc(y: str, renk: int, h: float) -> dict:
    d = IS / y / f"r{renk}_h{int(h)}"
    d.mkdir(parents=True, exist_ok=True)
    M, P, F = profiller(y, "Dekor", IS / y / "_profil")
    p = json.loads(Path(P).read_text(encoding="utf-8"))
    ek = KULE_EK.get(y, {})
    if ek:
        p.update(ek); Path(P).write_text(json.dumps(p, indent=1), encoding="utf-8")
    m = json.loads(Path(M).read_text(encoding="utf-8"))
    gx, gy = (float(v) for v in m["printable_area"][2].split("x"))
    for g in d.glob("*.gcode"):
        g.unlink()
    kup_3mf(d / "kupler.3mf", 25.0, h, gx / 2, gy / 2, {**{k: p[k] for k in KULE_ANAHTAR if k in p}, **ek},
            kod=KODLAR[renk])
    cmd = [YAZICILAR[y]["exe"], "--load-settings", f"{M};{P}", "--load-filaments", ";".join([F] * 4),
           "--slice", "0", "--outputdir", d.as_posix(), "kupler.3mf"]
    with open(d / "log.txt", "w", encoding="utf-8") as lg:
        subprocess.run(cmd, cwd=d, stdout=lg, stderr=subprocess.STDOUT, timeout=1800)
    g = sorted(d.glob("*.gcode"))
    return {"renk": renk, "h": h, **(kule_izi(g[0]) if g else {"kule": None})}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yazici", default="KOBRA_X,CC2,U1")
    a = ap.parse_args()
    for y in a.yazici.split(","):
        sonuc = []
        for renk in (2, 3, 4):
            for h in (20.0, 60.0, 120.0):
                r = olc(y, renk, h)
                sonuc.append(r)
                print(y, json.dumps({k: r.get(k) for k in ("renk", "h", "x", "y", "z_max")}), flush=True)
        xs = [v for r in sonuc if r.get("x") for v in r["x"]]; ys = [v for r in sonuc if r.get("y") for v in r["y"]]
        ozet = {"yazici": y, "kule_ek": KULE_EK.get(y, {}), "olcum": sonuc,
                "birlesim": {"x": [min(xs), max(xs)], "y": [min(ys), max(ys)]} if xs else None}
        (KOK / "results" / "kule" / f"renk_{y}.json").write_text(json.dumps(ozet, indent=1), encoding="utf-8")
        print(y, "birleşim", ozet["birlesim"], flush=True)


if __name__ == "__main__":
    main()
