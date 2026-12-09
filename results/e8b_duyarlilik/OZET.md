# e8b_duyarlilik — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis | GA-w0.02 | 145.4 | 3.679 | 144.7 | 137.2 | 152.4 | 28.83 | 26 | 33 | 7 | 200.7 | 29 | 0.07663 | 229.1 |
| R4-karisik-siparis | GA-w0.05 | 187.9 | 4.39 | 186.6 | 181.1 | 198.2 | 30.1 | 26 | 33 | 7 | 284.9 | 29 | 0.08184 | 237 |
| R4-karisik-siparis | GA-w0.15 | 325.9 | 6.285 | 324.1 | 316.9 | 341.9 | 32.87 | 30 | 37 | 7 | 565.4 | 29 | 0.08769 | 250 |
| R4-karisik-siparis | E8-c1 | 111.3 | 3.674 | 111.4 | 104.8 | 118 | 28.57 | 26 | 31 | 7 | 140 | 29 | 0.1782 | 305 |
| R4-karisik-siparis | GA-c0.43 | 140.1 | 3.724 | 140.5 | 132 | 149.6 | 29.53 | 26 | 33 | 7 | 211.8 | 29 | 0.08523 | 308 |
| R4-karisik-siparis | E8-c0.43 | 111.3 | 3.674 | 111.4 | 104.8 | 118 | 28.57 | 26 | 31 | 7 | 140 | 29 | 0.1782 | 308.5 |
| R4-karisik-siparis | GA-c2 | 347.9 | 4.114 | 346.7 | 341.3 | 360.4 | 31.27 | 26 | 35 | 7 | 487 | 29 | 0.09563 | 305.9 |
| R4-karisik-siparis | E8-c2 | 111.3 | 3.674 | 111.4 | 104.8 | 118 | 28.57 | 26 | 31 | 7 | 140 | 29 | 0.1782 | 280 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis | GA-w0.02 | GA-w0.05 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-w0.02 daha iyi |
| R4-karisik-siparis | GA-w0.02 | GA-w0.15 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-w0.02 daha iyi |
| R4-karisik-siparis | GA-w0.02 | E8-c1 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c1 daha iyi |
| R4-karisik-siparis | GA-w0.02 | GA-c0.43 | 39 | 1.397e-05 | 0.1378 | büyük | 5.586e-05 | GA-c0.43 daha iyi |
| R4-karisik-siparis | GA-w0.02 | E8-c0.43 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c0.43 daha iyi |
| R4-karisik-siparis | GA-w0.02 | GA-c2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-w0.02 daha iyi |
| R4-karisik-siparis | GA-w0.02 | E8-c2 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c2 daha iyi |
| R4-karisik-siparis | GA-w0.05 | GA-w0.15 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-w0.05 daha iyi |
| R4-karisik-siparis | GA-w0.05 | E8-c1 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c1 daha iyi |
| R4-karisik-siparis | GA-w0.05 | GA-c0.43 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | GA-c0.43 daha iyi |
| R4-karisik-siparis | GA-w0.05 | E8-c0.43 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c0.43 daha iyi |
| R4-karisik-siparis | GA-w0.05 | GA-c2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-w0.05 daha iyi |
| R4-karisik-siparis | GA-w0.05 | E8-c2 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c2 daha iyi |
| R4-karisik-siparis | GA-w0.15 | E8-c1 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c1 daha iyi |
| R4-karisik-siparis | GA-w0.15 | GA-c0.43 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | GA-c0.43 daha iyi |
| R4-karisik-siparis | GA-w0.15 | E8-c0.43 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c0.43 daha iyi |
| R4-karisik-siparis | GA-w0.15 | GA-c2 | 0 | 1.863e-09 | 0.9989 | büyük | 5.215e-08 | GA-w0.15 daha iyi |
| R4-karisik-siparis | GA-w0.15 | E8-c2 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c2 daha iyi |
| R4-karisik-siparis | E8-c1 | GA-c0.43 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | E8-c1 daha iyi |
| R4-karisik-siparis | E8-c1 | E8-c0.43 | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | E8-c1 | GA-c2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | E8-c1 daha iyi |
| R4-karisik-siparis | E8-c1 | E8-c2 | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-c0.43 | E8-c0.43 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c0.43 daha iyi |
| R4-karisik-siparis | GA-c0.43 | GA-c2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | GA-c0.43 daha iyi |
| R4-karisik-siparis | GA-c0.43 | E8-c2 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c2 daha iyi |
| R4-karisik-siparis | E8-c0.43 | GA-c2 | 0 | 1.863e-09 | 1 | büyük | 5.215e-08 | E8-c0.43 daha iyi |
| R4-karisik-siparis | E8-c0.43 | E8-c2 | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-c2 | E8-c2 | 0 | 1.863e-09 | 0 | büyük | 5.215e-08 | E8-c2 daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA-w0.02 | sira_GA-w0.05 | sira_GA-w0.15 | sira_E8-c1 | sira_GA-c0.43 | sira_E8-c0.43 | sira_GA-c2 | sira_E8-c2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis | 209.1 | 1.384e-41 | 30 | 4.9 | 6 | 7 | 2 | 4.1 | 2 | 8 | 2 |
