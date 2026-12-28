# e1 — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-R-n100-kucuk | RS | 2.463 | 0.0003553 | 2.463 | 2.462 | 2.464 | 2 | 2 | 2 | 2 | 2.458 | 2 | 0.6836 | 113.4 |
| S-R-n100-kucuk | HC | 2.46 | 0.001281 | 2.46 | 2.457 | 2.463 | 2 | 2 | 2 | 2 | 2.458 | 2 | 0.6694 | 115.1 |
| S-R-n100-kucuk | SA | 2.458 | 0.001661 | 2.459 | 2.455 | 2.461 | 2 | 2 | 2 | 2 | 2.458 | 2 | 0.6476 | 115 |
| S-R-n100-kucuk | GA | 2.459 | 0.0009997 | 2.459 | 2.458 | 2.461 | 2 | 2 | 2 | 2 | 2.458 | 2 | 0.651 | 121.8 |
| S-R-n100-kucuk | GA-T | 2.451 | 0.000673 | 2.451 | 2.45 | 2.453 | 2 | 2 | 2 | 2 | 2.458 | 2 | 0.6116 | 148.5 |
| S-R-n100-kucuk | BRKGA | 2.456 | 0.001173 | 2.456 | 2.454 | 2.459 | 2 | 2 | 2 | 2 | 2.458 | 2 | 0.6342 | 123.4 |
| S-R-n200-kucuk | RS | 5.527 | 0.001644 | 5.527 | 5.523 | 5.53 | 5 | 5 | 5 | 4 | 4.376 | 4 | 0.08106 | 275.1 |
| S-R-n200-kucuk | HC | 5.438 | 0.2877 | 5.513 | 4.379 | 5.522 | 4.933 | 4 | 5 | 4 | 4.376 | 4 | 0.08399 | 274 |
| S-R-n200-kucuk | SA | 5.398 | 0.3454 | 5.511 | 4.379 | 5.522 | 4.9 | 4 | 5 | 4 | 4.376 | 4 | 0.1025 | 280.4 |
| S-R-n200-kucuk | GA | 5.515 | 0.004059 | 5.515 | 5.506 | 5.523 | 5 | 5 | 5 | 4 | 4.376 | 4 | 0.03626 | 295.6 |
| S-R-n200-kucuk | GA-T | 4.372 | 0.0005598 | 4.372 | 4.371 | 4.373 | 4 | 4 | 4 | 4 | 4.376 | 4 | 0.6364 | 541.2 |
| S-R-n200-kucuk | BRKGA | 5.518 | 0.002152 | 5.518 | 5.512 | 5.522 | 5 | 5 | 5 | 4 | 4.376 | 4 | 0.04759 | 292.8 |
| S-R-n025-buyuk | RS | 4.451 | 0.005572 | 4.453 | 4.432 | 4.457 | 4 | 4 | 4 | 4 | 4.474 | 4 | 0.4213 | 32.44 |
| S-R-n025-buyuk | HC | 4.416 | 0.008101 | 4.416 | 4.4 | 4.437 | 4 | 4 | 4 | 4 | 4.474 | 4 | 0.2712 | 31.31 |
| S-R-n025-buyuk | SA | 4.415 | 0.007894 | 4.415 | 4.396 | 4.43 | 4 | 4 | 4 | 4 | 4.474 | 4 | 0.2654 | 31.44 |
| S-R-n025-buyuk | GA | 4.424 | 0.008109 | 4.423 | 4.409 | 4.437 | 4 | 4 | 4 | 4 | 4.474 | 4 | 0.2964 | 38.86 |
| S-R-n025-buyuk | GA-T | 4.423 | 0.00886 | 4.422 | 4.41 | 4.445 | 4 | 4 | 4 | 4 | 4.474 | 4 | 0.2954 | 40.37 |
| S-R-n025-buyuk | BRKGA | 4.432 | 0.007102 | 4.431 | 4.416 | 4.443 | 4 | 4 | 4 | 4 | 4.474 | 4 | 0.325 | 37.66 |
| S-R-n050-buyuk | RS | 7.401 | 0.002785 | 7.401 | 7.394 | 7.405 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.4937 | 80.49 |
| S-R-n050-buyuk | HC | 7.345 | 0.008379 | 7.345 | 7.326 | 7.36 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.1269 | 80.24 |
| S-R-n050-buyuk | SA | 7.35 | 0.006583 | 7.35 | 7.336 | 7.364 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.1513 | 81.44 |
| S-R-n050-buyuk | GA | 7.366 | 0.008953 | 7.367 | 7.346 | 7.383 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.2337 | 93.22 |
| S-R-n050-buyuk | GA-T | 7.354 | 0.008669 | 7.354 | 7.342 | 7.37 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.1703 | 125.3 |
| S-R-n050-buyuk | BRKGA | 7.368 | 0.01065 | 7.369 | 7.345 | 7.386 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.2416 | 93.83 |
| S-R-n100-buyuk | RS | 13.7 | 0.5055 | 13.35 | 13.35 | 14.41 | 13.33 | 13 | 14 | 11 | 14.42 | 14 | 0.506 | 211.4 |
| S-R-n100-buyuk | HC | 13.03 | 0.4827 | 13.31 | 12.24 | 13.34 | 12.73 | 12 | 13 | 11 | 14.42 | 14 | 0.3436 | 221.3 |
| S-R-n100-buyuk | SA | 13.24 | 0.2732 | 13.31 | 12.24 | 13.33 | 12.93 | 12 | 13 | 11 | 14.42 | 14 | 0.1906 | 214.9 |
| S-R-n100-buyuk | GA | 13.33 | 0.007833 | 13.33 | 13.31 | 13.35 | 13 | 13 | 13 | 11 | 14.42 | 14 | 0.3158 | 232.3 |
| S-R-n100-buyuk | GA-T | 13.28 | 0.1969 | 13.32 | 12.24 | 13.34 | 12.97 | 12 | 13 | 11 | 14.42 | 14 | 0.2745 | 393 |
| S-R-n100-buyuk | BRKGA | 13.33 | 0.007903 | 13.33 | 13.32 | 13.35 | 13 | 13 | 13 | 11 | 14.42 | 14 | 0.2948 | 246 |
| S-R-n200-buyuk | RS | 26.36 | 0.001751 | 26.36 | 26.36 | 26.37 | 26 | 26 | 26 | 22 | 26.37 | 26 | 0.3965 | 552.1 |
| S-R-n200-buyuk | HC | 25.3 | 0.2738 | 25.3 | 24.26 | 26.35 | 25 | 24 | 26 | 22 | 26.37 | 26 | 0.319 | 561.5 |
| S-R-n200-buyuk | SA | 25.31 | 0.005251 | 25.31 | 25.3 | 25.31 | 25 | 25 | 25 | 22 | 26.37 | 26 | 0.2729 | 574.6 |
| S-R-n200-buyuk | GA | 25.38 | 0.263 | 25.31 | 25.31 | 26.35 | 25.07 | 25 | 26 | 22 | 26.37 | 26 | 0.4874 | 601.2 |
| S-R-n200-buyuk | GA-T | 24.82 | 0.5288 | 25.29 | 24.26 | 25.31 | 24.53 | 24 | 25 | 22 | 26.37 | 26 | 0.4982 | 1556 |
| S-R-n200-buyuk | BRKGA | 25.66 | 0.4976 | 25.32 | 25.3 | 26.35 | 25.33 | 25 | 26 | 22 | 26.37 | 26 | 0.3457 | 614.4 |
| S-R-n025-karisik | RS | 1.395 | 2.827e-16 | 1.395 | 1.395 | 1.395 | 1 | 1 | 1 | 1 | 1.395 | 1 | 0.7781 | 21.98 |
| S-R-n025-karisik | HC | 1.395 | 4.61e-16 | 1.395 | 1.395 | 1.395 | 1 | 1 | 1 | 1 | 1.395 | 1 | 0.7781 | 21.48 |
| S-R-n025-karisik | SA | 1.395 | 2.258e-16 | 1.395 | 1.395 | 1.395 | 1 | 1 | 1 | 1 | 1.395 | 1 | 0.7781 | 21.61 |
| S-R-n025-karisik | GA | 1.395 | 5.296e-16 | 1.395 | 1.395 | 1.395 | 1 | 1 | 1 | 1 | 1.395 | 1 | 0.7781 | 25.95 |
| S-R-n025-karisik | GA-T | 1.395 | 5.608e-16 | 1.395 | 1.395 | 1.395 | 1 | 1 | 1 | 1 | 1.395 | 1 | 0.7781 | 24.62 |
| S-R-n025-karisik | BRKGA | 1.395 | 4.701e-16 | 1.395 | 1.395 | 1.395 | 1 | 1 | 1 | 1 | 1.395 | 1 | 0.7781 | 23.77 |
| S-R-n050-karisik | RS | 4.442 | 0.003844 | 4.442 | 4.433 | 4.447 | 4 | 4 | 4 | 4 | 4.438 | 4 | 0.2615 | 55.45 |
| S-R-n050-karisik | HC | 4.406 | 0.01174 | 4.405 | 4.382 | 4.432 | 4 | 4 | 4 | 4 | 4.438 | 4 | 0.1553 | 56.38 |
| S-R-n050-karisik | SA | 4.399 | 0.009402 | 4.397 | 4.382 | 4.417 | 4 | 4 | 4 | 4 | 4.438 | 4 | 0.1349 | 56.99 |
| S-R-n050-karisik | GA | 4.412 | 0.009064 | 4.413 | 4.398 | 4.438 | 4 | 4 | 4 | 4 | 4.438 | 4 | 0.1719 | 63.54 |
| S-R-n050-karisik | GA-T | 4.389 | 0.003913 | 4.39 | 4.382 | 4.396 | 4 | 4 | 4 | 4 | 4.438 | 4 | 0.1087 | 83.22 |
| S-R-n050-karisik | BRKGA | 4.401 | 0.00605 | 4.401 | 4.392 | 4.423 | 4 | 4 | 4 | 4 | 4.438 | 4 | 0.1399 | 64.33 |
| S-R-n100-karisik | RS | 6.331 | 0.001344 | 6.331 | 6.327 | 6.334 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.5667 | 129.3 |
| S-R-n100-karisik | HC | 6.318 | 0.005464 | 6.318 | 6.309 | 6.329 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.4673 | 131.9 |
| S-R-n100-karisik | SA | 6.31 | 0.005236 | 6.31 | 6.301 | 6.32 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.4048 | 135.6 |
| S-R-n100-karisik | GA | 6.314 | 0.003749 | 6.314 | 6.308 | 6.321 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.4315 | 145.8 |
| S-R-n100-karisik | GA-T | 6.294 | 0.002865 | 6.293 | 6.289 | 6.302 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.3113 | 248 |
| S-R-n100-karisik | BRKGA | 6.307 | 0.002768 | 6.307 | 6.301 | 6.313 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.3843 | 152.6 |
| S-R-n200-karisik | RS | 11.33 | 0.002631 | 11.33 | 11.33 | 11.34 | 11 | 11 | 11 | 10 | 10.25 | 10 | 0.053 | 332.6 |
| S-R-n200-karisik | HC | 10.29 | 0.1976 | 10.26 | 10.25 | 11.34 | 10.03 | 10 | 11 | 10 | 10.25 | 10 | 0.7376 | 333.9 |
| S-R-n200-karisik | SA | 10.25 | 0.001636 | 10.25 | 10.25 | 10.26 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.6802 | 337.4 |
| S-R-n200-karisik | GA | 10.26 | 0.001394 | 10.26 | 10.25 | 10.26 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.7221 | 363.8 |
| S-R-n200-karisik | GA-T | 10.24 | 0.001742 | 10.24 | 10.23 | 10.24 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.4323 | 917 |
| S-R-n200-karisik | BRKGA | 10.25 | 0.001758 | 10.25 | 10.25 | 10.26 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.6012 | 354.6 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| S-R-n100-kucuk | RS | HC | 0 | 1.863e-09 | 0.002222 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n100-kucuk | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n100-kucuk | RS | GA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n100-kucuk | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-kucuk | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n100-kucuk | HC | SA | 83 | 0.001457 | 0.2611 | büyük | 0.004372 | SA daha iyi |
| S-R-n100-kucuk | HC | GA | 125 | 0.02623 | 0.3133 | orta | 0.05246 | fark yok (p_holm>=0.05) |
| S-R-n100-kucuk | HC | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-kucuk | HC | BRKGA | 0 | 1.863e-09 | 0.01778 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n100-kucuk | SA | GA | 158 | 0.1294 | 0.5844 | küçük | 0.1294 | fark yok (p_holm>=0.05) |
| S-R-n100-kucuk | SA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-kucuk | SA | BRKGA | 37 | 1.061e-05 | 0.1267 | büyük | 4.244e-05 | BRKGA daha iyi |
| S-R-n100-kucuk | GA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-kucuk | GA | BRKGA | 4 | 1.304e-08 | 0.02889 | büyük | 6.519e-08 | BRKGA daha iyi |
| S-R-n100-kucuk | GA-T | BRKGA | 0 | 1.863e-09 | 1 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-kucuk | RS | HC | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n200-kucuk | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n200-kucuk | RS | GA | 0 | 1.863e-09 | 0.001111 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n200-kucuk | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-kucuk | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n200-kucuk | HC | SA | 159 | 0.1347 | 0.3667 | küçük | 0.2695 | fark yok (p_holm>=0.05) |
| S-R-n200-kucuk | HC | GA | 159 | 0.1347 | 0.6178 | küçük | 0.2695 | fark yok (p_holm>=0.05) |
| S-R-n200-kucuk | HC | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-kucuk | HC | BRKGA | 11 | 1.024e-07 | 0.8433 | büyük | 5.122e-07 | HC daha iyi |
| S-R-n200-kucuk | SA | GA | 74 | 0.0006666 | 0.7633 | büyük | 0.002666 | SA daha iyi |
| S-R-n200-kucuk | SA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-kucuk | SA | BRKGA | 4 | 1.304e-08 | 0.9233 | büyük | 7.823e-08 | SA daha iyi |
| S-R-n200-kucuk | GA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-kucuk | GA | BRKGA | 76 | 0.0007979 | 0.7844 | büyük | 0.002666 | GA daha iyi |
| S-R-n200-kucuk | GA-T | BRKGA | 0 | 1.863e-09 | 1 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n025-buyuk | RS | HC | 0 | 1.863e-09 | 0.001111 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n025-buyuk | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n025-buyuk | RS | GA | 0 | 1.863e-09 | 0.005556 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n025-buyuk | RS | GA-T | 0 | 1.863e-09 | 0.007778 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n025-buyuk | RS | BRKGA | 0 | 1.863e-09 | 0.02333 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n025-buyuk | HC | SA | 187 | 0.3599 | 0.4522 | ihmal edilebilir | 0.7198 | fark yok (p_holm>=0.05) |
| S-R-n025-buyuk | HC | GA | 92 | 0.002987 | 0.74 | büyük | 0.01494 | HC daha iyi |
| S-R-n025-buyuk | HC | GA-T | 92 | 0.002987 | 0.7156 | büyük | 0.01494 | HC daha iyi |
| S-R-n025-buyuk | HC | BRKGA | 22 | 9.984e-07 | 0.9178 | büyük | 8.985e-06 | HC daha iyi |
| S-R-n025-buyuk | SA | GA | 81 | 0.001232 | 0.7811 | büyük | 0.007393 | SA daha iyi |
| S-R-n025-buyuk | SA | GA-T | 93 | 0.003223 | 0.7611 | büyük | 0.01494 | SA daha iyi |
| S-R-n025-buyuk | SA | BRKGA | 10 | 8.009e-08 | 0.9489 | büyük | 8.009e-07 | SA daha iyi |
| S-R-n025-buyuk | GA | GA-T | 216 | 0.9741 | 0.485 | ihmal edilebilir | 0.9741 | fark yok (p_holm>=0.05) |
| S-R-n025-buyuk | GA | BRKGA | 76 | 0.0007979 | 0.7644 | büyük | 0.005585 | GA daha iyi |
| S-R-n025-buyuk | GA-T | BRKGA | 72 | 0.0005548 | 0.7689 | büyük | 0.004439 | GA-T daha iyi |
| S-R-n050-buyuk | RS | HC | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n050-buyuk | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n050-buyuk | RS | GA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n050-buyuk | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n050-buyuk | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n050-buyuk | HC | SA | 108 | 0.009301 | 0.6811 | orta | 0.0279 | HC daha iyi |
| S-R-n050-buyuk | HC | GA | 0 | 1.863e-09 | 0.9611 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n050-buyuk | HC | GA-T | 44 | 2.689e-05 | 0.7678 | büyük | 0.000142 | HC daha iyi |
| S-R-n050-buyuk | HC | BRKGA | 9 | 6.147e-08 | 0.9367 | büyük | 5.532e-07 | HC daha iyi |
| S-R-n050-buyuk | SA | GA | 9 | 6.147e-08 | 0.92 | büyük | 5.532e-07 | SA daha iyi |
| S-R-n050-buyuk | SA | GA-T | 131 | 0.03643 | 0.6211 | küçük | 0.07287 | fark yok (p_holm>=0.05) |
| S-R-n050-buyuk | SA | BRKGA | 19 | 5.718e-07 | 0.9 | büyük | 4.003e-06 | SA daha iyi |
| S-R-n050-buyuk | GA | GA-T | 45 | 3.05e-05 | 0.1822 | büyük | 0.000142 | GA-T daha iyi |
| S-R-n050-buyuk | GA | BRKGA | 199 | 0.5028 | 0.5589 | ihmal edilebilir | 0.5028 | fark yok (p_holm>=0.05) |
| S-R-n050-buyuk | GA-T | BRKGA | 43 | 2.367e-05 | 0.8333 | büyük | 0.000142 | GA-T daha iyi |
| S-R-n100-buyuk | RS | HC | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n100-buyuk | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n100-buyuk | RS | GA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n100-buyuk | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-buyuk | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n100-buyuk | HC | SA | 120 | 0.01966 | 0.73 | büyük | 0.05898 | fark yok (p_holm>=0.05) |
| S-R-n100-buyuk | HC | GA | 15 | 2.552e-07 | 0.9289 | büyük | 2.041e-06 | HC daha iyi |
| S-R-n100-buyuk | HC | GA-T | 81 | 0.001232 | 0.78 | büyük | 0.004928 | HC daha iyi |
| S-R-n100-buyuk | HC | BRKGA | 3 | 9.313e-09 | 0.9311 | büyük | 8.382e-08 | HC daha iyi |
| S-R-n100-buyuk | SA | GA | 0 | 1.863e-09 | 0.9233 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n100-buyuk | SA | GA-T | 181 | 0.2988 | 0.6178 | küçük | 0.5977 | fark yok (p_holm>=0.05) |
| S-R-n100-buyuk | SA | BRKGA | 15 | 2.552e-07 | 0.9078 | büyük | 2.041e-06 | SA daha iyi |
| S-R-n100-buyuk | GA | GA-T | 39 | 1.397e-05 | 0.1522 | büyük | 8.38e-05 | GA-T daha iyi |
| S-R-n100-buyuk | GA | BRKGA | 198 | 0.4898 | 0.4389 | küçük | 0.5977 | fark yok (p_holm>=0.05) |
| S-R-n100-buyuk | GA-T | BRKGA | 43 | 2.367e-05 | 0.8311 | büyük | 0.0001183 | GA-T daha iyi |
| S-R-n200-buyuk | RS | HC | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n200-buyuk | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n200-buyuk | RS | GA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n200-buyuk | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-buyuk | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n200-buyuk | HC | SA | 163 | 0.1579 | 0.6144 | küçük | 0.1579 | fark yok (p_holm>=0.05) |
| S-R-n200-buyuk | HC | GA | 34 | 6.918e-06 | 0.8778 | büyük | 3.459e-05 | HC daha iyi |
| S-R-n200-buyuk | HC | GA-T | 63 | 0.0002316 | 0.2822 | büyük | 0.0006949 | GA-T daha iyi |
| S-R-n200-buyuk | HC | BRKGA | 18 | 4.712e-07 | 0.8644 | büyük | 3.299e-06 | HC daha iyi |
| S-R-n200-buyuk | SA | GA | 9 | 6.147e-08 | 0.9367 | büyük | 4.917e-07 | SA daha iyi |
| S-R-n200-buyuk | SA | GA-T | 28 | 2.762e-06 | 0.1678 | büyük | 1.657e-05 | GA-T daha iyi |
| S-R-n200-buyuk | SA | BRKGA | 36 | 9.22e-06 | 0.8456 | büyük | 3.688e-05 | SA daha iyi |
| S-R-n200-buyuk | GA | GA-T | 1 | 3.725e-09 | 0.01333 | büyük | 3.725e-08 | GA-T daha iyi |
| S-R-n200-buyuk | GA | BRKGA | 145 | 0.07324 | 0.6278 | küçük | 0.1465 | fark yok (p_holm>=0.05) |
| S-R-n200-buyuk | GA-T | BRKGA | 7 | 3.539e-08 | 0.9456 | büyük | 3.185e-07 | GA-T daha iyi |
| S-R-n025-karisik | RS | HC | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | RS | SA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | RS | GA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | RS | GA-T | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | RS | BRKGA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | HC | SA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | HC | GA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | HC | GA-T | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | HC | BRKGA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | SA | GA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | SA | GA-T | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | SA | BRKGA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | GA | GA-T | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | GA | BRKGA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n025-karisik | GA-T | BRKGA | nan | 1 | 0.5 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| S-R-n050-karisik | RS | HC | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n050-karisik | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n050-karisik | RS | GA | 0 | 1.863e-09 | 0.006667 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n050-karisik | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n050-karisik | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n050-karisik | HC | SA | 116 | 0.01546 | 0.3289 | orta | 0.04638 | SA daha iyi |
| S-R-n050-karisik | HC | GA | 104 | 0.007111 | 0.6833 | orta | 0.02845 | HC daha iyi |
| S-R-n050-karisik | HC | GA-T | 10 | 8.009e-08 | 0.07444 | büyük | 6.407e-07 | GA-T daha iyi |
| S-R-n050-karisik | HC | BRKGA | 142 | 0.06356 | 0.3478 | orta | 0.1271 | fark yok (p_holm>=0.05) |
| S-R-n050-karisik | SA | GA | 20 | 6.91e-07 | 0.8411 | büyük | 4.837e-06 | SA daha iyi |
| S-R-n050-karisik | SA | GA-T | 41 | 1.824e-05 | 0.1944 | büyük | 0.0001095 | GA-T daha iyi |
| S-R-n050-karisik | SA | BRKGA | 179 | 0.2801 | 0.5722 | küçük | 0.2801 | fark yok (p_holm>=0.05) |
| S-R-n050-karisik | GA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n050-karisik | GA | BRKGA | 46 | 3.453e-05 | 0.1244 | büyük | 0.0001727 | BRKGA daha iyi |
| S-R-n050-karisik | GA-T | BRKGA | 1 | 3.725e-09 | 0.9789 | büyük | 3.353e-08 | GA-T daha iyi |
| S-R-n100-karisik | RS | HC | 0 | 1.863e-09 | 0.003333 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n100-karisik | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n100-karisik | RS | GA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n100-karisik | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-karisik | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n100-karisik | HC | SA | 29 | 3.239e-06 | 0.1344 | büyük | 1.296e-05 | SA daha iyi |
| S-R-n100-karisik | HC | GA | 96 | 0.004032 | 0.29 | büyük | 0.008064 | GA daha iyi |
| S-R-n100-karisik | HC | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-karisik | HC | BRKGA | 1 | 3.725e-09 | 0.01556 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n100-karisik | SA | GA | 83 | 0.001457 | 0.7311 | büyük | 0.004372 | SA daha iyi |
| S-R-n100-karisik | SA | GA-T | 0 | 1.863e-09 | 0.002222 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-karisik | SA | BRKGA | 117 | 0.01643 | 0.3511 | orta | 0.01643 | BRKGA daha iyi |
| S-R-n100-karisik | GA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n100-karisik | GA | BRKGA | 0 | 1.863e-09 | 0.04 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n100-karisik | GA-T | BRKGA | 0 | 1.863e-09 | 0.9989 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-karisik | RS | HC | 1 | 3.725e-09 | 0.03111 | büyük | 2.794e-08 | HC daha iyi |
| S-R-n200-karisik | RS | SA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | SA daha iyi |
| S-R-n200-karisik | RS | GA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA daha iyi |
| S-R-n200-karisik | RS | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-karisik | RS | BRKGA | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n200-karisik | HC | SA | 56 | 0.0001106 | 0.1933 | büyük | 0.0003317 | SA daha iyi |
| S-R-n200-karisik | HC | GA | 211 | 0.6702 | 0.4989 | ihmal edilebilir | 0.6702 | fark yok (p_holm>=0.05) |
| S-R-n200-karisik | HC | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-karisik | HC | BRKGA | 3 | 9.313e-09 | 0.03111 | büyük | 4.657e-08 | BRKGA daha iyi |
| S-R-n200-karisik | SA | GA | 57 | 0.0001233 | 0.79 | büyük | 0.0003317 | SA daha iyi |
| S-R-n200-karisik | SA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-karisik | SA | BRKGA | 27 | 2.349e-06 | 0.11 | büyük | 9.395e-06 | BRKGA daha iyi |
| S-R-n200-karisik | GA | GA-T | 0 | 1.863e-09 | 0 | büyük | 2.794e-08 | GA-T daha iyi |
| S-R-n200-karisik | GA | BRKGA | 0 | 1.863e-09 | 0.01889 | büyük | 2.794e-08 | BRKGA daha iyi |
| S-R-n200-karisik | GA-T | BRKGA | 0 | 1.863e-09 | 1 | büyük | 2.794e-08 | GA-T daha iyi |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_RS | sira_HC | sira_SA | sira_GA | sira_GA-T | sira_BRKGA |
|---|---|---|---|---|---|---|---|---|---|
| S-R-n100-kucuk | 131.7 | 1.03e-26 | 30 | 6 | 4.4 | 3.533 | 3.933 | 1 | 2.133 |
| S-R-n200-kucuk | 127.4 | 8.676e-26 | 30 | 6 | 3.033 | 2.633 | 3.667 | 1 | 4.667 |
| S-R-n025-buyuk | 95.89 | 3.886e-19 | 30 | 6 | 2.167 | 2 | 3.283 | 3.183 | 4.367 |
| S-R-n050-buyuk | 112 | 1.519e-22 | 30 | 6 | 1.533 | 2.167 | 4.2 | 2.967 | 4.133 |
| S-R-n100-buyuk | 105.9 | 3.003e-21 | 30 | 6 | 1.833 | 2.133 | 4.267 | 2.733 | 4.033 |
| S-R-n200-buyuk | 112.9 | 1.02e-22 | 30 | 6 | 2.233 | 2.833 | 4.1 | 1.533 | 4.3 |
| S-R-n025-karisik | nan | 1 | 30 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | 3.5 |
| S-R-n050-karisik | 114.3 | 5.133e-23 | 30 | 6 | 3.6 | 2.667 | 4.533 | 1.267 | 2.933 |
| S-R-n100-karisik | 129.3 | 3.296e-26 | 30 | 6 | 4.4 | 3.133 | 4.1 | 1 | 2.367 |
| S-R-n200-karisik | 131.2 | 1.312e-26 | 30 | 5.967 | 4.3 | 3.2 | 4.3 | 1 | 2.233 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 30.016, p = 1.46e-05, 10 örnek; kontrol = en iyi ortalama sıra (GA-T).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| GA-T | 1.85 | nan | nan | nan | kontrol |
| SA | 2.45 | 0.7171 | 0.4733 | 0.4733 | fark yok (p_holm>=0.05) |
| HC | 3.15 | 1.554 | 0.1202 | 0.2405 | fark yok (p_holm>=0.05) |
| BRKGA | 3.65 | 2.151 | 0.03144 | 0.09433 | fark yok (p_holm>=0.05) |
| GA | 4.15 | 2.749 | 0.005977 | 0.02391 | kontrolden kötü |
| RS | 5.75 | 4.661 | 3.141e-06 | 1.57e-05 | kontrolden kötü |
