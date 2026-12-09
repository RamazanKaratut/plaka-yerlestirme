# e8b_pilot — özet

f = M (sa) + 0,5·Y + 0,25·P; küçük iyi. M = en geç biten yazıcı, Y = filament takma, N = P = plaka sayısı, LB = alan alt sınırı, sezgisel = LPT + renk (1 çözüm, referans).

| instance | algo | f_mean | f_std | f_median | f_best | f_worst | N_mean | N_best | N_worst | LB | sezgisel_f | sezgisel_N | son_plaka_doluluk_mean | sure_s_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA-E8 | 57.03 | 0.5976 | 56.8 | 56.48 | 58.02 | 17.6 | 16 | 20 | 3 | 77.85 | 12 | 0.0511 | 141.4 |
| R1-cakmaklik | GA-takma | 122.5 | 0.7786 | 122.9 | 121.3 | 123.2 | 18.4 | 17 | 20 | 3 | 152.5 | 12 | 0.02692 | 143.1 |
| R1-cakmaklik | GA-yas1 | 122.1 | 2.514 | 120.8 | 119.9 | 126.2 | 19.2 | 18 | 20 | 3 | 153.8 | 12 | 0.08501 | 143.6 |
| R1-cakmaklik | GA-yas4 | 121.7 | 1.579 | 121.8 | 119.4 | 123.5 | 20 | 19 | 21 | 3 | 153.8 | 12 | 0.05595 | 145.4 |
| R1-cakmaklik | GA-perm | 121.4 | 1.606 | 121.1 | 119.8 | 123.5 | 19.2 | 18 | 21 | 3 | 153.2 | 12 | 0.04559 | 145.1 |
| R1-cakmaklik | GA-FIFO | 129 | 2.152 | 127.8 | 127.2 | 131.9 | 53 | 53 | 53 | 3 | 149.2 | 53 | 0.06025 | 145.9 |
| R4-karisik-siparis | GA-E8 | 110.5 | 2.749 | 110 | 106.9 | 114.3 | 28.4 | 27 | 29 | 7 | 140 | 29 | 0.08148 | 212.9 |
| R4-karisik-siparis | GA-takma | 199.2 | 0.7855 | 198.9 | 198.3 | 200.4 | 33.8 | 30 | 36 | 7 | 269.1 | 29 | 0.08321 | 216.8 |
| R4-karisik-siparis | GA-yas1 | 188.3 | 3.525 | 188 | 184.9 | 192.8 | 30 | 29 | 31 | 7 | 260.5 | 29 | 0.02371 | 214.7 |
| R4-karisik-siparis | GA-yas4 | 191.1 | 4.911 | 190.9 | 184.8 | 198.4 | 30.4 | 29 | 32 | 7 | 261.4 | 29 | 0.08494 | 214.3 |
| R4-karisik-siparis | GA-perm | 186.6 | 4.763 | 185.7 | 180.4 | 191.9 | 31.4 | 28 | 33 | 7 | 284.9 | 29 | 0.08541 | 214.9 |
| R4-karisik-siparis | GA-FIFO | 213.1 | 1.896 | 213.3 | 210.1 | 215.2 | 71.6 | 71 | 72 | 7 | 275.4 | 72 | 0.09524 | 211.1 |

## Eşleşmiş testler (Wilcoxon, aynı tohumlar), Holm düzeltmesi ve Vargha–Delaney A12

p_holm: aynı örnekteki bütün ikili karşılaştırmalar üzerinden Holm düzeltmeli p.

| instance | A | B | wilcoxon_W | p | A12(A<B) | etki | p_holm | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | GA-E8 | GA-takma | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-E8 | GA-yas1 | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-E8 | GA-yas4 | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-E8 | GA-perm | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-E8 | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-takma | GA-yas1 | 7 | 1 | 0.28 | büyük | 1 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-takma | GA-yas4 | 4 | 0.4375 | 0.32 | orta | 1 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-takma | GA-perm | 3 | 0.3125 | 0.28 | büyük | 1 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-takma | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-yas1 | GA-yas4 | 5 | 0.625 | 0.56 | küçük | 1 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-yas1 | GA-perm | 6 | 0.8125 | 0.44 | küçük | 1 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-yas1 | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-yas4 | GA-perm | 6 | 0.8125 | 0.48 | ihmal edilebilir | 1 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-yas4 | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R1-cakmaklik | GA-perm | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-E8 | GA-takma | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-E8 | GA-yas1 | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-E8 | GA-yas4 | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-E8 | GA-perm | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-E8 | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-takma | GA-yas1 | 0 | 0.0625 | 0 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-takma | GA-yas4 | 0 | 0.0625 | 0.04 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-takma | GA-perm | 0 | 0.0625 | 0 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-takma | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-yas1 | GA-yas4 | 5 | 0.625 | 0.6 | küçük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-yas1 | GA-perm | 4 | 0.4375 | 0.36 | orta | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-yas1 | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-yas4 | GA-perm | 3 | 0.3125 | 0.24 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-yas4 | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |
| R4-karisik-siparis | GA-perm | GA-FIFO | 0 | 0.0625 | 1 | büyük | 0.9375 | fark yok (p_holm>=0.05) |

## Örnek başına Friedman (bloklar = tohumlar; sira_* = ortalama sıra, küçük iyi)

| instance | friedman_chi2 | p | bloklar | sira_GA-E8 | sira_GA-takma | sira_GA-yas1 | sira_GA-yas4 | sira_GA-perm | sira_GA-FIFO |
|---|---|---|---|---|---|---|---|---|---|
| R1-cakmaklik | 18.83 | 0.002069 | 5 | 1 | 4.2 | 3.4 | 3.2 | 3.2 | 6 |
| R4-karisik-siparis | 22.49 | 0.0004232 | 5 | 1 | 5 | 3.2 | 3.2 | 2.6 | 6 |

## Örnekler üzerinden Friedman + Holm (bloklar = örnekler, değer = ortalama f)

χ² = 9.714, p = 0.0837, 2 örnek; kontrol = en iyi ortalama sıra (GA-E8).

| algo | ortalama_sira | z | p | p_holm | sonuc |
|---|---|---|---|---|---|
| GA-E8 | 1 | nan | nan | nan | kontrol |
| GA-perm | 2 | 0.5345 | 0.593 | 0.593 | fark yok (p_holm>=0.05) |
| GA-yas4 | 3.5 | 1.336 | 0.1814 | 0.5443 | fark yok (p_holm>=0.05) |
| GA-yas1 | 3.5 | 1.336 | 0.1814 | 0.5443 | fark yok (p_holm>=0.05) |
| GA-takma | 5 | 2.138 | 0.03251 | 0.13 | fark yok (p_holm>=0.05) |
| GA-FIFO | 6 | 2.673 | 0.007526 | 0.03763 | kontrolden kötü |
