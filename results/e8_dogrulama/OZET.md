# E8 doğrulama — süre modeli ↔ tam plaka dilimleme

R4, e8_rect en iyi GA çözümü (tohum 3438576195, f = 103.00). Kuleli plakada her parça ilk rengine boyandı; model aynı renklerle hesaplandı (`python -m tools.e8_dogrula`).

| yazıcı | kule | parça | işlem | renk | model (sa) | slicer (sa) | hata % | değişim model / G-code |
|---|---|---|---|---|---|---|---|---|
| CC2 | hayır | 7 (0 figür) | Dekor | 1 | 6.54 | 6.59 | -0.7 | 0 / 0 |
| CC2 | evet | 12 (0 figür) | Dekor | 2 | 18.84 | 18.78 | 0.3 | 295 / 296 |
| KOBRA_X | hayır | 7 (0 figür) | Dekor | 1 | 5.95 | 5.59 | 6.4 | 0 / 0 |
| KOBRA_X | evet | 37 (11 figür) | Dekor (karışık) | 4 | 33.35 | — | — | 904 / — |
| KOBRA_X | evet | 37 (11 figür) | Figur (karışık) | 4 | 33.35 | — | — | 904 / — |
| KOBRA_X | evet | 17 (7 figür) | Dekor (karışık) | 3 | 12.07 | — | — | 181 / — |
| KOBRA_X | evet | 17 (7 figür) | Figur (karışık) | 3 | 12.07 | — | — | 181 / — |
| U1 | evet | 6 (1 figür) | Dekor (karışık) | 3 | 1.46 | 1.44 | 1.7 | 38 / 39 |
| U1 | evet | 6 (1 figür) | Figur (karışık) | 3 | 1.46 | 1.78 | -18.0 | 38 / 47 |
| U1 | evet | 4 (2 figür) | Dekor (karışık) | 2 | 22.68 | 18.68 | 21.5 | 10 / 12 |
| U1 | evet | 4 (2 figür) | Figur (karışık) | 2 | 22.68 | — | — | 10 / — |
- KOBRA_X plaka 8 (Dekor): dilimlenemedi — gcode path conflicts found between WipeTower and K-DIG-023_9
- KOBRA_X plaka 8 (Figur): dilimlenemedi — gcode path conflicts found between WipeTower and K-ANH-028_31
- KOBRA_X plaka 11 (Dekor): dilimlenemedi — gcode path conflicts found between WipeTower and K-ANH-034_13
- KOBRA_X plaka 11 (Figur): dilimlenemedi — gcode path conflicts found between WipeTower and K-ANH-034_14
- U1 plaka 19 (Figur): dilimlenemedi — gcode path conflicts found between K-DIG-070_3 and K-DIG-069_2

Tek profilli plakalarda ortalama mutlak hata %2.5, en büyük %6.4 (3 dilimleme). Karışık plakada (figür + dekor) model parçaları kendi profilleriyle toplar; slicer tek profil kullanır, iki profilin sonucu ayrı satırda.
