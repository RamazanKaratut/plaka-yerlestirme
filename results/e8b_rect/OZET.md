# e8b_rect — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | 120.8 | 1.49 | 120.4 | 118.6 | 126.7 | 18.93 | 17 | 23 | 3 | 153.2 | 12 | 0.03516 | 159.6 |
| R1-cakmaklik | SA | 122 | 2.237 | 121.1 | 119.3 | 126.7 | 18.17 | 15 | 22 | 3 | 153.2 | 12 | 0.05829 | 138.3 |
| R1-cakmaklik | GA-takma | 122.8 | 0.9376 | 122.7 | 121.3 | 126.4 | 18.6 | 17 | 21 | 3 | 152.5 | 12 | 0.0406 | 148.9 |
| R1-cakmaklik | GA-E8 | 57.25 | 1.265 | 56.82 | 55.59 | 60.33 | 16.77 | 14 | 19 | 3 | 77.85 | 12 | 0.06271 | 147.3 |
| R1-cakmaklik | GA-FIFO | 128.1 | 1.021 | 127.9 | 126.7 | 130.5 | 53 | 53 | 53 | 3 | 149.2 | 53 | 0.07088 | 157.1 |
| R2-anahtarlik | GA | 76.32 | 0.6071 | 76.44 | 75.3 | 77.4 | 14.17 | 12 | 16 | 3 | 80.84 | 15 | 0.1332 | 145.6 |
| R2-anahtarlik | SA | 75.74 | 0.6563 | 75.86 | 74.52 | 76.99 | 13.67 | 12 | 16 | 3 | 80.84 | 15 | 0.118 | 128.6 |
| R2-anahtarlik | GA-takma | 76.69 | 0.5837 | 76.6 | 75.34 | 78.32 | 14.33 | 13 | 16 | 3 | 82.06 | 15 | 0.312 | 152.8 |
| R2-anahtarlik | GA-E8 | 20.76 | 0.4543 | 20.77 | 19.94 | 22.03 | 13.27 | 11 | 15 | 3 | 25.28 | 15 | 0.3404 | 164.7 |
| R2-anahtarlik | GA-FIFO | 88.09 | 0.9007 | 88.09 | 85.96 | 89.86 | 55 | 55 | 55 | 3 | 91.41 | 55 | 0.04869 | 160.3 |
| R3-acacak | GA | 42.77 | 0.14 | 42.77 | 42.5 | 43.12 | 13.53 | 12 | 15 | 5 | 43 | 12 | 0.303 | 100.3 |
| R3-acacak | SA | 42.7 | 0.1406 | 42.71 | 42.43 | 43 | 13.47 | 12 | 14 | 5 | 43 | 12 | 0.276 | 104.6 |
| R3-acacak | GA-takma | 42.98 | 0.1411 | 42.98 | 42.76 | 43.39 | 14.17 | 13 | 16 | 5 | 42.86 | 12 | 0.1759 | 150.3 |
| R3-acacak | GA-E8 | 15.89 | 0.1651 | 15.92 | 15.57 | 16.28 | 13.57 | 12 | 15 | 5 | 15.7 | 12 | 0.1829 | 144.7 |
| R3-acacak | GA-FIFO | 48.16 | 0.1373 | 48.15 | 47.99 | 48.64 | 37 | 37 | 37 | 5 | 48.33 | 37 | 0.09485 | 160.7 |
| R4-karisik-siparis | GA | 187.9 | 4.39 | 186.6 | 181.1 | 198.2 | 30.1 | 26 | 33 | 7 | 284.9 | 29 | 0.08184 | 221.6 |
| R4-karisik-siparis | SA | 185.7 | 4.021 | 184.7 | 180.2 | 200.3 | 29.63 | 25 | 32 | 7 | 284.9 | 29 | 0.08492 | 194.4 |
| R4-karisik-siparis | GA-takma | 196.4 | 3.442 | 195.9 | 188.2 | 202.7 | 32.33 | 29 | 37 | 7 | 269.1 | 29 | 0.04806 | 237.4 |
| R4-karisik-siparis | GA-E8 | 111.3 | 3.674 | 111.4 | 104.8 | 118 | 28.57 | 26 | 31 | 7 | 140 | 29 | 0.1782 | 220.3 |
| R4-karisik-siparis | GA-FIFO | 213.4 | 1.972 | 213.1 | 210 | 218 | 71.27 | 71 | 72 | 7 | 275.4 | 72 | 0.07893 | 219.1 |
| R5-buyuk-kafa | GA | 104.5 | 2.328 | 104.4 | 100.6 | 108.8 | 9.967 | 8 | 12 | 4 | 108.2 | 12 | 0.3152 | 90.32 |
| R5-buyuk-kafa | SA | 101.9 | 1.995 | 101.7 | 98 | 105.4 | 9.8 | 8 | 12 | 4 | 108.2 | 12 | 0.3342 | 72.24 |
| R5-buyuk-kafa | GA-takma | 104.5 | 2.628 | 104.6 | 98.94 | 111.8 | 9.9 | 8 | 12 | 4 | 107.8 | 12 | 0.3598 | 80.02 |
| R5-buyuk-kafa | GA-E8 | 84.94 | 2.003 | 84.46 | 81.21 | 89.95 | 9.3 | 8 | 11 | 4 | 87.17 | 12 | 0.4127 | 80.87 |
| R5-buyuk-kafa | GA-FIFO | 147.1 | 2.797 | 147.3 | 143 | 153.7 | 31.47 | 29 | 36 | 4 | 154.4 | 37 | 0.1644 | 101.3 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | SA | 83 | 0.001457 | 0.6667 | orta | 0.002915 | GA daha iyi |
| R1-cakmaklik | GA | GA-takma | 33 | 5.974e-06 | 0.9056 | büyük | 1.792e-05 | GA daha iyi |
| R1-cakmaklik | GA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R1-cakmaklik | GA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA daha iyi |
| R1-cakmaklik | SA | GA-takma | 138 | 0.05226 | 0.7467 | büyük | 0.05226 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | SA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R1-cakmaklik | SA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | SA daha iyi |
| R1-cakmaklik | GA-takma | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R1-cakmaklik | GA-takma | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-takma daha iyi |
| R1-cakmaklik | GA-E8 | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R2-anahtarlik | GA | SA | 94 | 0.003475 | 0.2611 | büyük | 0.00695 | SA daha iyi |
| R2-anahtarlik | GA | GA-takma | 113 | 0.01283 | 0.66 | orta | 0.01283 | GA daha iyi |
| R2-anahtarlik | GA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R2-anahtarlik | GA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA daha iyi |
| R2-anahtarlik | SA | GA-takma | 40 | 1.598e-05 | 0.8633 | büyük | 4.793e-05 | SA daha iyi |
| R2-anahtarlik | SA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R2-anahtarlik | SA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | SA daha iyi |
| R2-anahtarlik | GA-takma | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R2-anahtarlik | GA-takma | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-takma daha iyi |
| R2-anahtarlik | GA-E8 | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R3-acacak | GA | SA | 142 | 0.06356 | 0.3633 | küçük | 0.06356 | fark yok (p_holm>=0.05) |
| R3-acacak | GA | GA-takma | 34 | 6.918e-06 | 0.8656 | büyük | 1.384e-05 | GA daha iyi |
| R3-acacak | GA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R3-acacak | GA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA daha iyi |
| R3-acacak | SA | GA-takma | 13 | 1.639e-07 | 0.9256 | büyük | 4.917e-07 | SA daha iyi |
| R3-acacak | SA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R3-acacak | SA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | SA daha iyi |
| R3-acacak | GA-takma | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R3-acacak | GA-takma | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-takma daha iyi |
| R3-acacak | GA-E8 | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R4-karisik-siparis | GA | SA | 128 | 0.03098 | 0.3467 | orta | 0.03098 | SA daha iyi |
| R4-karisik-siparis | GA | GA-takma | 9 | 6.147e-08 | 0.93 | büyük | 1.229e-07 | GA daha iyi |
| R4-karisik-siparis | GA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R4-karisik-siparis | GA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA daha iyi |
| R4-karisik-siparis | SA | GA-takma | 2 | 5.588e-09 | 0.9678 | büyük | 1.863e-08 | SA daha iyi |
| R4-karisik-siparis | SA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R4-karisik-siparis | SA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | SA daha iyi |
| R4-karisik-siparis | GA-takma | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R4-karisik-siparis | GA-takma | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-takma daha iyi |
| R4-karisik-siparis | GA-E8 | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R5-buyuk-kafa | GA | SA | 30 | 3.79e-06 | 0.2067 | büyük | 1.137e-05 | SA daha iyi |
| R5-buyuk-kafa | GA | GA-takma | 231 | 0.9838 | 0.5089 | ihmal edilebilir | 0.9838 | fark yok (p_holm>=0.05) |
| R5-buyuk-kafa | GA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R5-buyuk-kafa | GA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA daha iyi |
| R5-buyuk-kafa | SA | GA-takma | 42 | 2.08e-05 | 0.7922 | büyük | 4.16e-05 | SA daha iyi |
| R5-buyuk-kafa | SA | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R5-buyuk-kafa | SA | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | SA daha iyi |
| R5-buyuk-kafa | GA-takma | GA-E8 | 0 | 1.863e-09 | 0 | büyük | 1.863e-08 | GA-E8 daha iyi |
| R5-buyuk-kafa | GA-takma | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-takma daha iyi |
| R5-buyuk-kafa | GA-E8 | GA-FIFO | 0 | 1.863e-09 | 1 | büyük | 1.863e-08 | GA-E8 daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA | sira_SA | sira_GA-takma | sira_GA-E8 | sira_GA-FIFO |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | 106.2 | 4.794e-22 | 30 | 2.333 | 3.033 | 3.633 | 1 | 5 |
| R2-anahtarlik | 103.3 | 1.969e-21 | 30 | 2.967 | 2.467 | 3.567 | 1 | 5 |
| R3-acacak | 106.9 | 3.323e-22 | 30 | 2.733 | 2.5 | 3.767 | 1 | 5 |
| R4-karisik-siparis | 111.4 | 3.683e-23 | 30 | 2.733 | 2.367 | 3.9 | 1 | 5 |
| R5-buyuk-kafa | 103.4 | 1.869e-21 | 30 | 3.4 | 2.367 | 3.233 | 1 | 5 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 19.360, p = 0.000668, 5 örnek; kontrol = en iyi ortalama sıra (GA-E8).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| GA-E8 | 1 | nan | nan | nan | kontrol |
| SA | 2.2 | 1.2 | 0.2301 | 0.2301 | fark yok (p_holm>=0.05) |
| GA | 2.8 | 1.8 | 0.07186 | 0.1437 | fark yok (p_holm>=0.05) |
| GA-takma | 4 | 3 | 0.0027 | 0.008099 | kontrolden kötü |
| GA-FIFO | 5 | 4 | 6.334e-05 | 0.0002534 | kontrolden kötü |
