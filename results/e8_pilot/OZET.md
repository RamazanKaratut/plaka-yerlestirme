# e8_pilot — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis | GA | 107.6 | 4.306 | 106.8 | 102.6 | 112.3 | 20.4 | 19 | 21 | 6 | 145.6 | 21 | 0.02789 | 414.9 |
| R4-karisik-siparis | SA | 108.1 | 2.536 | 107.6 | 105.8 | 112.4 | 22 | 19 | 25 | 6 | 145.6 | 21 | 0.2067 | 371.6 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis | GA | SA | 7 | 1 | 0.64 | orta | 1 | fark yok (p_holm>=0.05) |
