# e8b_rect — sipariş bekleme karşılaştırması

f_ortak = M + 0,5·Y + 0,25·P + 0.05·B (B = Σ(F_s/24)², gün²); F_s = sipariş bitişi + hazır yaşı (gün).
Üretim: `python -m tools.e8b_karsilastir e8b_rect --kontrol GA`

## Ortalamalar

| instance | label | f_ortak | M_sa | Y | P | B | F_max_gun | F_ort_gun | F>3g | F>5g | f_std | n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | GA | 120.8 | 45 | 18.07 | 18.93 | 1242 | 7.697 | 4.46 | 38.43 | 22.73 | 1.49 | 30 |
| R1 | SA | 122 | 45.74 | 17.6 | 18.17 | 1257 | 7.838 | 4.483 | 38.83 | 22.57 | 2.237 | 30 |
| R1 | GA-takma | 122.8 | 44.78 | 15.97 | 18.6 | 1308 | 8.001 | 4.548 | 36.73 | 24.8 | 0.938 | 30 |
| R1 | GA-E8 | 126.1 | 45.62 | 14.87 | 16.77 | 1377 | 8.133 | 4.658 | 37.37 | 25.87 | 3.256 | 30 |
| R1 | GA-FIFO | 128.1 | 45.5 | 24.37 | 53 | 1143 | 6.932 | 4.39 | 38 | 24.77 | 1.021 | 30 |
| R2 | SA | 75.74 | 12.49 | 10.13 | 13.67 | 1095 | 7.124 | 3.967 | 34 | 20.23 | 0.656 | 30 |
| R2 | GA | 76.32 | 12.58 | 10.7 | 14.17 | 1097 | 7.132 | 3.968 | 34 | 20.3 | 0.607 | 30 |
| R2 | GA-takma | 76.69 | 12.41 | 10.17 | 14.33 | 1112 | 7.152 | 3.99 | 34 | 20.6 | 0.584 | 30 |
| R2 | GA-E8 | 77.42 | 12.51 | 9.867 | 13.27 | 1133 | 7.238 | 4.027 | 34.03 | 21.03 | 0.689 | 30 |
| R2 | GA-FIFO | 88.09 | 12.78 | 16.7 | 55 | 1064 | 6.977 | 3.957 | 34 | 19.27 | 0.901 | 30 |
| R3 | SA | 42.7 | 8.507 | 8 | 13.47 | 536.5 | 7.141 | 3.26 | 21.17 | 8.5 | 0.141 | 30 |
| R3 | GA | 42.77 | 8.574 | 8 | 13.53 | 536.3 | 7.153 | 3.256 | 21.07 | 8.467 | 0.14 | 30 |
| R3 | GA-takma | 42.98 | 8.488 | 8 | 14.17 | 538.9 | 7.132 | 3.262 | 21.87 | 8.4 | 0.141 | 30 |
| R3 | GA-E8 | 43 | 8.496 | 8 | 13.57 | 542.3 | 7.152 | 3.271 | 21.9 | 8.8 | 0.115 | 30 |
| R3 | GA-FIFO | 48.16 | 8.622 | 8.033 | 37 | 525.5 | 7.004 | 3.249 | 21.17 | 8.233 | 0.137 | 30 |
| R4 | SA | 185.7 | 90.81 | 33.07 | 29.63 | 1419 | 9.333 | 4.383 | 41.47 | 21.93 | 4.021 | 30 |
| R4 | GA | 187.9 | 91.49 | 35.03 | 30.1 | 1428 | 9.388 | 4.394 | 41.1 | 21.87 | 4.39 | 30 |
| R4 | GA-takma | 196.4 | 90.99 | 31 | 32.33 | 1637 | 10.34 | 4.719 | 44.73 | 24.7 | 3.442 | 30 |
| R4 | GA-FIFO | 213.4 | 92.76 | 43.97 | 71.27 | 1617 | 8.715 | 4.965 | 56.03 | 25.37 | 1.972 | 30 |
| R4 | GA-E8 | 224.2 | 90.57 | 27.13 | 28.57 | 2259 | 10.49 | 5.615 | 50.77 | 31.97 | 11.62 | 30 |
| R5 | SA | 101.9 | 75.2 | 10.37 | 9.8 | 381 | 9.015 | 6.581 | 7.967 | 6 | 1.995 | 30 |
| R5 | GA | 104.5 | 76.77 | 11.97 | 9.967 | 385.1 | 9.035 | 6.625 | 7.933 | 5.933 | 2.328 | 30 |
| R5 | GA-takma | 104.5 | 76.62 | 11.53 | 9.9 | 393.3 | 9.1 | 6.703 | 7.9 | 5.967 | 2.628 | 30 |
| R5 | GA-E8 | 105.6 | 77.04 | 11.13 | 9.3 | 413.7 | 9.367 | 6.867 | 7.933 | 6 | 2.383 | 30 |
| R5 | GA-FIFO | 147.1 | 107.6 | 27.5 | 31.47 | 357.5 | 7.949 | 6.601 | 8 | 7.033 | 2.797 | 30 |

## Kontrol (GA) vs rakipler — eşli Wilcoxon, örnek × ölçü içinde Holm

fark_yuzde = (rakip − kontrol) / rakip; pozitif: kontrol küçük (iyi). A12 = P(kontrol < rakip).

| instance | rakip | olcu | kontrol | rakip_ort | fark_yuzde | p_holm | A12 | sonuc |
|---|---|---|---|---|---|---|---|---|
| R1 | GA-E8 | f_ortak | 120.8 | 126.1 | 4.178 | 0 | 0.9722 | kontrol iyi |
| R1 | GA-E8 | M_sa | 45 | 45.63 | 1.377 | 0.2449 | 0.5422 | fark yok |
| R1 | GA-E8 | Y | 18.07 | 14.87 | -21.52 | 0 | 0.0344 | rakip iyi |
| R1 | GA-E8 | P | 18.93 | 16.77 | -12.92 | 0.0002 | 0.1417 | rakip iyi |
| R1 | GA-E8 | B | 1242 | 1377 | 9.85 | 0 | 1 | kontrol iyi |
| R1 | GA-E8 | F_max_gun | 7.697 | 8.133 | 5.371 | 0 | 0.9511 | kontrol iyi |
| R1 | GA-E8 | F_ort_gun | 4.46 | 4.658 | 4.246 | 0 | 1 | kontrol iyi |
| R1 | GA-E8 | F>3g | 38.43 | 37.37 | -2.855 | 0.0208 | 0.2117 | rakip iyi |
| R1 | GA-E8 | F>5g | 22.73 | 25.87 | 12.11 | 0 | 0.9356 | kontrol iyi |
| R1 | GA-FIFO | f_ortak | 120.8 | 128.1 | 5.657 | 0 | 1 | kontrol iyi |
| R1 | GA-FIFO | M_sa | 45 | 45.5 | 1.096 | 0.0083 | 0.7322 | kontrol iyi |
| R1 | GA-FIFO | Y | 18.07 | 24.37 | 25.86 | 0 | 0.9978 | kontrol iyi |
| R1 | GA-FIFO | P | 18.93 | 53 | 64.28 | 0 | 1 | kontrol iyi |
| R1 | GA-FIFO | B | 1242 | 1143 | -8.605 | 0 | 0 | rakip iyi |
| R1 | GA-FIFO | F_max_gun | 7.697 | 6.932 | -11.03 | 0 | 0 | rakip iyi |
| R1 | GA-FIFO | F_ort_gun | 4.46 | 4.39 | -1.603 | 0 | 0.0722 | rakip iyi |
| R1 | GA-FIFO | F>3g | 38.43 | 38 | -1.14 | 0.1408 | 0.3811 | fark yok |
| R1 | GA-FIFO | F>5g | 22.73 | 24.77 | 8.21 | 0.0003 | 0.8294 | kontrol iyi |
| R1 | GA-takma | f_ortak | 120.8 | 122.8 | 1.583 | 0 | 0.9056 | kontrol iyi |
| R1 | GA-takma | M_sa | 45 | 44.78 | -0.4884 | 0.0468 | 0.3733 | rakip iyi |
| R1 | GA-takma | Y | 18.07 | 15.97 | -13.15 | 0.0001 | 0.11 | rakip iyi |
| R1 | GA-takma | P | 18.93 | 18.6 | -1.792 | 0.2685 | 0.4467 | fark yok |
| R1 | GA-takma | B | 1242 | 1308 | 5.041 | 0 | 0.9844 | kontrol iyi |
| R1 | GA-takma | F_max_gun | 7.697 | 8.001 | 3.801 | 0 | 0.8956 | kontrol iyi |
| R1 | GA-takma | F_ort_gun | 4.46 | 4.548 | 1.928 | 0 | 0.9767 | kontrol iyi |
| R1 | GA-takma | F>3g | 38.43 | 36.73 | -4.628 | 0.0001 | 0.1067 | rakip iyi |
| R1 | GA-takma | F>5g | 22.73 | 24.8 | 8.333 | 0.0001 | 0.8489 | kontrol iyi |
| R1 | SA | f_ortak | 120.8 | 122 | 0.9103 | 0.0015 | 0.6667 | kontrol iyi |
| R1 | SA | M_sa | 45 | 45.74 | 1.63 | 0.0075 | 0.7133 | kontrol iyi |
| R1 | SA | Y | 18.07 | 17.6 | -2.651 | 0.3557 | 0.3956 | fark yok |
| R1 | SA | P | 18.93 | 18.17 | -4.22 | 0.1494 | 0.3694 | fark yok |
| R1 | SA | B | 1242 | 1257 | 1.256 | 0.0155 | 0.6567 | kontrol iyi |
| R1 | SA | F_max_gun | 7.697 | 7.838 | 1.805 | 0.0026 | 0.7167 | kontrol iyi |
| R1 | SA | F_ort_gun | 4.46 | 4.483 | 0.5228 | 0.0961 | 0.61 | fark yok |
| R1 | SA | F>3g | 38.43 | 38.83 | 1.03 | 0.188 | 0.6067 | fark yok |
| R1 | SA | F>5g | 22.73 | 22.57 | -0.7386 | 0.7181 | 0.45 | fark yok |
| R2 | GA-E8 | f_ortak | 76.32 | 77.42 | 1.42 | 0 | 0.8933 | kontrol iyi |
| R2 | GA-E8 | M_sa | 12.58 | 12.51 | -0.5867 | 0.292 | 0.4211 | fark yok |
| R2 | GA-E8 | Y | 10.7 | 9.867 | -8.446 | 0.0005 | 0.1883 | rakip iyi |
| R2 | GA-E8 | P | 14.17 | 13.27 | -6.784 | 0.0006 | 0.2356 | rakip iyi |
| R2 | GA-E8 | B | 1097 | 1133 | 3.203 | 0 | 1 | kontrol iyi |
| R2 | GA-E8 | F_max_gun | 7.132 | 7.238 | 1.46 | 0 | 0.8989 | kontrol iyi |
| R2 | GA-E8 | F_ort_gun | 3.968 | 4.027 | 1.473 | 0 | 0.9967 | kontrol iyi |
| R2 | GA-E8 | F>3g | 34 | 34.03 | 0.0979 | 1 | 0.5167 | fark yok |
| R2 | GA-E8 | F>5g | 20.3 | 21.03 | 3.486 | 0.0001 | 0.7961 | kontrol iyi |
| R2 | GA-FIFO | f_ortak | 76.32 | 88.09 | 13.35 | 0 | 1 | kontrol iyi |
| R2 | GA-FIFO | M_sa | 12.58 | 12.78 | 1.563 | 0.0045 | 0.7344 | kontrol iyi |
| R2 | GA-FIFO | Y | 10.7 | 16.7 | 35.93 | 0 | 1 | kontrol iyi |
| R2 | GA-FIFO | P | 14.17 | 55 | 74.24 | 0 | 1 | kontrol iyi |
| R2 | GA-FIFO | B | 1097 | 1064 | -3.091 | 0 | 0 | rakip iyi |
| R2 | GA-FIFO | F_max_gun | 7.132 | 6.977 | -2.226 | 0 | 0 | rakip iyi |
| R2 | GA-FIFO | F_ort_gun | 3.968 | 3.957 | -0.2727 | 0.0174 | 0.3044 | rakip iyi |
| R2 | GA-FIFO | F>3g | 34 | 34 | 0 | 1 | 0.5 | fark yok |
| R2 | GA-FIFO | F>5g | 20.3 | 19.27 | -5.363 | 0 | 0.1017 | rakip iyi |
| R2 | GA-takma | f_ortak | 76.32 | 76.69 | 0.482 | 0.0128 | 0.66 | kontrol iyi |
| R2 | GA-takma | M_sa | 12.58 | 12.41 | -1.346 | 0.0279 | 0.3233 | rakip iyi |
| R2 | GA-takma | Y | 10.7 | 10.17 | -5.246 | 0.0094 | 0.2972 | rakip iyi |
| R2 | GA-takma | P | 14.17 | 14.33 | 1.163 | 0.5923 | 0.5411 | fark yok |
| R2 | GA-takma | B | 1097 | 1112 | 1.37 | 0 | 0.9089 | kontrol iyi |
| R2 | GA-takma | F_max_gun | 7.132 | 7.152 | 0.2852 | 0.4571 | 0.6156 | fark yok |
| R2 | GA-takma | F_ort_gun | 3.968 | 3.99 | 0.554 | 0.0001 | 0.8389 | kontrol iyi |
| R2 | GA-takma | F>3g | 34 | 34 | 0 | 1 | 0.5 | fark yok |
| R2 | GA-takma | F>5g | 20.3 | 20.6 | 1.456 | 0.3403 | 0.6061 | fark yok |
| R2 | SA | f_ortak | 76.32 | 75.74 | -0.7715 | 0.007 | 0.2611 | rakip iyi |
| R2 | SA | M_sa | 12.58 | 12.49 | -0.6917 | 0.292 | 0.4122 | fark yok |
| R2 | SA | Y | 10.7 | 10.13 | -5.592 | 0.0139 | 0.3167 | rakip iyi |
| R2 | SA | P | 14.17 | 13.67 | -3.659 | 0.0577 | 0.34 | fark yok |
| R2 | SA | B | 1097 | 1095 | -0.1636 | 0.4645 | 0.4233 | fark yok |
| R2 | SA | F_max_gun | 7.132 | 7.124 | -0.1182 | 0.5838 | 0.4461 | fark yok |
| R2 | SA | F_ort_gun | 3.968 | 3.967 | -0.0349 | 0.8236 | 0.4756 | fark yok |
| R2 | SA | F>3g | 34 | 34 | 0 | 1 | 0.5 | fark yok |
| R2 | SA | F>5g | 20.3 | 20.23 | -0.3295 | 0.6143 | 0.495 | fark yok |
| R3 | GA-E8 | f_ortak | 42.77 | 43 | 0.5331 | 0 | 0.9022 | kontrol iyi |
| R3 | GA-E8 | M_sa | 8.573 | 8.496 | -0.9072 | 0.0097 | 0.2711 | rakip iyi |
| R3 | GA-E8 | Y | 8 | 8 | 0 | 1 | 0.5 | fark yok |
| R3 | GA-E8 | P | 13.53 | 13.57 | 0.2457 | 1 | 0.525 | fark yok |
| R3 | GA-E8 | B | 536.3 | 542.3 | 1.099 | 0 | 0.9856 | kontrol iyi |
| R3 | GA-E8 | F_max_gun | 7.153 | 7.152 | -0.0243 | 0.8192 | 0.5233 | fark yok |
| R3 | GA-E8 | F_ort_gun | 3.256 | 3.271 | 0.452 | 0 | 0.9167 | kontrol iyi |
| R3 | GA-E8 | F>3g | 21.07 | 21.9 | 3.805 | 0 | 0.9167 | kontrol iyi |
| R3 | GA-E8 | F>5g | 8.467 | 8.8 | 3.788 | 0.0301 | 0.6667 | kontrol iyi |
| R3 | GA-FIFO | f_ortak | 42.77 | 48.16 | 11.19 | 0 | 1 | kontrol iyi |
| R3 | GA-FIFO | M_sa | 8.573 | 8.622 | 0.5665 | 0.1142 | 0.5967 | fark yok |
| R3 | GA-FIFO | Y | 8 | 8.033 | 0.4149 | 1 | 0.5167 | fark yok |
| R3 | GA-FIFO | P | 13.53 | 37 | 63.42 | 0 | 1 | kontrol iyi |
| R3 | GA-FIFO | B | 536.3 | 525.5 | -2.074 | 0 | 0 | rakip iyi |
| R3 | GA-FIFO | F_max_gun | 7.153 | 7.004 | -2.126 | 0 | 0 | rakip iyi |
| R3 | GA-FIFO | F_ort_gun | 3.256 | 3.249 | -0.2149 | 0 | 0.2233 | rakip iyi |
| R3 | GA-FIFO | F>3g | 21.07 | 21.17 | 0.4724 | 0.3594 | 0.55 | fark yok |
| R3 | GA-FIFO | F>5g | 8.467 | 8.233 | -2.834 | 0.2687 | 0.4067 | fark yok |
| R3 | GA-takma | f_ortak | 42.77 | 42.98 | 0.4715 | 0 | 0.8656 | kontrol iyi |
| R3 | GA-takma | M_sa | 8.573 | 8.488 | -1.004 | 0.0063 | 0.2433 | rakip iyi |
| R3 | GA-takma | Y | 8 | 8 | 0 | 1 | 0.5 | fark yok |
| R3 | GA-takma | P | 13.53 | 14.17 | 4.471 | 0.0161 | 0.7128 | kontrol iyi |
| R3 | GA-takma | B | 536.3 | 538.9 | 0.4809 | 0 | 0.8578 | kontrol iyi |
| R3 | GA-takma | F_max_gun | 7.153 | 7.132 | -0.2924 | 0.2326 | 0.3411 | fark yok |
| R3 | GA-takma | F_ort_gun | 3.256 | 3.262 | 0.165 | 0.0051 | 0.7111 | kontrol iyi |
| R3 | GA-takma | F>3g | 21.07 | 21.87 | 3.659 | 0 | 0.9 | kontrol iyi |
| R3 | GA-takma | F>5g | 8.467 | 8.4 | -0.7937 | 1 | 0.4667 | fark yok |
| R3 | SA | f_ortak | 42.77 | 42.7 | -0.1727 | 0.0636 | 0.3633 | fark yok |
| R3 | SA | M_sa | 8.573 | 8.507 | -0.7844 | 0.0186 | 0.3028 | rakip iyi |
| R3 | SA | Y | 8 | 8 | 0 | 1 | 0.5 | fark yok |
| R3 | SA | P | 13.53 | 13.47 | -0.495 | 1 | 0.4944 | fark yok |
| R3 | SA | B | 536.3 | 536.5 | 0.0359 | 0.7303 | 0.5367 | fark yok |
| R3 | SA | F_max_gun | 7.153 | 7.141 | -0.1655 | 0.6503 | 0.4372 | fark yok |
| R3 | SA | F_ort_gun | 3.256 | 3.26 | 0.1061 | 0.0879 | 0.6278 | fark yok |
| R3 | SA | F>3g | 21.07 | 21.17 | 0.4724 | 0.3594 | 0.55 | fark yok |
| R3 | SA | F>5g | 8.467 | 8.5 | 0.3922 | 1 | 0.5244 | fark yok |
| R4 | GA-E8 | f_ortak | 187.9 | 224.2 | 16.19 | 0 | 1 | kontrol iyi |
| R4 | GA-E8 | M_sa | 91.49 | 90.57 | -1.026 | 0.8965 | 0.4378 | fark yok |
| R4 | GA-E8 | Y | 35.03 | 27.13 | -29.12 | 0 | 0.0011 | rakip iyi |
| R4 | GA-E8 | P | 30.1 | 28.57 | -5.368 | 0.001 | 0.2217 | rakip iyi |
| R4 | GA-E8 | B | 1428 | 2259 | 36.79 | 0 | 1 | kontrol iyi |
| R4 | GA-E8 | F_max_gun | 9.388 | 10.49 | 10.52 | 0 | 0.9889 | kontrol iyi |
| R4 | GA-E8 | F_ort_gun | 4.394 | 5.615 | 21.74 | 0 | 1 | kontrol iyi |
| R4 | GA-E8 | F>3g | 41.1 | 50.77 | 19.04 | 0 | 0.9994 | kontrol iyi |
| R4 | GA-E8 | F>5g | 21.87 | 31.97 | 31.6 | 0 | 1 | kontrol iyi |
| R4 | GA-FIFO | f_ortak | 187.9 | 213.4 | 11.95 | 0 | 1 | kontrol iyi |
| R4 | GA-FIFO | M_sa | 91.49 | 92.76 | 1.367 | 0.4377 | 0.6022 | fark yok |
| R4 | GA-FIFO | Y | 35.03 | 43.97 | 20.32 | 0 | 0.9967 | kontrol iyi |
| R4 | GA-FIFO | P | 30.1 | 71.27 | 57.76 | 0 | 1 | kontrol iyi |
| R4 | GA-FIFO | B | 1428 | 1617 | 11.72 | 0 | 1 | kontrol iyi |
| R4 | GA-FIFO | F_max_gun | 9.388 | 8.716 | -7.719 | 0 | 0.0133 | rakip iyi |
| R4 | GA-FIFO | F_ort_gun | 4.394 | 4.965 | 11.5 | 0 | 1 | kontrol iyi |
| R4 | GA-FIFO | F>3g | 41.1 | 56.03 | 26.65 | 0 | 1 | kontrol iyi |
| R4 | GA-FIFO | F>5g | 21.87 | 25.37 | 13.8 | 0 | 0.9033 | kontrol iyi |
| R4 | GA-takma | f_ortak | 187.9 | 196.4 | 4.328 | 0 | 0.93 | kontrol iyi |
| R4 | GA-takma | M_sa | 91.49 | 90.99 | -0.5564 | 0.8965 | 0.4667 | fark yok |
| R4 | GA-takma | Y | 35.03 | 31 | -13.01 | 0 | 0.1022 | rakip iyi |
| R4 | GA-takma | P | 30.1 | 32.33 | 6.907 | 0.0001 | 0.8267 | kontrol iyi |
| R4 | GA-takma | B | 1428 | 1637 | 12.79 | 0 | 1 | kontrol iyi |
| R4 | GA-takma | F_max_gun | 9.388 | 10.34 | 9.241 | 0 | 0.9311 | kontrol iyi |
| R4 | GA-takma | F_ort_gun | 4.394 | 4.719 | 6.876 | 0 | 1 | kontrol iyi |
| R4 | GA-takma | F>3g | 41.1 | 44.73 | 8.122 | 0 | 0.915 | kontrol iyi |
| R4 | GA-takma | F>5g | 21.87 | 24.7 | 11.47 | 0 | 0.9522 | kontrol iyi |
| R4 | SA | f_ortak | 187.9 | 185.7 | -1.195 | 0.031 | 0.3467 | rakip iyi |
| R4 | SA | M_sa | 91.49 | 90.81 | -0.752 | 0.8965 | 0.4367 | fark yok |
| R4 | SA | Y | 35.03 | 33.07 | -5.948 | 0.0086 | 0.2761 | rakip iyi |
| R4 | SA | P | 30.1 | 29.63 | -1.575 | 0.3093 | 0.4394 | fark yok |
| R4 | SA | B | 1428 | 1419 | -0.6139 | 0.5699 | 0.4211 | fark yok |
| R4 | SA | F_max_gun | 9.388 | 9.333 | -0.5883 | 0.4771 | 0.4789 | fark yok |
| R4 | SA | F_ort_gun | 4.394 | 4.383 | -0.261 | 0.6263 | 0.4456 | fark yok |
| R4 | SA | F>3g | 41.1 | 41.47 | 0.8842 | 0.6449 | 0.5367 | fark yok |
| R4 | SA | F>5g | 21.87 | 21.93 | 0.304 | 1 | 0.5033 | fark yok |
| R5 | GA-E8 | f_ortak | 104.5 | 105.6 | 1.062 | 0.2008 | 0.61 | fark yok |
| R5 | GA-E8 | M_sa | 76.77 | 77.04 | 0.3615 | 1 | 0.5322 | fark yok |
| R5 | GA-E8 | Y | 11.97 | 11.13 | -7.485 | 0.0321 | 0.3206 | rakip iyi |
| R5 | GA-E8 | P | 9.967 | 9.3 | -7.168 | 0.0333 | 0.3033 | rakip iyi |
| R5 | GA-E8 | B | 385.1 | 413.7 | 6.899 | 0 | 0.9856 | kontrol iyi |
| R5 | GA-E8 | F_max_gun | 9.035 | 9.367 | 3.544 | 0 | 0.93 | kontrol iyi |
| R5 | GA-E8 | F_ort_gun | 6.625 | 6.867 | 3.512 | 0 | 0.9711 | kontrol iyi |
| R5 | GA-E8 | F>3g | 7.933 | 7.933 | 0 | 1 | 0.5 | fark yok |
| R5 | GA-E8 | F>5g | 5.933 | 6 | 1.111 | 0.4719 | 0.5333 | fark yok |
| R5 | GA-FIFO | f_ortak | 104.5 | 147.1 | 28.97 | 0 | 1 | kontrol iyi |
| R5 | GA-FIFO | M_sa | 76.77 | 107.6 | 28.67 | 0 | 1 | kontrol iyi |
| R5 | GA-FIFO | Y | 11.97 | 27.5 | 56.48 | 0 | 1 | kontrol iyi |
| R5 | GA-FIFO | P | 9.967 | 31.47 | 68.33 | 0 | 1 | kontrol iyi |
| R5 | GA-FIFO | B | 385.1 | 357.5 | -7.727 | 0 | 0.0767 | rakip iyi |
| R5 | GA-FIFO | F_max_gun | 9.035 | 7.949 | -13.67 | 0 | 0.0133 | rakip iyi |
| R5 | GA-FIFO | F_ort_gun | 6.625 | 6.601 | -0.3646 | 0.2621 | 0.4022 | fark yok |
| R5 | GA-FIFO | F>3g | 7.933 | 8 | 0.8333 | 0.6292 | 0.5333 | fark yok |
| R5 | GA-FIFO | F>5g | 5.933 | 7.033 | 15.64 | 0 | 1 | kontrol iyi |
| R5 | GA-takma | f_ortak | 104.5 | 104.5 | 0.0273 | 0.9838 | 0.5089 | fark yok |
| R5 | GA-takma | M_sa | 76.77 | 76.62 | -0.1921 | 1 | 0.4933 | fark yok |
| R5 | GA-takma | Y | 11.97 | 11.53 | -3.757 | 0.1425 | 0.3928 | fark yok |
| R5 | GA-takma | P | 9.967 | 9.9 | -0.6734 | 0.7144 | 0.4772 | fark yok |
| R5 | GA-takma | B | 385.1 | 393.3 | 2.08 | 0.0417 | 0.6656 | kontrol iyi |
| R5 | GA-takma | F_max_gun | 9.035 | 9.1 | 0.7122 | 0.5069 | 0.59 | fark yok |
| R5 | GA-takma | F_ort_gun | 6.625 | 6.703 | 1.163 | 0.014 | 0.6933 | kontrol iyi |
| R5 | GA-takma | F>3g | 7.933 | 7.9 | -0.4219 | 1 | 0.4833 | fark yok |
| R5 | GA-takma | F>5g | 5.933 | 5.967 | 0.5587 | 0.5637 | 0.5167 | fark yok |
| R5 | SA | f_ortak | 104.5 | 101.9 | -2.563 | 0 | 0.2067 | rakip iyi |
| R5 | SA | M_sa | 76.77 | 75.2 | -2.08 | 0.0213 | 0.2744 | rakip iyi |
| R5 | SA | Y | 11.97 | 10.37 | -15.43 | 0.0002 | 0.1872 | rakip iyi |
| R5 | SA | P | 9.967 | 9.8 | -1.701 | 0.7144 | 0.4333 | fark yok |
| R5 | SA | B | 385.1 | 381 | -1.079 | 0.2449 | 0.3967 | fark yok |
| R5 | SA | F_max_gun | 9.035 | 9.015 | -0.2297 | 0.7766 | 0.4744 | fark yok |
| R5 | SA | F_ort_gun | 6.625 | 6.581 | -0.6808 | 0.2382 | 0.3767 | fark yok |
| R5 | SA | F>3g | 7.933 | 7.967 | 0.4184 | 1 | 0.5167 | fark yok |
| R5 | SA | F>5g | 5.933 | 6 | 1.111 | 0.4719 | 0.5333 | fark yok |
