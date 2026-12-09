# e8_rect_v2 — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | 57.25 | 1.265 | 56.82 | 55.59 | 60.33 | 16.77 | 14 | 19 | 3 | 77.85 | 12 | 0.06271 | 152.4 |
| R1-cakmaklik | SA | 59.74 | 2.835 | 59.41 | 56.11 | 65.27 | 16.77 | 11 | 21 | 3 | 77.85 | 12 | 0.07111 | 134.2 |
| R1-cakmaklik | RS | 64.77 | 0.999 | 64.99 | 62.31 | 66.71 | 20.8 | 17 | 26 | 3 | 77.85 | 12 | 0.06864 | 136.2 |
| R1-cakmaklik | GA-siparis | 67.23 | 0.981 | 66.9 | 65.46 | 69.51 | 53 | 53 | 53 | 3 | 85.67 | 53 | 0.02126 | 158.1 |
| R1-cakmaklik | GA-tek-CC2 | 254.3 | 0.2136 | 254.4 | 253.2 | 254.4 | 8 | 8 | 8 | 3 | 257.1 | 8 | 0.1638 | 167 |
| R1-cakmaklik | GA-tek-KOBRA_X | 200.7 | 0.2306 | 200.8 | 200.2 | 200.8 | 7.167 | 7 | 8 | 3 | 203.2 | 8 | 0.1974 | 159.8 |
| R1-cakmaklik | GA-tek-U1 | 148.8 | 0 | 148.8 | 148.8 | 148.8 | 7 | 7 | 7 | 3 | 150.6 | 8 | 0.1494 | 162.7 |
| R1-cakmaklik | BRKGA | 56.81 | 0.8229 | 56.57 | 55.68 | 59.12 | 17.13 | 13 | 20 | 3 | 77.85 | 12 | 0.06608 | 142.7 |
| R2-anahtarlik | GA | 20.76 | 0.4543 | 20.77 | 19.94 | 22.03 | 13.27 | 11 | 15 | 3 | 25.28 | 15 | 0.3404 | 144.4 |
| R2-anahtarlik | SA | 20.66 | 0.6735 | 20.72 | 19.35 | 22.03 | 13 | 11 | 15 | 3 | 25.28 | 15 | 0.3714 | 125.2 |
| R2-anahtarlik | RS | 25.09 | 0.3862 | 25.09 | 24.35 | 25.88 | 18.13 | 16 | 21 | 3 | 25.28 | 15 | 0.212 | 136.3 |
| R2-anahtarlik | GA-siparis | 31.24 | 0.4202 | 31.25 | 30.2 | 32.19 | 55 | 55 | 55 | 3 | 35.24 | 55 | 0.04152 | 151.3 |
| R2-anahtarlik | GA-tek-CC2 | 48.33 | 1.148 | 47.63 | 46.9 | 50.14 | 12.07 | 10 | 13 | 3 | 54.19 | 14 | 0.7327 | 169.9 |
| R2-anahtarlik | GA-tek-KOBRA_X | 47.19 | 0.6629 | 47.19 | 46.17 | 48.02 | 12.07 | 11 | 13 | 3 | 48.21 | 14 | 0.7174 | 162 |
| R2-anahtarlik | GA-tek-U1 | 45.04 | 0.1897 | 45.01 | 44.62 | 45.59 | 11.03 | 10 | 12 | 3 | 47.66 | 13 | 0.6468 | 166.4 |
| R2-anahtarlik | BRKGA | 21.1 | 0.5692 | 21.04 | 19.96 | 22.46 | 13.73 | 12 | 16 | 3 | 25.28 | 15 | 0.3185 | 136.9 |
| R3-acacak | GA | 15.89 | 0.1651 | 15.92 | 15.57 | 16.28 | 13.57 | 12 | 15 | 5 | 15.7 | 12 | 0.1829 | 88.63 |
| R3-acacak | SA | 15.86 | 0.1465 | 15.88 | 15.54 | 16.13 | 13.27 | 12 | 14 | 5 | 15.7 | 12 | 0.1961 | 73.26 |
| R3-acacak | RS | 17.21 | 0.2271 | 17.26 | 16.61 | 17.57 | 16.7 | 15 | 18 | 5 | 15.7 | 12 | 0.1783 | 78.71 |
| R3-acacak | GA-siparis | 21.77 | 0.06264 | 21.77 | 21.64 | 21.89 | 37 | 37 | 37 | 5 | 22.04 | 37 | 0.07166 | 94.35 |
| R3-acacak | GA-tek-CC2 | 33.14 | 0 | 33.14 | 33.14 | 33.14 | 12 | 12 | 12 | 5 | 33.43 | 13 | 0.1756 | 103.7 |
| R3-acacak | GA-tek-KOBRA_X | 32.49 | 0 | 32.49 | 32.49 | 32.49 | 12 | 12 | 12 | 5 | 32.49 | 12 | 0.1696 | 96.22 |
| R3-acacak | GA-tek-U1 | 31.02 | 7.227e-15 | 31.02 | 31.02 | 31.02 | 12 | 12 | 12 | 5 | 31.02 | 12 | 0.157 | 96.59 |
| R3-acacak | BRKGA | 15.95 | 0.2062 | 15.94 | 15.53 | 16.43 | 13.8 | 12 | 15 | 5 | 15.7 | 12 | 0.2151 | 84.46 |
| R4-karisik-siparis | GA | 111.3 | 3.674 | 111.4 | 104.8 | 118 | 28.57 | 26 | 31 | 7 | 140 | 29 | 0.1782 | 212.6 |
| R4-karisik-siparis | SA | 114.5 | 4.299 | 113.5 | 108.9 | 127.4 | 27.9 | 25 | 32 | 7 | 140 | 29 | 0.2498 | 186.6 |
| R4-karisik-siparis | RS | 130.2 | 2.312 | 130.5 | 123.7 | 133.8 | 34.77 | 30 | 39 | 7 | 140 | 29 | 0.2562 | 195.4 |
| R4-karisik-siparis | GA-siparis | 123.6 | 3.545 | 123.7 | 118.5 | 133.4 | 72.17 | 71 | 74 | 7 | 145 | 72 | 0.02989 | 210.6 |
| R4-karisik-siparis | GA-tek-CC2 | 586.2 | 1.027 | 586.4 | 582.4 | 587.6 | 21.17 | 20 | 22 | 7 | 621.5 | 21 | 0.5918 | 262.4 |
| R4-karisik-siparis | GA-tek-KOBRA_X | 408.3 | 0.8095 | 408.4 | 405.9 | 409 | 21.03 | 20 | 22 | 7 | 429.2 | 20 | 0.572 | 258.5 |
| R4-karisik-siparis | GA-tek-U1 | 235.8 | 0.3583 | 235.8 | 235 | 236.6 | 19.83 | 19 | 21 | 7 | 242.6 | 20 | 0.4667 | 263.6 |
| R4-karisik-siparis | BRKGA | 108.7 | 2.041 | 108.5 | 105 | 114.2 | 29.2 | 26 | 35 | 7 | 140 | 29 | 0.1135 | 216 |
| R5-buyuk-kafa | GA | 84.94 | 2.003 | 84.46 | 81.21 | 89.95 | 9.3 | 8 | 11 | 4 | 87.17 | 12 | 0.4127 | 82.94 |
| R5-buyuk-kafa | SA | 83.43 | 1.958 | 83.4 | 79.44 | 87.8 | 9.267 | 7 | 11 | 4 | 87.17 | 12 | 0.4249 | 71.6 |
| R5-buyuk-kafa | RS | 102.4 | 2.108 | 103 | 98.01 | 105.2 | 14.2 | 11 | 16 | 4 | 87.17 | 12 | 0.2397 | 74.44 |
| R5-buyuk-kafa | GA-siparis | 123 | 2.192 | 122.9 | 119.4 | 127.1 | 32.07 | 29 | 35 | 4 | 126.5 | 37 | 0.1361 | 98.41 |
| R5-buyuk-kafa | GA-tek-CC2 | 392.5 | 0.625 | 392.6 | 391.8 | 395 | 6.967 | 6 | 8 | 4 | 405.4 | 8 | 0.4486 | 87.13 |
| R5-buyuk-kafa | GA-tek-KOBRA_X | 264.8 | 0.3894 | 264.6 | 264.6 | 266 | 6.4 | 6 | 7 | 4 | 273.6 | 8 | 0.4453 | 86.8 |
| R5-buyuk-kafa | GA-tek-U1 | 156.5 | 0 | 156.5 | 156.5 | 156.5 | 6 | 6 | 6 | 4 | 159.2 | 7 | 0.4041 | 83.41 |
| R5-buyuk-kafa | BRKGA | 85.56 | 1.979 | 85.64 | 81.45 | 89.25 | 9.967 | 8 | 12 | 4 | 87.17 | 12 | 0.359 | 80.93 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | SA | 54 | 8.857e-05 | 0.7856 | büyük | 0.0001771 | GA daha iyi |
| R1-cakmaklik | GA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R1-cakmaklik | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R1-cakmaklik | GA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R1-cakmaklik | GA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R1-cakmaklik | GA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R1-cakmaklik | GA | BRKGA | 156 | 0.1191 | 0.4222 | küçük | 0.1191 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | SA | RS | 6 | 2.608e-08 | 0.94 | büyük | 3.39e-07 | SA daha iyi |
| R1-cakmaklik | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R1-cakmaklik | SA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R1-cakmaklik | SA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R1-cakmaklik | SA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R1-cakmaklik | SA | BRKGA | 25 | 1.684e-06 | 0.1422 | büyük | 1.515e-05 | BRKGA daha iyi |
| R1-cakmaklik | RS | GA-siparis | 0 | 1.863e-09 | 0.9844 | büyük | 5.215e-08 | RS daha iyi |
| R1-cakmaklik | RS | GA-tek-CC2 | 0 | 1.733e-06 | 1 | büyük | 1.515e-05 | RS daha iyi |
| R1-cakmaklik | RS | GA-tek-KOBRA_X | 0 | 1.733e-06 | 1 | büyük | 1.515e-05 | RS daha iyi |
| R1-cakmaklik | RS | GA-tek-U1 | 0 | 1.733e-06 | 1 | büyük | 1.515e-05 | RS daha iyi |
| R1-cakmaklik | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R1-cakmaklik | GA-siparis | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R1-cakmaklik | GA-siparis | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R1-cakmaklik | GA-siparis | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R1-cakmaklik | GA-siparis | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R1-cakmaklik | GA-tek-CC2 | GA-tek-KOBRA_X | 0 | 3.298e-07 | 0 | büyük | 3.298e-06 | GA-tek-KOBRA_X daha iyi |
| R1-cakmaklik | GA-tek-CC2 | GA-tek-U1 | 0 | 6.799e-08 | 0 | büyük | 8.159e-07 | GA-tek-U1 daha iyi |
| R1-cakmaklik | GA-tek-CC2 | BRKGA | 0 | 1.733e-06 | 0 | büyük | 1.515e-05 | BRKGA daha iyi |
| R1-cakmaklik | GA-tek-KOBRA_X | GA-tek-U1 | 0 | 2.572e-07 | 0 | büyük | 2.829e-06 | GA-tek-U1 daha iyi |
| R1-cakmaklik | GA-tek-KOBRA_X | BRKGA | 0 | 1.733e-06 | 0 | büyük | 1.515e-05 | BRKGA daha iyi |
| R1-cakmaklik | GA-tek-U1 | BRKGA | 0 | 1.733e-06 | 0 | büyük | 1.515e-05 | BRKGA daha iyi |
| R2-anahtarlik | GA | SA | 211 | 0.6702 | 0.45 | ihmal edilebilir | 0.6702 | fark yok (p_holm>=0.05) |
| R2-anahtarlik | GA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R2-anahtarlik | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R2-anahtarlik | GA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R2-anahtarlik | GA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R2-anahtarlik | GA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R2-anahtarlik | GA | BRKGA | 105 | 0.007612 | 0.69 | orta | 0.02284 | GA daha iyi |
| R2-anahtarlik | SA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R2-anahtarlik | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R2-anahtarlik | SA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R2-anahtarlik | SA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R2-anahtarlik | SA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R2-anahtarlik | SA | BRKGA | 116 | 0.01546 | 0.6867 | orta | 0.03092 | SA daha iyi |
| R2-anahtarlik | RS | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R2-anahtarlik | RS | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R2-anahtarlik | RS | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R2-anahtarlik | RS | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R2-anahtarlik | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R2-anahtarlik | GA-siparis | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R2-anahtarlik | GA-siparis | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R2-anahtarlik | GA-siparis | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R2-anahtarlik | GA-siparis | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R2-anahtarlik | GA-tek-CC2 | GA-tek-KOBRA_X | 55 | 9.903e-05 | 0.27 | büyük | 0.0003961 | GA-tek-KOBRA_X daha iyi |
| R2-anahtarlik | GA-tek-CC2 | GA-tek-U1 | 0 | 1.732e-06 | 0 | büyük | 1.039e-05 | GA-tek-U1 daha iyi |
| R2-anahtarlik | GA-tek-CC2 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R2-anahtarlik | GA-tek-KOBRA_X | GA-tek-U1 | 0 | 1.732e-06 | 0 | büyük | 1.039e-05 | GA-tek-U1 daha iyi |
| R2-anahtarlik | GA-tek-KOBRA_X | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R2-anahtarlik | GA-tek-U1 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R3-acacak | GA | SA | 199 | 0.5028 | 0.4311 | küçük | 0.5028 | fark yok (p_holm>=0.05) |
| R3-acacak | GA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R3-acacak | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R3-acacak | GA | GA-tek-CC2 | 0 | 1.733e-06 | 1 | büyük | 1.04e-05 | GA daha iyi |
| R3-acacak | GA | GA-tek-KOBRA_X | 0 | 1.733e-06 | 1 | büyük | 1.04e-05 | GA daha iyi |
| R3-acacak | GA | GA-tek-U1 | 0 | 1.733e-06 | 1 | büyük | 1.04e-05 | GA daha iyi |
| R3-acacak | GA | BRKGA | 132 | 0.03842 | 0.5767 | küçük | 0.1153 | fark yok (p_holm>=0.05) |
| R3-acacak | SA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R3-acacak | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R3-acacak | SA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R3-acacak | SA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R3-acacak | SA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R3-acacak | SA | BRKGA | 152 | 0.1004 | 0.6367 | küçük | 0.2008 | fark yok (p_holm>=0.05) |
| R3-acacak | RS | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R3-acacak | RS | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R3-acacak | RS | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R3-acacak | RS | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R3-acacak | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R3-acacak | GA-siparis | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R3-acacak | GA-siparis | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R3-acacak | GA-siparis | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R3-acacak | GA-siparis | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R3-acacak | GA-tek-CC2 | GA-tek-KOBRA_X | 0 | 4.32e-08 | 0 | büyük | 3.888e-07 | GA-tek-KOBRA_X daha iyi |
| R3-acacak | GA-tek-CC2 | GA-tek-U1 | 0 | 4.32e-08 | 0 | büyük | 3.888e-07 | GA-tek-U1 daha iyi |
| R3-acacak | GA-tek-CC2 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R3-acacak | GA-tek-KOBRA_X | GA-tek-U1 | 0 | 4.32e-08 | 0 | büyük | 3.888e-07 | GA-tek-U1 daha iyi |
| R3-acacak | GA-tek-KOBRA_X | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R3-acacak | GA-tek-U1 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R4-karisik-siparis | GA | SA | 73 | 0.0006084 | 0.7089 | orta | 0.001217 | GA daha iyi |
| R4-karisik-siparis | GA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R4-karisik-siparis | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R4-karisik-siparis | GA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R4-karisik-siparis | GA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R4-karisik-siparis | GA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R4-karisik-siparis | GA | BRKGA | 84 | 0.001583 | 0.2711 | büyük | 0.001583 | BRKGA daha iyi |
| R4-karisik-siparis | SA | RS | 0 | 1.863e-09 | 0.9956 | büyük | 5.215e-08 | SA daha iyi |
| R4-karisik-siparis | SA | GA-siparis | 16 | 3.148e-07 | 0.9267 | büyük | 1.889e-06 | SA daha iyi |
| R4-karisik-siparis | SA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R4-karisik-siparis | SA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R4-karisik-siparis | SA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R4-karisik-siparis | SA | BRKGA | 2 | 5.588e-09 | 0.07 | büyük | 5.215e-08 | BRKGA daha iyi |
| R4-karisik-siparis | RS | GA-siparis | 12 | 1.304e-07 | 0.06778 | büyük | 9.127e-07 | GA-siparis daha iyi |
| R4-karisik-siparis | RS | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R4-karisik-siparis | RS | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R4-karisik-siparis | RS | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R4-karisik-siparis | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R4-karisik-siparis | GA-siparis | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R4-karisik-siparis | GA-siparis | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R4-karisik-siparis | GA-siparis | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R4-karisik-siparis | GA-siparis | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R4-karisik-siparis | GA-tek-CC2 | GA-tek-KOBRA_X | 0 | 1.733e-06 | 0 | büyük | 8.623e-06 | GA-tek-KOBRA_X daha iyi |
| R4-karisik-siparis | GA-tek-CC2 | GA-tek-U1 | 0 | 1.729e-06 | 0 | büyük | 8.623e-06 | GA-tek-U1 daha iyi |
| R4-karisik-siparis | GA-tek-CC2 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R4-karisik-siparis | GA-tek-KOBRA_X | GA-tek-U1 | 0 | 1.725e-06 | 0 | büyük | 8.623e-06 | GA-tek-U1 daha iyi |
| R4-karisik-siparis | GA-tek-KOBRA_X | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R4-karisik-siparis | GA-tek-U1 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R5-buyuk-kafa | GA | SA | 99 | 0.005013 | 0.2989 | orta | 0.01003 | SA daha iyi |
| R5-buyuk-kafa | GA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R5-buyuk-kafa | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R5-buyuk-kafa | GA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R5-buyuk-kafa | GA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R5-buyuk-kafa | GA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA daha iyi |
| R5-buyuk-kafa | GA | BRKGA | 168 | 0.1909 | 0.6111 | küçük | 0.1909 | fark yok (p_holm>=0.05) |
| R5-buyuk-kafa | SA | RS | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R5-buyuk-kafa | SA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R5-buyuk-kafa | SA | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R5-buyuk-kafa | SA | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R5-buyuk-kafa | SA | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | SA daha iyi |
| R5-buyuk-kafa | SA | BRKGA | 58 | 0.0001374 | 0.7844 | büyük | 0.0004122 | SA daha iyi |
| R5-buyuk-kafa | RS | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R5-buyuk-kafa | RS | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R5-buyuk-kafa | RS | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R5-buyuk-kafa | RS | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | RS daha iyi |
| R5-buyuk-kafa | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R5-buyuk-kafa | GA-siparis | GA-tek-CC2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R5-buyuk-kafa | GA-siparis | GA-tek-KOBRA_X | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R5-buyuk-kafa | GA-siparis | GA-tek-U1 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-siparis daha iyi |
| R5-buyuk-kafa | GA-siparis | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R5-buyuk-kafa | GA-tek-CC2 | GA-tek-KOBRA_X | 0 | 1.537e-06 | 0 | büyük | 6.149e-06 | GA-tek-KOBRA_X daha iyi |
| R5-buyuk-kafa | GA-tek-CC2 | GA-tek-U1 | 0 | 9.932e-07 | 0 | büyük | 5.269e-06 | GA-tek-U1 daha iyi |
| R5-buyuk-kafa | GA-tek-CC2 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R5-buyuk-kafa | GA-tek-KOBRA_X | GA-tek-U1 | 0 | 8.782e-07 | 0 | büyük | 5.269e-06 | GA-tek-U1 daha iyi |
| R5-buyuk-kafa | GA-tek-KOBRA_X | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |
| R5-buyuk-kafa | GA-tek-U1 | BRKGA | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | BRKGA daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA | sira_SA | sira_RS | sira_GA-siparis | sira_GA-tek-CC2 | sira_GA-tek-KOBRA_X | sira_GA-tek-U1 | sira_BRKGA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | 202.2 | 3.904e-40 | 30 | 1.9 | 2.667 | 3.933 | 5 | 8 | 7 | 6 | 1.5 |
| R2-anahtarlik | 199.3 | 1.606e-39 | 30 | 1.767 | 1.8 | 4 | 5 | 7.7 | 7.3 | 6 | 2.433 |
| R3-acacak | 200.8 | 7.604e-40 | 30 | 1.8 | 1.867 | 4 | 5 | 8 | 7 | 6 | 2.333 |
| R4-karisik-siparis | 203 | 2.686e-40 | 30 | 1.967 | 2.833 | 4.9 | 4 | 8 | 7 | 6 | 1.3 |
| R5-buyuk-kafa | 202.2 | 3.862e-40 | 30 | 2.167 | 1.467 | 4 | 5 | 8 | 7 | 6 | 2.367 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 33.133, p = 2.5e-05, 5 örnek; kontrol = en iyi ortalama sıra (SA).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| SA | 1.8 | nan | nan | nan | kontrol |
| GA | 2 | 0.1291 | 0.8973 | 1 | fark yok (p_holm>=0.05) |
| BRKGA | 2.2 | 0.2582 | 0.7963 | 1 | fark yok (p_holm>=0.05) |
| RS | 4.2 | 1.549 | 0.1213 | 0.364 | fark yok (p_holm>=0.05) |
| GA-siparis | 4.8 | 1.936 | 0.05281 | 0.2112 | fark yok (p_holm>=0.05) |
| GA-tek-U1 | 6 | 2.711 | 0.006706 | 0.03353 | kontrolden kötü |
| GA-tek-KOBRA_X | 7 | 3.357 | 0.0007891 | 0.004735 | kontrolden kötü |
| GA-tek-CC2 | 8 | 4.002 | 6.279e-05 | 0.0004395 | kontrolden kötü |
