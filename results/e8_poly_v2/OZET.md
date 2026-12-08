# e8_poly_v2 — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | 57.2 | 1.188 | 56.64 | 55.59 | 59.5 | 16.23 | 13 | 19 | 3 | 77.85 | 12 | 0.06053 | 122.9 |
| R1-cakmaklik | SA | 59.25 | 1.879 | 59.11 | 56 | 66.22 | 16.03 | 11 | 22 | 3 | 77.85 | 12 | 0.06606 | 116.1 |
| R1-cakmaklik | GA-siparis | 67.33 | 0.9892 | 67.02 | 66.26 | 69.7 | 53 | 53 | 53 | 3 | 85.67 | 53 | 0.01315 | 109.2 |
| R2-anahtarlik | GA | 21.04 | 0.5713 | 20.94 | 19.84 | 22.12 | 13.63 | 12 | 15 | 3 | 25.28 | 15 | 0.1822 | 178.2 |
| R2-anahtarlik | SA | 20.61 | 0.4776 | 20.47 | 19.81 | 21.6 | 13.1 | 11 | 15 | 3 | 25.28 | 15 | 0.2663 | 159.8 |
| R2-anahtarlik | GA-siparis | 31.23 | 0.4333 | 31.2 | 30.47 | 31.93 | 55 | 55 | 55 | 3 | 35.24 | 55 | 0.0314 | 109.5 |
| R3-acacak | GA | 15.88 | 0.1744 | 15.92 | 15.6 | 16.22 | 13.43 | 12 | 15 | 3 | 15.7 | 12 | 0.1057 | 139 |
| R3-acacak | SA | 15.83 | 0.148 | 15.86 | 15.48 | 16.05 | 13.1 | 12 | 14 | 3 | 15.7 | 12 | 0.1203 | 128.2 |
| R3-acacak | GA-siparis | 21.78 | 0.05004 | 21.78 | 21.69 | 21.89 | 37 | 37 | 37 | 3 | 22.04 | 37 | 0.04406 | 89.98 |
| R4-karisik-siparis | GA | 111.1 | 3.627 | 111.5 | 103.7 | 120.3 | 28.53 | 23 | 34 | 6 | 136.4 | 29 | 0.13 | 285.9 |
| R4-karisik-siparis | SA | 113 | 4.61 | 113.1 | 104.4 | 125.6 | 27.8 | 24 | 32 | 6 | 136.4 | 29 | 0.1508 | 254.5 |
| R4-karisik-siparis | GA-siparis | 123.7 | 3.486 | 124.6 | 117.3 | 129.9 | 72.1 | 71 | 73 | 6 | 145 | 72 | 0.02105 | 168.1 |
| R5-buyuk-kafa | GA | 85.4 | 2.238 | 85.6 | 80.06 | 89.19 | 9.633 | 8 | 12 | 3 | 87.17 | 12 | 0.2828 | 124.2 |
| R5-buyuk-kafa | SA | 83.59 | 1.838 | 83.59 | 80.24 | 88.5 | 9.333 | 8 | 11 | 3 | 87.17 | 12 | 0.2878 | 119.1 |
| R5-buyuk-kafa | GA-siparis | 123.2 | 2.006 | 123.2 | 119.8 | 127.9 | 32.3 | 29 | 35 | 3 | 126.5 | 37 | 0.0899 | 75.97 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | SA | 16 | 3.148e-07 | 0.8422 | büyük | 3.148e-07 | GA daha iyi |
| R1-cakmaklik | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R1-cakmaklik | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |
| R2-anahtarlik | GA | SA | 108 | 0.009301 | 0.2756 | büyük | 0.009301 | SA daha iyi |
| R2-anahtarlik | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R2-anahtarlik | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |
| R3-acacak | GA | SA | 169 | 0.1981 | 0.425 | küçük | 0.1981 | fark yok (p_holm>=0.05) |
| R3-acacak | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R3-acacak | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |
| R4-karisik-siparis | GA | SA | 162 | 0.1519 | 0.6278 | küçük | 0.1519 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA | GA-siparis | 0 | 1.863e-09 | 0.9911 | büyük | 5.588e-09 | GA daha iyi |
| R4-karisik-siparis | SA | GA-siparis | 3 | 9.313e-09 | 0.9689 | büyük | 1.863e-08 | SA daha iyi |
| R5-buyuk-kafa | GA | SA | 85 | 0.001719 | 0.2633 | büyük | 0.001719 | SA daha iyi |
| R5-buyuk-kafa | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | GA daha iyi |
| R5-buyuk-kafa | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.588e-09 | SA daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA | sira_SA | sira_GA-siparis |
|---|---|---|---|---|---|---|
| R1-cakmaklik | 53.07 | 2.997e-12 | 30 | 1.133 | 1.867 | 3 |
| R2-anahtarlik | 46.67 | 7.353e-11 | 30 | 1.667 | 1.333 | 3 |
| R3-acacak | 45.6 | 1.253e-10 | 30 | 1.6 | 1.4 | 3 |
| R4-karisik-siparis | 42.47 | 6.005e-10 | 30 | 1.433 | 1.6 | 2.967 |
| R5-buyuk-kafa | 51.67 | 6.036e-12 | 30 | 1.833 | 1.167 | 3 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 7.600, p = 0.0224, 5 örnek; kontrol = en iyi ortalama sıra (SA).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| SA | 1.4 | nan | nan | nan | kontrol |
| GA | 1.6 | 0.3162 | 0.7518 | 0.7518 | fark yok (p_holm>=0.05) |
| GA-siparis | 3 | 2.53 | 0.01141 | 0.02282 | kontrolden kötü |
