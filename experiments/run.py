"""Deney koşucusu: bir yapılandırma dosyasındaki her (örnek, algoritma, tohum) üçlüsünü koşar, sonra analiz eder.

Kullanım:
    python -m experiments.run experiments/configs/adim1_demo.json [--workers 15] [--analyze-only]

Kurallar (değişmez protokol):
  * her algoritma/ayar için n_runs (30) bağımsız koşu, ortak tohum listesi experiments/seeds.txt,
  * bütçe yalnız MaxFEs (FEs sayacı problem.evaluate içinde), durdurma yalnız MaxFEs,
  * her koşunun en iyi yerleşimi bağımsız geçerlilik denetiminden geçer; geçmezse deney durur.

Çıktı: results/<ad>/raw/... (koşu başına JSON, repoya girmez), runs.csv, convergence.csv.gz, diversity.csv.gz,
ardından experiments.analyze ile tablolar ve grafikler.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

# Her işçi süreci tek iş parçacıklı BLAS kullansın (paralel koşular birbirinin çekirdeğini kapmasın, süre ölçümü tutarlı).
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd

from algos import ALGORITHMS
from problem.heuristics import decreasing_area
from problem.instance import load_instance
from problem.problem import BudgetExhausted, Problem
from problem.validate import check_layout

KOK = Path(__file__).resolve().parent.parent
DIV_KOLONLAR = ("div_perm", "div_rot", "div_tip", "fen_benzersiz", "fen_doluluk", "fit_std")


def load_seeds(path: Path) -> list[int]:
    return [int(s) for s in path.read_text(encoding="utf-8").split() if not s.startswith("#") and s.strip().isdigit()]


def convergence_grid(trace: list[tuple[int, float]], max_fes: int, points: int) -> tuple[np.ndarray, np.ndarray]:
    """En iyi-şimdiye-kadar basamak fonksiyonunu ortak FEs ızgarasında örnekler."""
    grid = np.unique(np.linspace(1, max_fes, points).round().astype(int))
    fes = np.array([t[0] for t in trace]); f = np.array([t[1] for t in trace])
    idx = np.searchsorted(fes, grid, side="right") - 1
    return grid, f[np.clip(idx, 0, None)]


def run_one_e8(job: dict) -> dict:
    """E8 (çok yazıcı + renk gruplama). Her plaka kendi plaka türünde (yazıcı, kuleli/kulesiz) bağımsız denetlenir."""
    from problem.decoder_e8 import load_e8
    from problem.decoder_rect import Layout
    from problem.problem_e8 import E8Problem
    e8 = dict(job.get("e8") or {})
    veri = load_e8(KOK / job["instance"], yuva=e8.pop("yuva", None), takma_s=e8.pop("takma_s", None),
                   destek_pay=e8.pop("destek_pay", 0.0), hazir_carpan=e8.pop("hazir_carpan", 1.0))
    problem = E8Problem(veri, job["max_fes"], job["level"], **e8)
    rng = np.random.default_rng(job["seed"])
    log: dict = {}
    t0 = time.perf_counter()
    try:
        ALGORITHMS[job["algo"]](problem, rng, log, **job["params"])
    except BudgetExhausted:
        pass
    sure = time.perf_counter() - t0
    if problem.fes != problem.max_fes:
        raise RuntimeError(f"{job['label']}: bütçe tamamen kullanılmadan durdu ({problem.fes}/{problem.max_fes})")
    lay = problem.decode(problem.best)
    dec = problem.decoder
    hatalar = []
    for k in range(lay.n_plates):
        alt, idx = dec.plaka_ornegi(lay, k)
        alt_lay = Layout(np.zeros(len(idx), np.int32), lay.x[idx], lay.y[idx], lay.w[idx], lay.d[idx], lay.rot[idx],
                         1, lay.fill[k:k + 1], 0.0)
        hatalar += check_layout(alt, alt_lay, dec.geometries(lay, idx) if job["level"] == "poly" else None)
    if hatalar:
        raise RuntimeError(f"{job['label']} tohum {job['seed']}: geçersiz yerleşim: {hatalar[:3]}")
    if abs(lay.objective - problem.best_f) > 1e-9:
        raise RuntimeError("yeniden çözümleme farklı değer verdi (decoder deterministik değil)")
    sez = problem.decode(problem.heuristic_solution())
    inst = veri.inst
    return {
        "instance": inst.name, "label": job["label"], "algo": job["algo"], "params": job["params"],
        "e8": job.get("e8") or {}, "seed_index": job["seed_index"], "seed": job["seed"],
        "max_fes": problem.max_fes, "fes": problem.fes, "level": job["level"], "plate": "E8", "n": inst.n,
        "lower_bound": problem.lower_bound, "lower_bound_area": problem.lower_bound_area,
        "heuristic_f": sez.objective, "heuristic_N": sez.n_plates, "best_f": problem.best_f,
        "n_plates": lay.n_plates, "fill": lay.fill.tolist(), "last_fill": float(lay.fill[-1]),
        "min_fill": float(lay.fill.min()), "empty_area_mm2": float("nan"), "capacity_mm2": float("nan"),
        "runtime_s": sure, "trace": problem.trace, "log": log,
        "best_perm": problem.best.perm.tolist(), "best_rot": problem.best.rot.tolist(),
        "best_asg": problem.best.asg.tolist(), "asg_eff": lay.asg.tolist(),
        "takma": lay.takma, "makespan_h": lay.makespan / 3600, "bitis_h": (lay.yazici_bitis / 3600).tolist(),
        "heuristic_takma": sez.takma, "heuristic_makespan_h": sez.makespan / 3600, "plakalar": lay.plakalar,
        **bekleme_olcu(lay), **{"heuristic_" + k: v for k, v in bekleme_olcu(sez).items()},
        "akis_gun": lay.akis_gun.round(4).tolist(),
    }


def bekleme_olcu(lay) -> dict:
    """Adım 12 ölçüleri: B (gün²), en uzun / ortalama akış süresi (gün), 3 ve 5 günü geçen sipariş sayısı."""
    a = lay.akis_gun
    return {"bekleme_B": lay.bekleme, "akis_max_gun": float(a.max()), "akis_ort_gun": float(a.mean()),
            "akis_3gun": int((a > 3).sum()), "akis_5gun": int((a > 5).sum())}


def run_one(job: dict) -> dict:
    if job.get("problem") == "e8":
        return run_one_e8(job)
    inst = load_instance(KOK / job["instance"], job.get("plate"), job.get("gap"), job.get("margin"))
    problem = Problem(inst, job["max_fes"], job["level"])
    rng = np.random.default_rng(job["seed"])
    log: dict = {}
    t0 = time.perf_counter()
    try:
        ALGORITHMS[job["algo"]](problem, rng, log, **job["params"])
    except BudgetExhausted:
        pass
    sure = time.perf_counter() - t0
    if problem.fes != problem.max_fes:
        raise RuntimeError(f"{job['label']}: bütçe tamamen kullanılmadan durdu ({problem.fes}/{problem.max_fes})")
    lay = problem.decode(problem.best)
    geoms = problem.decoder.geometries(lay) if job["level"] == "poly" else None
    hatalar = check_layout(inst, lay, geoms)
    if hatalar:
        raise RuntimeError(f"{job['label']} tohum {job['seed']}: geçersiz yerleşim: {hatalar[:3]}")
    if abs(lay.objective - problem.best_f) > 1e-9:
        raise RuntimeError("yeniden çözümleme farklı değer verdi (decoder deterministik değil)")
    cap = inst.capacity
    sez = problem.decode(decreasing_area(inst))           # referans (FE saymaz, bütçeye girmez)
    return {
        "instance": inst.name, "label": job["label"], "algo": job["algo"], "params": job["params"],
        "seed_index": job["seed_index"], "seed": job["seed"], "max_fes": problem.max_fes, "fes": problem.fes,
        "level": job["level"], "plate": inst.plate.name, "n": inst.n, "lower_bound": problem.lower_bound,
        "lower_bound_area": problem.lower_bound_area, "heuristic_f": sez.objective, "heuristic_N": sez.n_plates,
        "best_f": problem.best_f, "n_plates": lay.n_plates, "fill": lay.fill.tolist(),
        "last_fill": float(lay.fill[-1]), "min_fill": float(lay.fill.min()),
        "empty_area_mm2": float(lay.n_plates * cap - inst.area.sum()),
        "capacity_mm2": cap, "runtime_s": sure, "trace": problem.trace, "log": log,
        "best_perm": problem.best.perm.tolist(), "best_rot": problem.best.rot.tolist(),
    }


def resolve_params(cfg: dict, a: dict) -> dict:
    """Algoritma girdisinin parametreleri. "tuned": "GA" verilmişse ayar sonucundan (tuned_params.json) alınır,
    "params" bunların üzerine yazılır (ör. tohumlu GA için seed_heuristic, E4 için k)."""
    params = {}
    if "tuned" in a:
        yol = KOK / cfg.get("tuned_file", "experiments/tuned_params.json")
        if not yol.exists():
            raise FileNotFoundError(f"{yol} yok: önce ayar deneyi (python -m experiments.tune) koşmalı")
        ayar = json.loads(yol.read_text(encoding="utf-8"))
        params = dict(ayar[a["tuned"]]["params"])
    params.update(a.get("params", {}))
    return params


def build_jobs(cfg: dict, seeds: list[int]) -> list[dict]:
    jobs = []
    for inst_path in cfg["instances"]:
        for label, a in cfg["algorithms"].items():
            params = resolve_params(cfg, a)
            # örneğe özel parametre (E8: SA sıcaklığı amaç ölçeğine göre örnek başına kalibre edilir)
            params.update(cfg.get("instance_params", {}).get(inst_path, {}).get(label, {}))
            for si in range(cfg["n_runs"]):
                job = {"instance": inst_path, "label": label, "algo": a["algo"], "params": params,
                       "seed_index": si, "seed": seeds[si], "max_fes": cfg["max_fes"],
                       "level": cfg.get("level", "rect"), "plate": cfg.get("plate"),
                       "gap": cfg.get("gap"), "margin": cfg.get("margin")}
                if cfg.get("problem"):
                    job["problem"] = cfg["problem"]
                    job["e8"] = {**cfg.get("e8", {}), **a.get("e8", {})}
                jobs.append(job)
    return jobs


def raw_path(out: Path, job: dict) -> Path:
    return out / "raw" / Path(job["instance"]).stem / job["label"] / f"seed_{job['seed_index']:02d}.json"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--analyze-only", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    execute(cfg, args.workers, args.analyze_only)


def execute(cfg: dict, workers: int, analyze_only: bool = False) -> Path:
    out = KOK / "results" / cfg["name"]
    seeds = load_seeds(KOK / cfg.get("seeds_file", "experiments/seeds.txt"))
    if len(seeds) < cfg["n_runs"]:
        raise ValueError("tohum listesi n_runs'tan kısa")

    if not analyze_only:
        jobs = build_jobs(cfg, seeds)
        bekleyen = [j for j in jobs if not raw_path(out, j).exists()]
        print(f"{cfg['name']}: {len(jobs)} koşu, {len(jobs) - len(bekleyen)} hazır, {len(bekleyen)} koşulacak "
              f"({workers} işçi)", flush=True)
        t0 = time.perf_counter()
        # uzun koşular önce: havuzun sonunda tek bir uzun iş kalıp çekirdekler boşta beklemesin
        boy = {i: load_instance(KOK / i).n for i in cfg["instances"]}
        bekleyen.sort(key=lambda j: -j["max_fes"] * boy[j["instance"]])
        with ProcessPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(run_one, j): j for j in bekleyen}
            for k, fut in enumerate(as_completed(futs), 1):
                j, r = futs[fut], fut.result()
                p = raw_path(out, j)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(r), encoding="utf-8")
                if k % 10 == 0 or k == len(bekleyen):
                    print(f"  {k}/{len(bekleyen)}  {time.perf_counter() - t0:.0f} s", flush=True)
        collect(cfg, out, jobs)
        (out / "config.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False), encoding="utf-8")

    if cfg.get("analysis", "full") == "tuning":
        from .tune import select
        select(out)
    else:
        from .analyze import analyze
        analyze(out)
    return out


def collect(cfg: dict, out: Path, jobs: list[dict]) -> None:
    satir, conv, div = [], [], []
    for j in jobs:
        r = json.loads(raw_path(out, j).read_text(encoding="utf-8"))
        if r["params"] != j["params"] or r["max_fes"] != j["max_fes"]:
            raise ValueError(f"{raw_path(out, j)}: kayıtlı koşu bu yapılandırmayla koşulmamış (parametre/bütçe farklı); "
                             "eski ham sonucu silin")
        skaler = {f"log_{k}": v for k, v in r["log"].items() if isinstance(v, (int, float))}
        skaler |= {k: r[k] for k in ("takma", "makespan_h", "heuristic_takma", "heuristic_makespan_h", "bekleme_B",
                                     "akis_max_gun", "akis_ort_gun", "akis_3gun", "akis_5gun", "heuristic_bekleme_B",
                                     "heuristic_akis_max_gun", "heuristic_akis_ort_gun", "heuristic_akis_3gun",
                                     "heuristic_akis_5gun") if k in r}
        if "bitis_h" in r:
            skaler |= {f"bitis_h_{y}": b for y, b in zip(("CC2", "KOBRA_X", "U1"), r["bitis_h"])}
        satir.append({k: r[k] for k in ("instance", "label", "algo", "seed_index", "seed", "max_fes", "fes", "n",
                                        "lower_bound", "lower_bound_area", "heuristic_f", "heuristic_N",
                                        "best_f", "n_plates", "last_fill", "min_fill", "empty_area_mm2",
                                        "capacity_mm2", "runtime_s")} | {"params": json.dumps(r["params"])} | skaler)
        g, b = convergence_grid(r["trace"], r["max_fes"], cfg.get("trace_points", 200))
        conv.append(pd.DataFrame({"instance": r["instance"], "label": r["label"], "seed_index": r["seed_index"],
                                  "fes": g, "best_f": b, "lower_bound": r["lower_bound"]}))
        if "div_fes" in r["log"] and cfg.get("analysis", "full") != "tuning":
            div.append(pd.DataFrame({"instance": r["instance"], "label": r["label"], "seed_index": r["seed_index"],
                                     "fes": r["log"]["div_fes"]} |
                                    {k: r["log"][k] for k in DIV_KOLONLAR if k in r["log"]}))
    pd.DataFrame(satir).to_csv(out / "runs.csv", index=False)
    pd.concat(conv).to_csv(out / "convergence.csv.gz", index=False)
    if div:
        pd.concat(div).to_csv(out / "diversity.csv.gz", index=False)


if __name__ == "__main__":
    main()
