# pilot_maxfes — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-R-n050-buyuk | GA | 7.388 | 0.007079 | 7.386 | 7.378 | 7.4 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.3859 | 228.7 |
| S-R-n050-buyuk | GA-k8 | 7.363 | 0.008319 | 7.363 | 7.353 | 7.378 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.2153 | 237.1 |
| S-R-n100-buyuk | GA | 13.35 | 0.004681 | 13.34 | 13.34 | 13.35 | 13 | 13 | 13 | 11 | 14.42 | 14 | 0.5444 | 575.8 |
| S-R-n100-buyuk | GA-k8 | 13.32 | 0.01296 | 13.32 | 13.3 | 13.35 | 13 | 13 | 13 | 11 | 14.42 | 14 | 0.2063 | 533.8 |
| S-R-n100-karisik | GA | 6.323 | 0.003283 | 6.323 | 6.317 | 6.328 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.4943 | 299.6 |
| S-R-n100-karisik | GA-k8 | 6.317 | 0.003431 | 6.317 | 6.311 | 6.323 | 6 | 6 | 6 | 6 | 6.325 | 6 | 0.45 | 300.9 |
| S-R-n200-karisik | GA | 10.37 | 0.34 | 10.26 | 10.26 | 11.33 | 10.1 | 10 | 11 | 10 | 10.25 | 10 | 0.7144 | 694.5 |
| S-R-n200-karisik | GA-k8 | 10.25 | 0.001647 | 10.26 | 10.25 | 10.26 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.6953 | 695.9 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| S-R-n050-buyuk | GA | GA-k8 | 0 | 0.001953 | 0.01 | büyük | 0.001953 | GA-k8 daha iyi |
| S-R-n100-buyuk | GA | GA-k8 | 0 | 0.001953 | 0.06 | büyük | 0.001953 | GA-k8 daha iyi |
| S-R-n100-karisik | GA | GA-k8 | 0 | 0.001953 | 0.1 | büyük | 0.001953 | GA-k8 daha iyi |
| S-R-n200-karisik | GA | GA-k8 | 2 | 0.005859 | 0.02 | büyük | 0.005859 | GA-k8 daha iyi |
