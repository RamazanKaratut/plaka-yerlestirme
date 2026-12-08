"""Çok renkli baskıda silme kulesinin (prime / wipe tower) plaka üzerindeki ayak izini slicer komut satırıyla ölçer.

Yöntem (raporda "yasak bölge ölçümü"): yazıcının sistem profilleri `inherits` zinciri boyunca birleştirilir, üstüne
atölyenin işlem (process) profili konur; 4 küp 4 ayrı filamente atanıp komut satırından dilimlenir. G-code'da
``;TYPE:Prime tower`` (Orca türevlerinde kule tipi) olan ekstrüzyonların XY sınırları kule ayak izidir. Kuleden nesneye
uzanan uzun segmentler (> 40 mm) ayıklanır. İki farklı nesne yüksekliğinde ölçülür: ayak izi yükseklikten bağımsızsa
tek bir yasak dikdörtgen yeterlidir.

Kullanım (örnek):
    python tools/kule_olc.py --yazici CC2 --islem "<Slicer-Profilleri>/Yula-Dekor_ElegooCC2.json" --cikti results/kule/CC2

Müşteri verisi kullanmaz; yalnız üretici sistem profilleri ve atölyenin işlem profili (kule ayarı) okunur.
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import subprocess
from pathlib import Path

import numpy as np

YAZICILAR = {
    "U1": dict(exe=r"C:/Program Files/Snapmaker_Orca/snapmaker-orca.exe",
               profil=r"C:/Program Files/Snapmaker_Orca/resources/profiles", tercih="Snapmaker",
               makine="Snapmaker U1 (0.4 nozzle)", filament="Generic PLA @U1 0.4 nozzle"),
    "CC2": dict(exe=r"C:/Program Files/ElegooSlicer/elegoo-slicer.exe",
                profil=r"C:/Program Files/ElegooSlicer/resources/profiles/Elegoo", tercih="Elegoo",
                makine="Elegoo Centauri Carbon 2 0.4 nozzle", filament="Elegoo PLA @ECC2", girdi="3mf", sistem_yolu=True),
    "KOBRA_X": dict(exe=r"C:/Program Files/AnycubicSlicerNext/AnycubicSlicerNext.exe",
                    profil=r"C:/Program Files/AnycubicSlicerNext/resources/profiles/Anycubic", tercih="Anycubic",
                    makine="Anycubic Kobra X 0.4 nozzle", filament="Anycubic PLA @Anycubic Kobra X 0.4 nozzle"),
}
KULE_ANAHTAR = ("enable_prime_tower", "prime_tower_width", "prime_volume", "prime_tower_brim_width", "wipe_tower_x",
                "wipe_tower_y", "wipe_tower_rotation_angle", "wipe_tower_cone_angle", "printable_area",
                "bed_exclude_area", "printable_height")


def _oku(p: Path):
    return json.loads(p.read_text(encoding="utf-8-sig"))


def profil_dizini(kok: Path, tercih: str) -> dict[str, Path]:
    idx: dict[str, Path] = {}
    for f in kok.rglob("*.json"):
        try:
            v = _oku(f)
        except Exception:
            continue
        if isinstance(v, dict) and "name" in v:
            n = v["name"]
            if n not in idx or tercih in str(f.relative_to(kok)):
                idx[n] = f
    return idx


def duzlestir(v: dict, idx: dict[str, Path]) -> dict:
    zincir = [v]
    while zincir[-1].get("inherits"):
        zincir.append(_oku(idx[zincir[-1]["inherits"]]))
    out: dict = {}
    for c in reversed(zincir):
        out.update(c)
    out.pop("inherits", None)
    out["from"] = "system"
    return out


def kup_stl(yol: Path, a: float, h: float) -> None:
    """a × a × h kutu, ikili STL (12 üçgen). Merkez XY orijinde, taban z = 0."""
    x0, x1, z0, z1 = -a / 2, a / 2, 0.0, h
    V = np.array([[x, y, z] for z in (z0, z1) for y in (x0, x1) for x in (x0, x1)], dtype=np.float32)
    F = [(0, 2, 1), (1, 2, 3), (4, 5, 6), (5, 7, 6), (0, 1, 4), (1, 5, 4), (2, 6, 3), (3, 6, 7), (0, 4, 2), (2, 4, 6),
         (1, 3, 5), (3, 7, 5)]
    b = bytearray(80) + struct.pack("<I", len(F))
    for f in F:
        p = V[list(f)]
        nrm = np.cross(p[1] - p[0], p[2] - p[0]); nrm /= np.linalg.norm(nrm)
        b += struct.pack("<3f", *nrm) + p.astype("<f4").tobytes() + b"\0\0"
    yol.write_bytes(bytes(b))


def kup_3mf(yol: Path, a: float, h: float, cx: float, cy: float, proje_ek: dict | None = None,
            kod: tuple[str, ...] = ("4", "8", "0C", "1C")) -> None:
    """2 × 2 dizilmiş 4 küp (aralarında 15 mm), plaka ortasında. Tek nesne; her küpün üçgenleri ayrı filamente boyalı
    (Bambu/Orca çok renk boyama kodu paint_color: 1 → "4", 2 → "8", 3 → "0C", 4 → "1C"). ElegooSlicer nesne başına
    extruder bilgisini komut satırında okumadığı için atölyedeki boyalı 3MF'lerin biçimi kullanılır. ``kod`` küp başına
    boya kodudur; dördü aynı verilirse aynı geometri tek filamentle basılır (renk değişimi ölçümünde tek renk koşulu)."""
    import zipfile
    t = a / 2; s = a / 2 + 7.5
    F = [(0, 2, 1), (1, 2, 3), (4, 5, 6), (5, 7, 6), (0, 1, 4), (1, 5, 4), (2, 6, 3), (3, 6, 7), (0, 4, 2), (2, 4, 6),
         (1, 3, 5), (3, 7, 5)]
    vx, tr = [], []
    for k, (ox, oy) in enumerate(((-s, -s), (s, -s), (-s, s), (s, s))):
        b0 = len(vx)
        vx += [(ox + x, oy + y, z) for z in (0.0, h) for y in (-t, t) for x in (-t, t)]
        tr += [(b0 + i, b0 + j, b0 + m, kod[k]) for i, j, m in F]
    mesh = ("<mesh><vertices>" + "".join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x, y, z in vx) + "</vertices>"
            "<triangles>" + "".join(f'<triangle v1="{i}" v2="{j}" v3="{m}" paint_color="{c}"/>' for i, j, m, c in tr)
            + "</triangles></mesh>")
    ns = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
          'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
    bas = f'<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" {ns}>'
    nesne = (bas + '<metadata name="BambuStudio:3mfVersion">2</metadata><resources>'
             '<object id="1" p:UUID="00010000-81cb-4c03-9d28-80fed5dfa1dc" type="model">'
             f'{mesh}</object></resources><build/></model>')
    model = (bas + '<metadata name="BambuStudio:3mfVersion">2</metadata>'
             '<metadata name="BambuStudio:MmPaintingVersion">1</metadata><resources>'
             '<object id="2" p:UUID="00000001-61cb-4c03-9d28-80fed5dfa1dc" type="model"><components>'
             '<component p:path="/3D/Objects/object_1.model" objectid="1" '
             'p:UUID="00010000-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>'
             '</components></object></resources><build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">'
             '<item objectid="2" p:UUID="00000002-b1ec-4553-aec9-835e5b724bb4" '
             f'transform="1 0 0 0 1 0 0 0 1 {cx} {cy} 0" printable="1"/></build></model>')
    ayar = ('<?xml version="1.0" encoding="UTF-8"?><config><object id="2"><metadata key="name" value="kupler"/>'
            '<metadata key="extruder" value="1"/><part id="1" subtype="normal_part">'
            '<metadata key="name" value="kupler"/>'
            '<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/></part></object>'
            '<plate><metadata key="plater_id" value="1"/><metadata key="plater_name" value=""/>'
            '<metadata key="locked" value="false"/><model_instance><metadata key="object_id" value="2"/>'
            '<metadata key="instance_id" value="0"/><metadata key="identify_id" value="1"/></model_instance>'
            '</plate><assemble></assemble></config>')
    ct = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/'
          'content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.'
          'relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-'
          '3dmodel+xml"/></Types>')
    rel = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/'
           '2006/relationships"><Relationship Target="{}" Id="rel-1" Type="http://schemas.microsoft.'
           'com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(yol, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct); z.writestr("_rels/.rels", rel.format("/3D/3dmodel.model"))
        z.writestr("3D/_rels/3dmodel.model.rels", rel.format("/3D/Objects/object_1.model"))
        z.writestr("3D/3dmodel.model", model); z.writestr("3D/Objects/object_1.model", nesne)
        z.writestr("Metadata/model_settings.config", ayar)
        # Filament sayısını bu dosya bildirir; yoksa boya 1 filamente düşer ve kule oluşmaz.
        z.writestr("Metadata/project_settings.config", json.dumps(
            {"filament_colour": ["#FF0000FF", "#00FF00FF", "#0000FFFF", "#FFFFFFFF"], "filament_type": ["PLA"] * 4,
             "filament_minimal_purge_on_wipe_tower": ["15"] * 4, "filament_diameter": ["1.75"] * 4,
             # U1 ve Kobra X ölçümünde slicer'ların kullandığı varsayılan matris (renk değişimi başına 280 mm³ ×
             # makinenin flush çarpanı); karşılaştırılabilirlik için CC2'de de aynısı.
             "flush_volumes_matrix": [str(0 if i == j else 280) for i in range(4) for j in range(4)],
             "flush_volumes_vector": ["140"] * 8, "single_extruder_multi_material": "1", **(proje_ek or {})},
            indent=1))


def kule_izi(gcode: Path) -> dict:
    tip = None; x = y = z = 0.0; P = []
    for s in gcode.read_text(encoding="utf-8", errors="replace").splitlines():
        if s.startswith(";TYPE:"):
            tip = s[6:].strip(); continue
        if s[:3] in ("G1 ", "G0 ", "G2 ", "G3 "):
            m = dict(re.findall(r"([XYZE])(-?[\d.]+)", s.split(";")[0]))
            if "Z" in m: z = float(m["Z"])
            px, py = x, y
            x = float(m.get("X", x)); y = float(m.get("Y", y))
            if tip and "tower" in tip.lower() and "E" in m and float(m["E"]) > 0:
                P.append((px, py, x, y, z))
    if not P:
        return {"kule": False}
    P = np.array(P)
    L = np.hypot(P[:, 2] - P[:, 0], P[:, 3] - P[:, 1])
    Q = P[L <= 40]
    # Kafa değişiminden sonra nesnenin başında yapılan kısa "prime" hareketleri de bu tipte yazılabiliyor; kule,
    # 1 mm ızgarada ekstrüzyon uzunluğu en büyük olan bağlı bölgedir. Ayak izi = o bölgeye düşen segmentlerin sınırı.
    from scipy import ndimage
    mx = np.c_[(Q[:, 0] + Q[:, 2]) / 2, (Q[:, 1] + Q[:, 3]) / 2]
    Lq = np.hypot(Q[:, 2] - Q[:, 0], Q[:, 3] - Q[:, 1])
    o = np.floor(mx.min(0)) - 2
    ij = np.floor(mx - o).astype(int)
    H = np.zeros(ij.max(0) + 3)
    np.add.at(H, (ij[:, 0], ij[:, 1]), Lq)
    lab, nlab = ndimage.label(ndimage.binary_dilation(H > 0, iterations=2))
    kutle = ndimage.sum(H, lab, index=np.arange(1, nlab + 1))
    ana = int(np.argmax(kutle)) + 1
    K = Q[lab[ij[:, 0], ij[:, 1]] == ana]
    xs = np.r_[K[:, 0], K[:, 2]]; ys = np.r_[K[:, 1], K[:, 3]]
    return {"kule": True, "segment": int(len(P)), "uzun_ayiklanan": int((L > 40).sum()),
            "kume_sayisi": int(nlab), "kule_payi": round(float(kutle[ana - 1] / kutle.sum()), 4),
            "x": [round(float(xs.min()), 2), round(float(xs.max()), 2)],
            "y": [round(float(ys.min()), 2), round(float(ys.max()), 2)], "z_max": round(float(K[:, 4].max()), 2)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--yazici", required=True, choices=sorted(YAZICILAR))
    ap.add_argument("--islem", required=True, help="atölyenin işlem profili (json, inherits sistem profiline)")
    ap.add_argument("--cikti", required=True)
    ap.add_argument("--yukseklik", default="40,120")
    ap.add_argument("--girdi", choices=("stl", "3mf"), help="varsayılan yazıcıya göre; 3mf'de kule konumu "
                    "--ayar içindeki wipe_tower_x / wipe_tower_y (liste) ile proje ayarından verilir")
    ap.add_argument("--ayar", default="{}", help='işlem profiline ek ayar (json), ör. {"wipe_tower_y": "190"}')
    a = ap.parse_args()
    Y = YAZICILAR[a.yazici]
    out = Path(a.cikti).resolve(); out.mkdir(parents=True, exist_ok=True)
    idx = profil_dizini(Path(Y["profil"]), Y["tercih"])
    m = duzlestir(_oku(idx[Y["makine"]]), idx); m["type"] = "machine"
    p = duzlestir(_oku(Path(a.islem)), idx); p["type"] = "process"
    if Y.get("sistem_yolu"):
        p.update({"from": "User", "compatible_printers": [Y["makine"]], "compatible_printers_condition": ""})
    p.update(json.loads(a.ayar))
    f = duzlestir(_oku(idx[Y["filament"]]), idx); f["type"] = "filament"
    for ad, v in (("machine", m), ("process", p), ("filament", f)):
        (out / f"{ad}.json").write_text(json.dumps(v, indent=1), encoding="utf-8")
    ayar = {k: m.get(k, p.get(k)) for k in KULE_ANAHTAR}
    rapor = {"yazici": a.yazici, "islem": Path(a.islem).name, "girdi": a.girdi or Y.get("girdi", "stl"), "ek_ayar": json.loads(a.ayar), "ayar": ayar, "olcum": {}}
    for h in [float(t) for t in a.yukseklik.split(",")]:
        d = out / f"h{int(h)}"; d.mkdir(exist_ok=True)
        F = (out / "filament.json").as_posix()
        M = (out / "machine.json").as_posix()
        if Y.get("sistem_yolu"):
            # ElegooSlicer düzleştirilmiş makine/filament profiliyle çok filamentte çöküyor; sistem dosyası verilir.
            F = idx[Y["filament"]].as_posix(); M = idx[Y["makine"]].as_posix()
        cmd = [Y["exe"], "--load-settings", f"{M};{(out / 'process.json').as_posix()}",
               "--load-filaments", ";".join([F] * 4)]
        if (a.girdi or Y.get("girdi")) == "3mf":
            # ElegooSlicer --load-filament-ids ile çöküyor (0xC0000005); renk ataması 3MF içinden verilir.
            kup_3mf(d / "kupler.3mf", 25.0, h, float(m["printable_area"][2].split("x")[0]) / 2,
                    float(m["printable_area"][2].split("x")[1]) / 2,
                    # Anycubic 3MF yüklerken proje ayarında olmayan kuleyi kapatıyor: kule ayarları işlem
                    # profilinden aynen proje ayarına da yazılır (değer değişmez).
                    {**{k: p[k] for k in ("enable_prime_tower", "prime_tower_width", "prime_volume",
                                          "prime_tower_brim_width", "wipe_tower_wall_type", "wipe_tower_type",
                                          "wipe_tower_cone_angle", "flush_into_infill", "flush_into_objects")
                        if k in p},
                     **{k: v for k, v in json.loads(a.ayar).items() if k.startswith("wipe_tower_")}})
            cmd += ["--slice", "0", "--outputdir", d.as_posix(), "kupler.3mf"]
        else:
            stl = []
            for i in range(4):
                s = d / f"k{i + 1}.stl"; kup_stl(s, 25.0, h); stl.append(s.name)
            cmd += ["--load-filament-ids", "1,2,3,4", "--arrange", "1", "--slice", "0", "--outputdir", d.as_posix(),
                    *stl]
        with open(d / "log.txt", "w", encoding="utf-8") as lg:
            kod = subprocess.run(cmd, cwd=d, stdout=lg, stderr=subprocess.STDOUT, timeout=900).returncode
        g = sorted(d.glob("*.gcode"))
        r = {"cikis_kodu": kod, "gcode": g[0].name if g else None}
        if g:
            r.update(kule_izi(g[0]))
        rapor["olcum"][f"{int(h)}mm"] = r
        print(a.yazici, f"{int(h)} mm:", r)
    (out / "kule.json").write_text(json.dumps(rapor, indent=1, ensure_ascii=False), encoding="utf-8")
    print("ayar:", ayar)


if __name__ == "__main__":
    main()
