# e8_poly — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | 57.12 | 1.129 | 56.57 | 55.59 | 59.17 | 16.27 | 12 | 19 | 3 | 77.85 | 12 | 0.06937 | 107 |
| R1-cakmaklik | SA | 60 | 2.55 | 59.14 | 56.5 | 65.68 | 15.93 | 10 | 22 | 3 | 77.85 | 12 | 0.05786 | 102 |
| R1-cakmaklik | GA-siparis | 67.33 | 0.9892 | 67.02 | 66.26 | 69.7 | 53 | 53 | 53 | 3 | 85.67 | 53 | 0.01315 | 104.7 |
| R2-anahtarlik | GA | 20.81 | 0.6114 | 20.71 | 19.67 | 22.08 | 13.43 | 11 | 15 | 3 | 25.28 | 15 | 0.2325 | 175.1 |
| R2-anahtarlik | SA | 20.57 | 0.6436 | 20.59 | 19.41 | 22.07 | 12.93 | 11 | 15 | 3 | 25.28 | 15 | 0.265 | 157.9 |
| R2-anahtarlik | GA-siparis | 31.23 | 0.4333 | 31.2 | 30.47 | 31.93 | 55 | 55 | 55 | 3 | 35.24 | 55 | 0.0314 | 105.7 |
| R3-acacak | GA | 15.88 | 0.1744 | 15.92 | 15.6 | 16.22 | 13.43 | 12 | 15 | 3 | 15.7 | 12 | 0.1057 | 131.2 |
| R3-acacak | SA | 15.83 | 0.148 | 15.86 | 15.48 | 16.05 | 13.1 | 12 | 14 | 3 | 15.7 | 12 | 0.1203 | 121 |
| R3-acacak | GA-siparis | 21.78 | 0.05004 | 21.78 | 21.69 | 21.89 | 37 | 37 | 37 | 3 | 22.04 | 37 | 0.04406 | 88.05 |
| R4-karisik-siparis | GA | 108.4 | 3.394 | 109.5 | 100.6 | 115.7 | 21.57 | 19 | 28 | 5 | 145.6 | 21 | 0.08586 | 334.2 |
| R4-karisik-siparis | SA | 111 | 4.498 | 110.8 | 103.2 | 125.2 | 20.6 | 17 | 24 | 5 | 145.6 | 21 | 0.09715 | 391.5 |
| R4-karisik-siparis | GA-siparis | 123.7 | 3.486 | 124.6 | 117.3 | 129.9 | 72.1 | 71 | 73 | 5 | 145 | 72 | 0.02023 | 155.2 |
| R5-buyuk-kafa | GA | 84.95 | 2.455 | 84.87 | 80.68 | 90.07 | 9.467 | 8 | 11 | 2 | 87.17 | 12 | 0.1509 | 72.53 |
| R5-buyuk-kafa | SA | 82.44 | 1.581 | 82.45 | 79.39 | 86.02 | 8.833 | 7 | 11 | 2 | 87.17 | 12 | 0.1615 | 69 |
| R5-buyuk-kafa | GA-siparis | 123.2 | 2.006 | 123.2 | 119.8 | 127.9 | 32.3 | 29 | 35 | 2 | 126.5 | 37 | 0.05332 | 63.17 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | SA | 18 | 4.712e-07 | 0.8689 | büyük | 4.712e-07 | GA daha iyi |
| R1-cakmaklik | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R1-cakmaklik | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |
| R2-anahtarlik | GA | SA | 170 | 0.2054 | 0.4044 | küçük | 0.2054 | fark yok (p_holm>=0.05) |
| R2-anahtarlik | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R2-anahtarlik | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |
| R3-acacak | GA | SA | 169 | 0.1981 | 0.425 | küçük | 0.1981 | fark yok (p_holm>=0.05) |
| R3-acacak | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R3-acacak | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |
| R4-karisik-siparis | GA | SA | 109 | 0.009932 | 0.7 | orta | 0.009932 | GA daha iyi |
| R4-karisik-siparis | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R4-karisik-siparis | SA | GA-siparis | 1 | 3.725e-09 | 0.9778 | büyük | 7.451e-09 | SA daha iyi |
| R5-buyuk-kafa | GA | SA | 70 | 0.0004601 | 0.2089 | büyük | 0.0004601 | SA daha iyi |
| R5-buyuk-kafa | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R5-buyuk-kafa | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA | sira_SA | sira_GA-siparis |
|---|---|---|---|---|---|---|
| R1-cakmaklik | 56.27 | 6.051e-13 | 30 | 1.067 | 1.933 | 3 |
| R2-anahtarlik | 45.27 | 1.481e-10 | 30 | 1.567 | 1.433 | 3 |
| R3-acacak | 45.6 | 1.253e-10 | 30 | 1.6 | 1.4 | 3 |
| R4-karisik-siparis | 44.87 | 1.809e-10 | 30 | 1.3 | 1.733 | 2.967 |
| R5-buyuk-kafa | 48.27 | 3.304e-11 | 30 | 1.733 | 1.267 | 3 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 7.600, p = 0.0224, 5 örnek; kontrol = en iyi ortalama sıra (SA).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| SA | 1.4 | nan | nan | nan | kontrol |
| GA | 1.6 | 0.3162 | 0.7518 | 0.7518 | fark yok (p_holm>=0.05) |
| GA-siparis | 3 | 2.53 | 0.01141 | 0.02282 | kontrolden kötü |
