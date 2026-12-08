# E8 doğrulama — süre modeli ↔ tam plaka dilimleme

R4, e8_rect_v2 en iyi GA çözümü (tohum 1302298010, f = 104.84). Kuleli plakada her parça ilk rengine boyandı; model aynı renklerle hesaplandı (`python -m tools.e8_dogrula`).

| yazıcı | kule | parça | işlem | renk | model (sa) | slicer (sa) | hata % | değişim model / G-code |
|---|---|---|---|---|---|---|---|---|
| CC2 | hayır | 4 (4 figür) | Figur | 1 | 7.38 | 7.34 | 0.5 | 0 / 0 |
| CC2 | evet | 28 (0 figür) | Dekor | 2 | 25.44 | 25.12 | 1.3 | 250 / 250 |
| KOBRA_X | hayır | 8 (0 figür) | Dekor | 1 | 1.49 | 1.39 | 7.8 | 0 / 0 |
| KOBRA_X | evet | 21 (0 figür) | Dekor | 4 | 22.37 | 20.90 | 7.0 | 607 / 607 |
| KOBRA_X | evet | 11 (0 figür) | Dekor | 2 | 23.52 | 23.22 | 1.3 | 19 / 29 |
| U1 | hayır | 2 (0 figür) | Dekor | 1 | 0.42 | 0.42 | -0.5 | 0 / 0 |
| U1 | evet | 6 (0 figür) | Dekor | 3 | 7.05 | 6.90 | 2.1 | 229 / 228 |
| U1 | evet | 2 (2 figür) | Figur | 2 | 1.52 | 1.44 | 6.0 | 126 / 126 |

Tek profilli plakalarda ortalama mutlak hata %3.3, en büyük %7.8 (8 dilimleme). Karışık plakada (figür + dekor) model parçaları kendi profilleriyle toplar; slicer tek profil kullanır, iki profilin sonucu ayrı satırda.
