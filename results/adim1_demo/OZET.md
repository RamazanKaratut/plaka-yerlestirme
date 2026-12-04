# adim1_demo — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-R-n050-buyuk | RS | 7.402 | 0.002181 | 7.402 | 7.396 | 7.405 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.5162 | 79.83 |
| S-R-n050-buyuk | GA | 7.392 | 0.005281 | 7.393 | 7.383 | 7.401 | 7 | 7 | 7 | 6 | 7.408 | 7 | 0.4123 | 80.2 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| S-R-n050-buyuk | RS | GA | 0 | 1.863e-09 | 0.04222 | büyük | 1.863e-09 | GA daha iyi |
