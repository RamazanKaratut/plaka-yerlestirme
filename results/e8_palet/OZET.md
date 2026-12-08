# e8_palet — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis_p5 | GA | 73.56 | 2.766 | 72.8 | 67.92 | 80.45 | 11.4 | 9 | 13 | 6 | 87.63 | 10 | 0.5365 | 223.7 |
| R4-karisik-siparis_p5 | GA-siparis | 97.08 | 2.537 | 96.7 | 92.59 | 102.6 | 63.57 | 63 | 65 | 6 | 116 | 65 | 0.02851 | 232.3 |
| R4-karisik-siparis_p8 | GA | 95.63 | 3.772 | 96.08 | 89.44 | 103.6 | 15.7 | 14 | 19 | 6 | 105.7 | 16 | 0.09844 | 207.7 |
| R4-karisik-siparis_p8 | GA-siparis | 112.2 | 3.364 | 112.1 | 106.2 | 118.8 | 69.4 | 69 | 70 | 6 | 130.3 | 72 | 0.01789 | 197.5 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R4-karisik-siparis_p5 | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 1.863e-09 | GA daha iyi |
| R4-karisik-siparis_p8 | GA | GA-siparis | 0 | 1.863e-09 | 1 | büyük | 1.863e-09 | GA daha iyi |
