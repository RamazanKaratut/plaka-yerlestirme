# e4_secim_baskisi — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-R-n050-buyuk | GA-k2 | 7.394 | 0.003997 | 7.395 | 7.386 | 7.402 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.4294 | 91.05 |
| S-R-n050-buyuk | GA-k4 | 7.384 | 0.008483 | 7.384 | 7.366 | 7.397 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.3443 | 93.21 |
| S-R-n050-buyuk | GA-k8 | 7.366 | 0.008953 | 7.367 | 7.346 | 7.383 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.2337 | 88.32 |
| S-R-n100-buyuk | GA-k2 | 13.42 | 0.2676 | 13.35 | 13.35 | 14.41 | 13.07 | 13 | 14 | 11 | 14.42 | 14 | 0.6413 | 225.2 |
| S-R-n100-buyuk | GA-k4 | 13.34 | 0.003207 | 13.34 | 13.34 | 13.35 | 13 | 13 | 13 | 11 | 14.42 | 14 | 0.4945 | 231.2 |
| S-R-n100-buyuk | GA-k8 | 13.33 | 0.007833 | 13.33 | 13.31 | 13.35 | 13 | 13 | 13 | 11 | 14.42 | 14 | 0.3158 | 234 |
| S-R-n100-karisik | GA-k2 | 6.327 | 0.00226 | 6.327 | 6.32 | 6.331 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.5236 | 139.7 |
| S-R-n100-karisik | GA-k4 | 6.318 | 0.004525 | 6.318 | 6.309 | 6.326 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.4564 | 145.8 |
| S-R-n100-karisik | GA-k8 | 6.314 | 0.003749 | 6.314 | 6.308 | 6.321 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.4315 | 146.2 |
| S-R-n200-karisik | GA-k2 | 11.05 | 0.4829 | 11.33 | 10.26 | 11.34 | 10.73 | 10 | 11 | 10 | 10.25 | 10 | 0.2475 | 323.4 |
| S-R-n200-karisik | GA-k4 | 10.26 | 0.0008997 | 10.26 | 10.25 | 10.26 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.7541 | 335.2 |
| S-R-n200-karisik | GA-k8 | 10.26 | 0.001394 | 10.26 | 10.25 | 10.26 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.7221 | 338.4 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| S-R-n050-buyuk | GA-k2 | GA-k4 | 21 | 8.326e-07 | 0.11 | büyük | 8.326e-07 | GA-k4 daha iyi |
| S-R-n050-buyuk | GA-k2 | GA-k8 | 0 | 1.863e-09 | 0 | büyük | 5.588e-09 | GA-k8 daha iyi |
| S-R-n050-buyuk | GA-k4 | GA-k8 | 8 | 4.657e-08 | 0.07778 | büyük | 9.313e-08 | GA-k8 daha iyi |
| S-R-n100-buyuk | GA-k2 | GA-k4 | 3 | 9.313e-09 | 0.03333 | büyük | 1.863e-08 | GA-k4 daha iyi |
| S-R-n100-buyuk | GA-k2 | GA-k8 | 1 | 3.725e-09 | 0.002222 | büyük | 1.118e-08 | GA-k8 daha iyi |
| S-R-n100-buyuk | GA-k4 | GA-k8 | 3 | 9.313e-09 | 0.06667 | büyük | 1.863e-08 | GA-k8 daha iyi |
| S-R-n100-karisik | GA-k2 | GA-k4 | 3 | 9.313e-09 | 0.04111 | büyük | 1.863e-08 | GA-k4 daha iyi |
| S-R-n100-karisik | GA-k2 | GA-k8 | 0 | 1.863e-09 | 0.004444 | büyük | 5.588e-09 | GA-k8 daha iyi |
| S-R-n100-karisik | GA-k4 | GA-k8 | 93 | 0.003223 | 0.2678 | büyük | 0.003223 | GA-k8 daha iyi |
| S-R-n200-karisik | GA-k2 | GA-k4 | 1 | 3.725e-09 | 0.01778 | büyük | 7.451e-09 | GA-k4 daha iyi |
| S-R-n200-karisik | GA-k2 | GA-k8 | 0 | 1.863e-09 | 0 | büyük | 5.588e-09 | GA-k8 daha iyi |
| S-R-n200-karisik | GA-k4 | GA-k8 | 47 | 3.904e-05 | 0.2078 | büyük | 3.904e-05 | GA-k8 daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA-k2 | sira_GA-k4 | sira_GA-k8 |
|---|---|---|---|---|---|---|
| S-R-n050-buyuk | 50.87 | 9.004e-12 | 30 | 2.867 | 2.1 | 1.033 |
| S-R-n100-buyuk | 48.6 | 2.797e-11 | 30 | 2.9 | 2 | 1.1 |
| S-R-n100-karisik | 42.47 | 6.005e-10 | 30 | 2.933 | 1.767 | 1.3 |
| S-R-n200-karisik | 48.07 | 3.651e-11 | 30 | 2.967 | 1.833 | 1.2 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 8.000, p = 0.0183, 4 örnek; kontrol = en iyi ortalama sıra (GA-k8).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| GA-k8 | 1 | nan | nan | nan | kontrol |
| GA-k4 | 2 | 1.414 | 0.1573 | 0.1573 | fark yok (p_holm>=0.05) |
| GA-k2 | 3 | 2.828 | 0.004678 | 0.009355 | kontrolden kötü |
