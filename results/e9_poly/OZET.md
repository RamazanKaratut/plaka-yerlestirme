# e9_poly — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | 4.692 | 0.00335 | 4.693 | 4.683 | 4.699 | 4 | 4 | 4 | 3 | 4.719 | 4 | 0.06779 | 690.6 |
| R1-cakmaklik | SA | 4.688 | 0.003267 | 4.688 | 4.681 | 4.693 | 4 | 4 | 4 | 3 | 4.719 | 4 | 0.0531 | 658.8 |
| R2-anahtarlik | GA | 4.691 | 0.002539 | 4.69 | 4.686 | 4.695 | 4 | 4 | 4 | 3 | 4.699 | 4 | 0.287 | 933.8 |
| R2-anahtarlik | SA | 4.689 | 0.002848 | 4.689 | 4.683 | 4.695 | 4 | 4 | 4 | 3 | 4.699 | 4 | 0.2766 | 898.8 |
| R3-acacak | GA | 5.742 | 0.003042 | 5.743 | 5.737 | 5.749 | 5 | 5 | 5 | 4 | 6.809 | 6 | 0.2167 | 897.6 |
| R3-acacak | SA | 5.739 | 0.003292 | 5.739 | 5.732 | 5.744 | 5 | 5 | 5 | 4 | 6.809 | 6 | 0.1892 | 883.6 |
| R4-karisik-siparis | GA | 7.534 | 0.00372 | 7.535 | 7.525 | 7.54 | 7 | 7 | 7 | 6 | 7.545 | 7 | 0.2197 | 1979 |
| R4-karisik-siparis | SA | 7.529 | 0.003656 | 7.529 | 7.52 | 7.536 | 7 | 7 | 7 | 6 | 7.545 | 7 | 0.1892 | 1951 |
| R5-buyuk-kafa | GA | 3.701 | 0.00287 | 3.701 | 3.695 | 3.706 | 3 | 3 | 3 | 2 | 3.736 | 3 | 0.1735 | 382.6 |
| R5-buyuk-kafa | SA | 3.699 | 0.004756 | 3.699 | 3.69 | 3.709 | 3 | 3 | 3 | 2 | 3.736 | 3 | 0.1673 | 340.6 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | SA | 53 | 7.911e-05 | 0.1689 | büyük | 7.911e-05 | SA daha iyi |
| R2-anahtarlik | GA | SA | 119 | 0.01853 | 0.3267 | orta | 0.01853 | SA daha iyi |
| R3-acacak | GA | SA | 39 | 1.397e-05 | 0.2067 | büyük | 1.397e-05 | SA daha iyi |
| R4-karisik-siparis | GA | SA | 34 | 6.918e-06 | 0.1567 | büyük | 6.918e-06 | SA daha iyi |
| R5-buyuk-kafa | GA | SA | 137 | 0.04971 | 0.3467 | orta | 0.04971 | SA daha iyi |
