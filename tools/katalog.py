"""Gerçek parça kataloğu: yerel kaynak listesindeki model dosyalarından anonim ayak izi kataloğu üretir.

Girdi  : data_local/kaynaklar.json  (git dışı)  [{"dosya": mutlak yol, "kategori": "CAK" | "ANH" | ...}, ...]
Çıktı  : data_local/katalog_kaynak.json (git dışı; katalog kimliği -> dosya, nesne sırası)
         instances/real/katalog.json     (repoya girer; yalnız kimlik, kategori, ölçü, çokgen)

Kullanım: python -m tools.katalog [--isci 4] [--sure 300]

Her dosya ayrı süreçte ve süre sınırıyla işlenir (çok büyük figür taramaları belleği zorlayabilir). Aynı
dosyadaki kopyalar (ölçü ve alan %1 içinde eşit) tek katalog öğesi olur. Ölçü süzgeci: 8 mm <= w, d,
uzun kenar <= 250 mm, h <= 250 mm (birim hatalı ya da tablaya sığmayan dosyalar dışarıda kalır).
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor, TimeoutError as Zaman
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
YEREL = KOK / "data_local"
CIKTI = KOK / "instances" / "real" / "katalog.json"
MAX_NESNE = 40           # daha çok nesneli proje dosyaları (kesilmiş parça yığınları) atlanır


def _isle(dosya: str) -> tuple[str, list | str]:
    import warnings
    warnings.filterwarnings("ignore")
    try:
        from tools.ayak_izi import ayni_parca, parcalar
        ps = parcalar(dosya)
        if len(ps) > MAX_NESNE:
            return dosya, f"{len(ps)} nesne (> {MAX_NESNE}), atlandı"
        tekil = []
        for p in ps:
            for t in tekil:
                if ayni_parca(t, p):
                    t["kopya"] += 1
                    break
            else:
                p["kopya"] = 1
                tekil.append(p)
        return dosya, tekil
    except Exception as e:                       # noqa: BLE001 — dosya bazında rapor
        return dosya, f"HATA {type(e).__name__}: {str(e)[:120]}"


def uygun(p: dict) -> bool:
    return 8 <= min(p["w"], p["d"]) and max(p["w"], p["d"]) <= 250 and 0.5 <= p["h"] <= 250


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--isci", type=int, default=4)
    ap.add_argument("--sure", type=int, default=300)
    a = ap.parse_args()
    kaynak = json.loads((YEREL / "kaynaklar.json").read_text(encoding="utf-8"))
    onbellek_yol = YEREL / "katalog_onbellek.json"
    onbellek = json.loads(onbellek_yol.read_text(encoding="utf-8")) if onbellek_yol.exists() else {}
    yap = [k["dosya"] for k in kaynak if k["dosya"] not in onbellek]
    print(f"{len(kaynak)} dosya, {len(yap)} işlenecek")
    ex = ProcessPoolExecutor(a.isci, mp_context=mp.get_context("spawn"), max_tasks_per_child=1)
    try:
        isler = {ex.submit(_isle, d): d for d in yap}
        for fut, d in isler.items():
            try:
                _, sonuc = fut.result(timeout=a.sure)
            except Zaman:
                sonuc = f"süre aşımı ({a.sure} s)"
            except Exception as e:               # noqa: BLE001 — süreç çöktü (bellek vb.)
                sonuc = f"HATA {type(e).__name__}"
            onbellek[d] = sonuc
            ozet = sonuc if isinstance(sonuc, str) else ", ".join(
                f"{p['w']:.0f}x{p['d']:.0f}x{p['h']:.0f}" + (f" ×{p['kopya']}" if p["kopya"] > 1 else "")
                for p in sonuc)
            print(f"  {Path(d).parent.name[:28]:28s} {Path(d).name[:34]:34s} {ozet[:110]}", flush=True)
            onbellek_yol.write_text(json.dumps(onbellek, ensure_ascii=False), encoding="utf-8")
    finally:
        # havuz kapanışında beklenmez: Windows'ta (spawn + max_tasks_per_child) kapanış takılabiliyor (2026-12-06)
        ex.shutdown(wait=False, cancel_futures=True)

    katalog, eslem, sayac = [], {}, {}
    for k in kaynak:
        sonuc = onbellek.get(k["dosya"])
        if not isinstance(sonuc, list):
            continue
        for j, p in enumerate(sonuc):
            if not uygun(p):
                continue
            kat = k["kategori"]
            sayac[kat] = sayac.get(kat, 0) + 1
            kid = f"K-{kat}-{sayac[kat]:03d}"
            katalog.append({"id": kid, "kategori": kat, "grup": None, "w": p["w"], "d": p["d"], "h": p["h"],
                            "area": p["area"], "poly": p["poly"]})
            eslem[kid] = {"dosya": k["dosya"], "nesne": j, "grup_anahtar": k["dosya"]}
    # aynı dosyadan gelen nesneler aynı "grup" (çok parçalı model: figür kafa+gövde+taban gibi)
    gruplar = {}
    for e in katalog:
        e["grup"] = gruplar.setdefault(eslem[e["id"]]["grup_anahtar"], f"G{len(gruplar) + 1:03d}")
    CIKTI.parent.mkdir(parents=True, exist_ok=True)
    CIKTI.write_text(json.dumps({"aciklama": "Anonim ayak izi kataloğu (tools/katalog.py). Çokgenler mm, sol-ön "
                                             "köşe orijinde, dosyadaki baskı yönünde XY izdüşümü (delikler dolu).",
                                 "parcalar": katalog}, ensure_ascii=False), encoding="utf-8")
    (YEREL / "katalog_kaynak.json").write_text(json.dumps(eslem, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"katalog: {len(katalog)} parça, {len(gruplar)} grup -> {CIKTI.relative_to(KOK)}; kategoriler {sayac}")


if __name__ == "__main__":
    main()
