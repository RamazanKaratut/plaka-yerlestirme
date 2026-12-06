# e9_rect — özet

f = N + (1 − Σu²/N); küçük iyi. N = plaka sayısı, LB = boşluklu alan alt sınırı, sezgisel = alan azalan sıra + BLF (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | 4.517 | 0.007745 | 4.519 | 4.501 | 4.534 | 4 | 4 | 4 | 3 | 4.525 | 4 | 0.1275 | 153.1 |
| R1-cakmaklik | SA | 4.509 | 0.007151 | 4.51 | 4.494 | 4.522 | 4 | 4 | 4 | 3 | 4.525 | 4 | 0.1042 | 151.5 |
| R2-anahtarlik | GA | 4.463 | 0.00262 | 4.464 | 4.458 | 4.468 | 4 | 4 | 4 | 4 | 4.47 | 4 | 0.4769 | 223 |
| R2-anahtarlik | SA | 4.46 | 0.003389 | 4.46 | 4.45 | 4.466 | 4 | 4 | 4 | 4 | 4.47 | 4 | 0.4582 | 225.6 |
| R3-acacak | GA | 6.406 | 0.007203 | 6.407 | 6.39 | 6.419 | 6 | 6 | 6 | 5 | 6.438 | 6 | 0.2983 | 164.8 |
| R3-acacak | SA | 6.397 | 0.007586 | 6.398 | 6.38 | 6.413 | 6 | 6 | 6 | 5 | 6.438 | 6 | 0.2503 | 130.1 |
| R4-karisik-siparis | GA | 7.318 | 0.002087 | 7.318 | 7.314 | 7.323 | 7 | 7 | 7 | 7 | 7.318 | 7 | 0.538 | 328.2 |
| R4-karisik-siparis | SA | 7.314 | 0.00232 | 7.315 | 7.308 | 7.318 | 7 | 7 | 7 | 7 | 7.318 | 7 | 0.498 | 285.1 |
| R5-buyuk-kafa | GA | 3.432 | 0.00354 | 3.432 | 3.426 | 3.438 | 3 | 3 | 3 | 3 | 3.441 | 3 | 0.4415 | 115.1 |
| R5-buyuk-kafa | SA | 3.429 | 0.002519 | 3.429 | 3.424 | 3.436 | 3 | 3 | 3 | 3 | 3.441 | 3 | 0.4308 | 106 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA | SA | 68 | 0.0003801 | 0.2256 | büyük | 0.0003801 | SA daha iyi |
| R2-anahtarlik | GA | SA | 68 | 0.0003801 | 0.2244 | büyük | 0.0003801 | SA daha iyi |
| R3-acacak | GA | SA | 40 | 1.598e-05 | 0.1889 | büyük | 1.598e-05 | SA daha iyi |
| R4-karisik-siparis | GA | SA | 9 | 6.147e-08 | 0.09333 | büyük | 6.147e-08 | SA daha iyi |
| R5-buyuk-kafa | GA | SA | 64 | 0.0002563 | 0.2433 | büyük | 0.0002563 | SA daha iyi |
