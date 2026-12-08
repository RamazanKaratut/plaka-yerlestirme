"""E8 adım 10b: figür (Yula-Figur, ağaç destek) parçalarında baskı izinin parça kutusundan taşma payı.

Doğrulamada U1'de Figür profiliyle 3 mm aralıklı iki parça çakıştı. Her figür parçası tek başına, yatak ortasında
bilinen konumda (tools.e8_dogrula.plaka_3mf) dilimlenir; G-code'daki tüm ekstrüzyon hareketlerinin XY kutusu parça
ağının kutusuyla karşılaştırılır (etek/skirt kapalı değilse o da sayılır; işlem profili atölyeninki).

Kullanım: python -m tools.destek_pay_olc [--yazici U1] [--isci 4]  →  results/destek_pay/<yazici>.json
"""
from __future__ import annotations

import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import trimesh

from tools.e8_dogrula import STL, dilimle

KOK = Path(__file__).resolve().parents[1]
IS = KOK / "data_local" / "destek_pay"
_G1 = re.compile(r"^G1\b(?=.*\bE(-?[\d.]+))(?=.*\bX(-?[\d.]+))?(?=.*\bY(-?[\d.]+))?")


def izi(g: Path) -> tuple[np.ndarray, np.ndarray]:
    """Ekstrüzyonlu G1 hareketlerinin XY kutusu (göreli E; pozitif E = basım). Kule yok (tek renk)."""
    x = y = None; lo = np.array([np.inf, np.inf]); hi = -lo
    for s in g.read_text(encoding="utf-8", errors="replace").splitlines():
        if not s.startswith(("G1", "G2", "G3")):
            continue
        mx = re.search(r"\bX(-?[\d.]+)", s); my = re.search(r"\bY(-?[\d.]+)", s); me = re.search(r"\bE(-?[\d.]+)", s)
        nx = float(mx.group(1)) if mx else x; ny = float(my.group(1)) if my else y
        if me and float(me.group(1)) > 0 and nx is not None and ny is not None and x is not None:
            for p in ((x, y), (nx, ny)):
                lo = np.minimum(lo, p); hi = np.maximum(hi, p)
        x, y = nx, ny
    return lo, hi


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yazici", default="U1")
    ap.add_argument("--isci", type=int, default=4)
    a = ap.parse_args()
    kat = {p["id"]: p for p in json.loads((KOK / "instances/real/katalog.json").read_text(encoding="utf-8"))["parcalar"]}
    ids = sorted(i for i in kat if i.startswith("K-FIG-") and (STL / f"{i}.stl").exists())
    sonuc = {}

    def is_(pid):
        m = trimesh.load(STL / f"{pid}.stl", force="mesh")
        w, d = m.extents[:2]
        x0, y0 = 135 - w / 2, 135 - d / 2
        r = dilimle(a.yazici, "Figur", IS / a.yazici / pid, [(pid, x0, y0, 0, "4")], False)
        g = sorted((IS / a.yazici / pid).glob("*.gcode"))
        if not g:
            return pid, {"hata": r.get("slicer_hata")}
        lo, hi = izi(g[0])
        return pid, {"h": float(m.extents[2]), "sol": round(x0 - lo[0], 2), "sag": round(hi[0] - (x0 + w), 2),
                     "on": round(y0 - lo[1], 2), "arka": round(hi[1] - (y0 + d), 2)}

    with ThreadPoolExecutor(a.isci) as ex:
        for pid, r in ex.map(is_, ids):
            sonuc[pid] = r
            print(pid, r, flush=True)
    taşma = [max(r[k] for k in ("sol", "sag", "on", "arka")) for r in sonuc.values() if "sol" in r]
    ozet = {"yazici": a.yazici, "islem": "Yula-Figur", "parcalar": sonuc,
            "en_buyuk_tasma_mm": max(taşma) if taşma else None,
            "yuzde90_tasma_mm": float(np.percentile(taşma, 90)) if taşma else None}
    out = KOK / "results" / "destek_pay"; out.mkdir(parents=True, exist_ok=True)
    (out / f"{a.yazici}.json").write_text(json.dumps(ozet, indent=1), encoding="utf-8")
    print("en büyük taşma", ozet["en_buyuk_tasma_mm"], "yüzde 90", ozet["yuzde90_tasma_mm"])


if __name__ == "__main__":
    main()
