# e8b_pilot — sipariş bekleme karşılaştırması

f_ortak = M + 0,5·Y + 0,25·P + 0.05·B (B = Σ(F_s/24)², gün²); F_s = sipariş bitişi + hazır yaşı (gün).
Üretim: `python -m tools.e8b_karsilastir e8b_pilot --kontrol GA-takma`

## Ortalamalar

| instance | label | f_ortak | M_sa | Y | P | B | F_max_gun | F_ort_gun | F>3g | F>5g | f_std | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | GA-perm | 121.4 | 45.09 | 19 | 19.2 | 1241 | 7.603 | 4.458 | 37 | 23.6 | 1.606 | 5 |
| R1 | GA-yas4 | 121.7 | 45.12 | 20.8 | 20 | 1223 | 7.093 | 4.468 | 38.4 | 24.4 | 1.579 | 5 |
| R1 | GA-yas1 | 122.1 | 45.53 | 20 | 19.2 | 1235 | 7.341 | 4.47 | 37.8 | 25 | 2.514 | 5 |
| R1 | GA-takma | 122.5 | 44.72 | 15.4 | 18.4 | 1309 | 8.011 | 4.553 | 36 | 25.4 | 0.779 | 5 |
| R1 | GA-E8 | 125 | 45.03 | 15.2 | 17.6 | 1359 | 8.094 | 4.624 | 36.2 | 25.8 | 0.414 | 5 |
| R1 | GA-FIFO | 129 | 46.66 | 23.8 | 53 | 1144 | 6.935 | 4.388 | 37.4 | 24.8 | 2.152 | 5 |
| R4 | GA-perm | 186.6 | 90.92 | 35.4 | 31.4 | 1402 | 9.191 | 4.373 | 43 | 21.8 | 4.763 | 5 |
| R4 | GA-yas1 | 188.3 | 88.73 | 34.6 | 30 | 1496 | 8.975 | 4.585 | 45.2 | 24.6 | 3.525 | 5 |
| R4 | GA-yas4 | 191.1 | 90.13 | 35.6 | 30.4 | 1512 | 8.89 | 4.615 | 46 | 25 | 4.911 | 5 |
| R4 | GA-takma | 199.2 | 91.38 | 31 | 33.8 | 1676 | 10.35 | 4.776 | 45.6 | 25.6 | 0.786 | 5 |
| R4 | GA-FIFO | 213.1 | 92.02 | 42.2 | 71.6 | 1642 | 8.71 | 5.02 | 57.4 | 25.6 | 1.896 | 5 |
| R4 | GA-E8 | 220.5 | 90.3 | 26.2 | 28.4 | 2200 | 10.46 | 5.494 | 50.6 | 30.8 | 8.121 | 5 |

## Kontrol (GA-takma) vs rakipler — eşli Wilcoxon, örnek × ölçü içinde Holm

fark_yuzde = (rakip − kontrol) / rakip; pozitif: kontrol küçük (iyi). A12 = P(kontrol < rakip).

| instance | rakip | olcu | kontrol | rakip_ort | fark_yuzde | p_holm | A12 | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1 | GA-E8 | f_ortak | 122.5 | 125 | 2.007 | 0.3125 | 1 | fark yok |
| R1 | GA-E8 | M_sa | 44.72 | 45.03 | 0.7021 | 0.75 | 0.68 | fark yok |
| R1 | GA-E8 | Y | 15.4 | 15.2 | -1.316 | 1 | 0.44 | fark yok |
| R1 | GA-E8 | P | 18.4 | 17.6 | -4.545 | 1 | 0.3 | fark yok |
| R1 | GA-E8 | B | 1309 | 1359 | 3.669 | 0.3125 | 1 | fark yok |
| R1 | GA-E8 | F_max_gun | 8.011 | 8.094 | 1.025 | 0.3125 | 0.84 | fark yok |
| R1 | GA-E8 | F_ort_gun | 4.553 | 4.624 | 1.54 | 0.3125 | 1 | fark yok |
| R1 | GA-E8 | F>3g | 36 | 36.2 | 0.5525 | 1 | 0.6 | fark yok |
| R1 | GA-E8 | F>5g | 25.4 | 25.8 | 1.55 | 1 | 0.62 | fark yok |
| R1 | GA-FIFO | f_ortak | 122.5 | 129 | 5.093 | 0.3125 | 1 | fark yok |
| R1 | GA-FIFO | M_sa | 44.72 | 46.66 | 4.162 | 0.625 | 0.92 | fark yok |
| R1 | GA-FIFO | Y | 15.4 | 23.8 | 35.29 | 0.3125 | 1 | fark yok |
| R1 | GA-FIFO | P | 18.4 | 53 | 65.28 | 0.3125 | 1 | fark yok |
| R1 | GA-FIFO | B | 1309 | 1144 | -14.37 | 0.3125 | 0 | fark yok |
| R1 | GA-FIFO | F_max_gun | 8.011 | 6.935 | -15.51 | 0.3125 | 0 | fark yok |
| R1 | GA-FIFO | F_ort_gun | 4.553 | 4.388 | -3.755 | 0.3125 | 0 | fark yok |
| R1 | GA-FIFO | F>3g | 36 | 37.4 | 3.743 | 0.75 | 0.8 | fark yok |
| R1 | GA-FIFO | F>5g | 25.4 | 24.8 | -2.419 | 1 | 0.32 | fark yok |
| R1 | GA-perm | f_ortak | 122.5 | 121.4 | -0.848 | 0.9375 | 0.28 | fark yok |
| R1 | GA-perm | M_sa | 44.72 | 45.09 | 0.8401 | 0.75 | 0.74 | fark yok |
| R1 | GA-perm | Y | 15.4 | 19 | 18.95 | 0.3125 | 1 | fark yok |
| R1 | GA-perm | P | 18.4 | 19.2 | 4.167 | 1 | 0.7 | fark yok |
| R1 | GA-perm | B | 1309 | 1241 | -5.495 | 0.3125 | 0 | fark yok |
| R1 | GA-perm | F_max_gun | 8.011 | 7.603 | -5.36 | 0.3125 | 0 | fark yok |
| R1 | GA-perm | F_ort_gun | 4.553 | 4.458 | -2.131 | 0.3125 | 0 | fark yok |
| R1 | GA-perm | F>3g | 36 | 37 | 2.703 | 0.75 | 0.8 | fark yok |
| R1 | GA-perm | F>5g | 25.4 | 23.6 | -7.627 | 1 | 0.16 | fark yok |
| R1 | GA-yas1 | f_ortak | 122.5 | 122.1 | -0.3171 | 1 | 0.28 | fark yok |
| R1 | GA-yas1 | M_sa | 44.72 | 45.53 | 1.795 | 0.75 | 0.76 | fark yok |
| R1 | GA-yas1 | Y | 15.4 | 20 | 23 | 0.3125 | 1 | fark yok |
| R1 | GA-yas1 | P | 18.4 | 19.2 | 4.167 | 1 | 0.72 | fark yok |
| R1 | GA-yas1 | B | 1309 | 1235 | -6.001 | 0.3125 | 0 | fark yok |
| R1 | GA-yas1 | F_max_gun | 8.011 | 7.341 | -9.124 | 0.3125 | 0 | fark yok |
| R1 | GA-yas1 | F_ort_gun | 4.553 | 4.47 | -1.857 | 0.3125 | 0 | fark yok |
| R1 | GA-yas1 | F>3g | 36 | 37.8 | 4.762 | 0.3125 | 1 | fark yok |
| R1 | GA-yas1 | F>5g | 25.4 | 25 | -1.6 | 1 | 0.38 | fark yok |
| R1 | GA-yas4 | f_ortak | 122.5 | 121.7 | -0.6377 | 0.9375 | 0.32 | fark yok |
| R1 | GA-yas4 | M_sa | 44.72 | 45.11 | 0.885 | 0.75 | 0.8 | fark yok |
| R1 | GA-yas4 | Y | 15.4 | 20.8 | 25.96 | 0.3125 | 1 | fark yok |
| R1 | GA-yas4 | P | 18.4 | 20 | 8 | 0.3125 | 0.86 | fark yok |
| R1 | GA-yas4 | B | 1309 | 1223 | -6.99 | 0.3125 | 0 | fark yok |
| R1 | GA-yas4 | F_max_gun | 8.011 | 7.093 | -12.95 | 0.3125 | 0 | fark yok |
| R1 | GA-yas4 | F_ort_gun | 4.553 | 4.468 | -1.914 | 0.3125 | 0 | fark yok |
| R1 | GA-yas4 | F>3g | 36 | 38.4 | 6.25 | 0.3125 | 1 | fark yok |
| R1 | GA-yas4 | F>5g | 25.4 | 24.4 | -4.098 | 1 | 0.28 | fark yok |
| R4 | GA-E8 | f_ortak | 199.2 | 220.5 | 9.684 | 0.3125 | 1 | fark yok |
| R4 | GA-E8 | M_sa | 91.38 | 90.3 | -1.196 | 1 | 0.36 | fark yok |
| R4 | GA-E8 | Y | 31 | 26.2 | -18.32 | 0.375 | 0.06 | fark yok |
| R4 | GA-E8 | P | 33.8 | 28.4 | -19.01 | 0.3125 | 0 | fark yok |
| R4 | GA-E8 | B | 1676 | 2200 | 23.8 | 0.3125 | 1 | fark yok |
| R4 | GA-E8 | F_max_gun | 10.35 | 10.46 | 1.092 | 0.4375 | 0.72 | fark yok |
| R4 | GA-E8 | F_ort_gun | 4.776 | 5.494 | 13.06 | 0.3125 | 1 | fark yok |
| R4 | GA-E8 | F>3g | 45.6 | 50.6 | 9.881 | 0.5 | 0.9 | fark yok |
| R4 | GA-E8 | F>5g | 25.6 | 30.8 | 16.88 | 0.3125 | 1 | fark yok |
| R4 | GA-FIFO | f_ortak | 199.2 | 213.1 | 6.544 | 0.3125 | 1 | fark yok |
| R4 | GA-FIFO | M_sa | 91.38 | 92.02 | 0.6879 | 1 | 0.64 | fark yok |
| R4 | GA-FIFO | Y | 31 | 42.2 | 26.54 | 0.3125 | 1 | fark yok |
| R4 | GA-FIFO | P | 33.8 | 71.6 | 52.79 | 0.3125 | 1 | fark yok |
| R4 | GA-FIFO | B | 1676 | 1642 | -2.118 | 0.625 | 0.28 | fark yok |
| R4 | GA-FIFO | F_max_gun | 10.35 | 8.71 | -18.8 | 0.3125 | 0 | fark yok |
| R4 | GA-FIFO | F_ort_gun | 4.776 | 5.02 | 4.846 | 0.3125 | 0.92 | fark yok |
| R4 | GA-FIFO | F>3g | 45.6 | 57.4 | 20.56 | 0.3125 | 1 | fark yok |
| R4 | GA-FIFO | F>5g | 25.6 | 25.6 | 0 | 1 | 0.48 | fark yok |
| R4 | GA-perm | f_ortak | 199.2 | 186.6 | -6.731 | 0.3125 | 0 | fark yok |
| R4 | GA-perm | M_sa | 91.38 | 90.92 | -0.5126 | 1 | 0.44 | fark yok |
| R4 | GA-perm | Y | 31 | 35.4 | 12.43 | 0.3125 | 0.9 | fark yok |
| R4 | GA-perm | P | 33.8 | 31.4 | -7.643 | 0.375 | 0.16 | fark yok |
| R4 | GA-perm | B | 1676 | 1402 | -19.53 | 0.3125 | 0 | fark yok |
| R4 | GA-perm | F_max_gun | 10.35 | 9.191 | -12.59 | 0.3125 | 0 | fark yok |
| R4 | GA-perm | F_ort_gun | 4.776 | 4.373 | -9.212 | 0.3125 | 0 | fark yok |
| R4 | GA-perm | F>3g | 45.6 | 43 | -6.046 | 1 | 0.32 | fark yok |
| R4 | GA-perm | F>5g | 25.6 | 21.8 | -17.43 | 0.3125 | 0 | fark yok |
| R4 | GA-yas1 | f_ortak | 199.2 | 188.3 | -5.758 | 0.3125 | 0 | fark yok |
| R4 | GA-yas1 | M_sa | 91.38 | 88.73 | -2.993 | 0.3125 | 0.16 | fark yok |
| R4 | GA-yas1 | Y | 31 | 34.6 | 10.4 | 0.375 | 0.88 | fark yok |
| R4 | GA-yas1 | P | 33.8 | 30 | -12.67 | 0.375 | 0.1 | fark yok |
| R4 | GA-yas1 | B | 1676 | 1496 | -12.08 | 0.3125 | 0 | fark yok |
| R4 | GA-yas1 | F_max_gun | 10.35 | 8.976 | -15.29 | 0.3125 | 0 | fark yok |
| R4 | GA-yas1 | F_ort_gun | 4.776 | 4.585 | -4.173 | 0.3125 | 0.04 | fark yok |
| R4 | GA-yas1 | F>3g | 45.6 | 45.2 | -0.885 | 1 | 0.44 | fark yok |
| R4 | GA-yas1 | F>5g | 25.6 | 24.6 | -4.065 | 0.75 | 0.22 | fark yok |
| R4 | GA-yas4 | f_ortak | 199.2 | 191.1 | -4.2 | 0.3125 | 0.04 | fark yok |
| R4 | GA-yas4 | M_sa | 91.38 | 90.13 | -1.392 | 1 | 0.32 | fark yok |
| R4 | GA-yas4 | Y | 31 | 35.6 | 12.92 | 0.375 | 0.94 | fark yok |
| R4 | GA-yas4 | P | 33.8 | 30.4 | -11.18 | 0.375 | 0.1 | fark yok |
| R4 | GA-yas4 | B | 1676 | 1512 | -10.88 | 0.3125 | 0 | fark yok |
| R4 | GA-yas4 | F_max_gun | 10.35 | 8.89 | -16.39 | 0.3125 | 0 | fark yok |
| R4 | GA-yas4 | F_ort_gun | 4.776 | 4.615 | -3.497 | 0.3125 | 0.16 | fark yok |
| R4 | GA-yas4 | F>3g | 45.6 | 46 | 0.8696 | 1 | 0.4 | fark yok |
| R4 | GA-yas4 | F>5g | 25.6 | 25 | -2.4 | 1 | 0.34 | fark yok |
