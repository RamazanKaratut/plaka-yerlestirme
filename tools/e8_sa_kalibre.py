"""E8 için SA sıcaklığını, E1'de ayarlanmış SA'nın başlangıç kabul oranını koruyarak kalibre eder (yeni ayar bütçesi yok).

E8'in amacı saat cinsindendir (bitiş + ağırlıklı takma/plaka), E1'inki plaka sayısı + doluluk terimi; ayarlı
t0 = 0,003 bu yüzden E8'e doğrudan taşınamaz. Kural (Ben-Ameur 2004, başlangıç kabul oranı):

  1. E1 ayar örneklerinde (instances/tuning) rastgele çözümlerden tek komşuluk hamlesiyle kötüleşen Δ'lar toplanır;
     ayarlı t0 ile kabul oranı χ0 = ortalama exp(−Δ / t0).
  2. Her E8 örneği ve seviyesinde aynı yolla Δ'lar toplanır; t0, ortalama exp(−Δ / t0) = χ0 olacak şekilde ikiye
     bölmeyle bulunur. t_end / t0 oranı ayarlı SA'daki gibi korunur.

Örnekleme ayar tohumlarıyla yapılır (test tohumlarına dokunmaz) ve FE bütçesinin dışındadır (deney öncesi örnek
hazırlığı; alt sınır hesabı gibi). Çıktı: results/e8_pilot/sa_kalibrasyon.json (deney yapılandırmasındaki
instance_params buradan yazılır).

Kullanım: python -m tools.e8_sa_kalibre [--ornek 300]
          python -m tools.e8_sa_kalibre --e8 '{"w_bekleme": 0.05, ...}' --seviye rect --cikti results/x.json
          (adım 12: amaç değişince aynı χ0 ile yeniden kalibre; --e8 E8Problem argümanları + destek_pay)
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

from algos.local_search import neighbor
from problem.decoder_e8 import load_e8
from problem.instance import load_instance
from problem.problem import Problem
from problem.problem_e8 import E8Problem

KOK = Path(__file__).resolve().parents[1]
CIKTI = KOK / "results" / "e8_pilot" / "sa_kalibrasyon.json"
SETLER = ("R1-cakmaklik", "R2-anahtarlik", "R3-acacak", "R4-karisik-siparis", "R5-buyuk-kafa")


def tohumlar() -> list[int]:
    yol = KOK / "experiments" / "seeds_tuning.txt"
    return [int(s) for s in yol.read_text(encoding="utf-8").split() if s.strip().isdigit()]


def deltalar(pr, sa: dict, k: int, tohum: int) -> np.ndarray:
    rng = np.random.default_rng(tohum)
    out = []
    for _ in range(k):
        x = pr.random_solution(rng)
        fx = pr.decode(x).objective
        y = neighbor(x, rng, pr.n_rot, sa.get("move", "mixed"), sa.get("p_rot", 0.2),
                     pr if x.asg is not None else None)
        out.append(pr.decode(y).objective - fx)
    d = np.array(out)
    return d[d > 1e-12]


def kabul(d: np.ndarray, t: float) -> float:
    return float(np.mean(np.exp(-d / t)))


def t0_bul(d: np.ndarray, chi: float) -> float:
    lo, hi = 1e-9, 1e9
    for _ in range(200):
        m = math.sqrt(lo * hi)
        if kabul(d, m) < chi:
            lo = m
        else:
            hi = m
    return math.sqrt(lo * hi)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ornek", type=int, default=300)
    ap.add_argument("--e8", default="{}", help="E8Problem argümanları (JSON), destek_pay dahil")
    ap.add_argument("--seviye", nargs="+", default=["rect", "poly"])
    ap.add_argument("--cikti", default=str(CIKTI))
    a = ap.parse_args()
    e8 = json.loads(a.e8)
    destek = float(e8.pop("destek_pay", 0.0))
    cikti = Path(a.cikti) if Path(a.cikti).is_absolute() else KOK / a.cikti
    ayar = json.loads((KOK / "experiments" / "tuned_params.json").read_text(encoding="utf-8"))
    sa = ayar["SA"]["params"]
    T = tohumlar()
    chis = {}
    for k, yol in enumerate(ayar["_meta"]["ayar_ornekleri"]):
        pr = Problem(load_instance(KOK / yol), 10**9)
        d = deltalar(pr, sa, a.ornek, T[k])
        chis[Path(yol).stem] = {"kotulesen": int(len(d)), "chi0": kabul(d, sa["t0"])}
    chi0 = float(np.mean([c["chi0"] for c in chis.values()]))
    oran = sa["t_end"] / sa["t0"]
    print(f"E1 ayarlı SA: t0 {sa['t0']}, χ0 = {chi0:.3f}", chis)
    sonuc = {"aciklama": __doc__.split("\n\n")[0], "e1_sa": sa, "e1_chi": chis, "chi0": chi0,
             "t_end_oran": oran, "e8_argumanlari": json.loads(a.e8), "e8": {}}
    for s in SETLER:
        v = load_e8(KOK / f"instances/real/{s}.json", destek_pay=destek)
        for lvl in a.seviye:
            pr = E8Problem(v, 10**9, lvl, **e8)
            d = deltalar(pr, sa, a.ornek, T[0])
            t0 = t0_bul(d, chi0)
            sonuc["e8"].setdefault(f"instances/real/{s}.json", {})[lvl] = {
                "t0": round(t0, 6), "t_end": round(t0 * oran, 9), "kotulesen": int(len(d)),
                "delta_medyan_sa": float(np.median(d))}
            print(s, lvl, sonuc["e8"][f"instances/real/{s}.json"][lvl], flush=True)
    cikti.parent.mkdir(parents=True, exist_ok=True)
    cikti.write_text(json.dumps(sonuc, indent=1, ensure_ascii=False), encoding="utf-8")
    print("->", cikti.relative_to(KOK))


if __name__ == "__main__":
    main()
