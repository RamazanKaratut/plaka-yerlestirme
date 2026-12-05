# uzun_n200 — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-R-n200-kucuk | GA | 5.057 | 0.6182 | 5.506 | 4.379 | 5.509 | 4.6 | 4 | 5 | 4 | 4.376 | 4 | 0.3137 | 1391 |
| S-R-n200-kucuk | SA | 4.604 | 0.5037 | 4.379 | 4.378 | 5.505 | 4.2 | 4 | 5 | 4 | 4.376 | 4 | 0.6318 | 1333 |
| S-R-n200-buyuk | GA | 25.3 | 0.004005 | 25.3 | 25.3 | 25.3 | 25 | 25 | 25 | 22 | 26.37 | 26 | 0.1641 | 2984 |
| S-R-n200-buyuk | SA | 24.26 | 0.002454 | 24.26 | 24.25 | 24.26 | 24 | 24 | 24 | 22 | 26.37 | 26 | 0.6052 | 2510 |
| S-R-n200-karisik | GA | 10.25 | 0.001369 | 10.25 | 10.25 | 10.25 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.6466 | 1726 |
| S-R-n200-karisik | SA | 10.25 | 0.002335 | 10.25 | 10.25 | 10.25 | 10 | 10 | 10 | 10 | 10.25 | 10 | 0.596 | 1171 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| S-R-n200-kucuk | GA | SA | 1 | 0.125 | 0.2 | büyük | 0.125 | fark yok (p_holm>=0.05) |
| S-R-n200-buyuk | GA | SA | 0 | 0.0625 | 0 | büyük | 0.0625 | fark yok (p_holm>=0.05) |
| S-R-n200-karisik | GA | SA | 2 | 0.1875 | 0.16 | büyük | 0.1875 | fark yok (p_holm>=0.05) |
