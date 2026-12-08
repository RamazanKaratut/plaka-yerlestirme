"""E8 adım 10 duyarlılık: R4'ün palet büyüklüğü 5 ve 8 olan renk varyantları (13 = asıl örnek).

Aynı geometri, sipariş ve tohum; yalnız palet ilk n renge daraltılır (tools.renk_ata.ata, palet_n).
Çıktı: instances/real/duyarlilik/R4-karisik-siparis_p{5,8}.json
Kullanım: python -m tools.e8_duyarlilik_hazirla
"""
from __future__ import annotations

import json

from tools.renk_ata import REAL, ata

ORNEK = "R4-karisik-siparis"
PALETLER = (5, 8)


def main() -> None:
    renk = {i: v["renk"] for i, v in json.loads((REAL / "sureler.json").read_text(encoding="utf-8"))["parcalar"].items()}
    hedef = REAL / "duyarlilik"
    hedef.mkdir(exist_ok=True)
    for n in PALETLER:
        veri = json.loads((REAL / f"{ORNEK}.json").read_text(encoding="utf-8"))
        for p in veri["parts"]:
            p.pop("renkler", None), p.pop("siparis", None)
        veri = ata(veri, renk, palet_n=n)
        veri["name"] = f"{ORNEK}_p{n}"
        (hedef / f"{ORNEK}_p{n}.json").write_text(json.dumps(veri, indent=1, ensure_ascii=False), encoding="utf-8")
        tek = {r[0] for p in veri["parts"] for r in p["renkler"] if len(r) == 1}
        print(f"{veri['name']}: palet {n}, tek renkli parçalarda {len(tek)} farklı renk")


if __name__ == "__main__":
    main()
