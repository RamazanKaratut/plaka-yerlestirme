# E7 karşılaştırması — kule etkisi ve yazıcılar

Kaynak: `e1` (CC2 kulesiz), `e7a_*` (kulesiz), `e7b_*` (kuleli); GA + SA, 10 örnek × 30 tohum, 20 000 FE.
Üretim: `python -m tools.e7_karsilastir`.

## Ortalama plaka sayısı (SA)

| instance | CC2 kuleli | CC2 kulesiz | Kobra X kuleli | Kobra X kulesiz | U1 kuleli | U1 kulesiz |
|---|---|---|---|---|---|---|
| S-R-n025-buyuk | 4 | 4 | 4 | 4 | 4 | 3 |
| S-R-n025-karisik | 1 | 1 | 1 | 1 | 1 | 1 |
| S-R-n050-buyuk | 7 | 7 | 7 | 6.033 | 6 | 6 |
| S-R-n050-karisik | 4 | 4 | 4 | 4 | 3.233 | 3 |
| S-R-n100-buyuk | 13.03 | 12.93 | 13 | 12 | 12 | 11 |
| S-R-n100-karisik | 6 | 6 | 6 | 6 | 6 | 5 |
| S-R-n100-kucuk | 2 | 2 | 2 | 2 | 2 | 2 |
| S-R-n200-buyuk | 26.07 | 25 | 25.27 | 23.83 | 23.97 | 22 |
| S-R-n200-karisik | 11 | 10 | 10.53 | 10 | 10 | 9 |
| S-R-n200-kucuk | 5 | 4.9 | 5 | 4 | 4 | 4 |

## Toplam plaka (10 örneğin ortalama N toplamı)

| yazici | kule | GA | SA |
|---|---|---|---|
| CC2 | kuleli | 80.37 | 79.1 |
| CC2 | kulesiz | 77.07 | 76.83 |
| Kobra X | kuleli | 78.87 | 77.8 |
| Kobra X | kulesiz | 73.6 | 72.87 |
| U1 | kuleli | 73.03 | 72.2 |
| U1 | kulesiz | 66.23 | 66 |

## Kule etkisi özeti (örnek başına eşli Wilcoxon, yazıcı × algoritma içinde Holm)

| yazici | algo | anlamli_ornek | plaka_eklenen_ornek | toplam_ek_plaka |
|---|---|---|---|---|
| CC2 | GA | 3 | 3 | 3.3 |
| CC2 | SA | 2 | 4 | 2.267 |
| Kobra X | GA | 5 | 5 | 5.267 |
| Kobra X | SA | 5 | 5 | 4.933 |
| U1 | GA | 7 | 7 | 6.8 |
| U1 | SA | 6 | 6 | 6.2 |

## Kule etkisi ayrıntı

N üzerinde; A12 = P(N_kulesiz < N_kuleli); 0,5 üstü kulesiz daha az plaka.

| yazici | algo | instance | N_kulesiz | N_kuleli | ek_plaka | p_holm | A12 | sonuc |
|---|---|---|---|---|---|---|---|---|
| CC2 | GA | S-R-n025-buyuk | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | GA | S-R-n025-karisik | 1 | 1 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | GA | S-R-n050-buyuk | 7 | 7 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | GA | S-R-n050-karisik | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | GA | S-R-n100-buyuk | 13 | 13.67 | 0.6667 | 6.195e-05 | 0.8333 | kule plaka ekliyor |
| CC2 | GA | S-R-n100-karisik | 6 | 6 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | GA | S-R-n100-kucuk | 2 | 2.033 | 0.03333 | 1 | 0.5167 | fark yok |
| CC2 | GA | S-R-n200-buyuk | 25.07 | 26.67 | 1.6 | 8.922e-06 | 0.9889 | kule plaka ekliyor |
| CC2 | GA | S-R-n200-karisik | 10 | 11 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| CC2 | GA | S-R-n200-kucuk | 5 | 5 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n025-buyuk | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n025-karisik | 1 | 1 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n050-buyuk | 7 | 7 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n050-karisik | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n100-buyuk | 12.93 | 13.03 | 0.1 | 0.6661 | 0.5489 | fark yok |
| CC2 | SA | S-R-n100-karisik | 6 | 6 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n100-kucuk | 2 | 2 | 0 | 1 | 0.5 | aynı (hep eşit) |
| CC2 | SA | S-R-n200-buyuk | 25 | 26.07 | 1.067 | 9.121e-07 | 1 | kule plaka ekliyor |
| CC2 | SA | S-R-n200-karisik | 10 | 11 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| CC2 | SA | S-R-n200-kucuk | 4.9 | 5 | 0.1 | 0.6661 | 0.55 | fark yok |
| Kobra X | GA | S-R-n025-buyuk | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | GA | S-R-n025-karisik | 1 | 1 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | GA | S-R-n050-buyuk | 6.467 | 7 | 0.5333 | 0.0003801 | 0.7667 | kule plaka ekliyor |
| Kobra X | GA | S-R-n050-karisik | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | GA | S-R-n100-buyuk | 12.13 | 13 | 0.8667 | 2.39e-06 | 0.9333 | kule plaka ekliyor |
| Kobra X | GA | S-R-n100-karisik | 6 | 6 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | GA | S-R-n100-kucuk | 2 | 2 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | GA | S-R-n200-buyuk | 24 | 25.97 | 1.967 | 6.119e-07 | 1 | kule plaka ekliyor |
| Kobra X | GA | S-R-n200-karisik | 10 | 10.9 | 0.9 | 1.628e-06 | 0.95 | kule plaka ekliyor |
| Kobra X | GA | S-R-n200-kucuk | 4 | 5 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| Kobra X | SA | S-R-n025-buyuk | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | SA | S-R-n025-karisik | 1 | 1 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | SA | S-R-n050-buyuk | 6.033 | 7 | 0.9667 | 5.79e-07 | 0.9833 | kule plaka ekliyor |
| Kobra X | SA | S-R-n050-karisik | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | SA | S-R-n100-buyuk | 12 | 13 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| Kobra X | SA | S-R-n100-karisik | 6 | 6 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | SA | S-R-n100-kucuk | 2 | 2 | 0 | 1 | 0.5 | aynı (hep eşit) |
| Kobra X | SA | S-R-n200-buyuk | 23.83 | 25.27 | 1.433 | 5.47e-06 | 1 | kule plaka ekliyor |
| Kobra X | SA | S-R-n200-karisik | 10 | 10.53 | 0.5333 | 0.0003801 | 0.7667 | kule plaka ekliyor |
| Kobra X | SA | S-R-n200-kucuk | 4 | 5 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | GA | S-R-n025-buyuk | 3 | 4 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | GA | S-R-n025-karisik | 1 | 1 | 0 | 1 | 0.5 | aynı (hep eşit) |
| U1 | GA | S-R-n050-buyuk | 6 | 6.3 | 0.3 | 0.0108 | 0.65 | kule plaka ekliyor |
| U1 | GA | S-R-n050-karisik | 3 | 3.7 | 0.7 | 2.296e-05 | 0.85 | kule plaka ekliyor |
| U1 | GA | S-R-n100-buyuk | 11.17 | 12.03 | 0.8667 | 5.367e-06 | 0.9194 | kule plaka ekliyor |
| U1 | GA | S-R-n100-karisik | 5.033 | 6 | 0.9667 | 5.439e-07 | 0.9833 | kule plaka ekliyor |
| U1 | GA | S-R-n100-kucuk | 2 | 2 | 0 | 1 | 0.5 | aynı (hep eşit) |
| U1 | GA | S-R-n200-buyuk | 22.03 | 24 | 1.967 | 5.439e-07 | 1 | kule plaka ekliyor |
| U1 | GA | S-R-n200-karisik | 9 | 10 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | GA | S-R-n200-kucuk | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
| U1 | SA | S-R-n025-buyuk | 3 | 4 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | SA | S-R-n025-karisik | 1 | 1 | 0 | 1 | 0.5 | aynı (hep eşit) |
| U1 | SA | S-R-n050-buyuk | 6 | 6 | 0 | 1 | 0.5 | aynı (hep eşit) |
| U1 | SA | S-R-n050-karisik | 3 | 3.233 | 0.2333 | 0.04075 | 0.6167 | kule plaka ekliyor |
| U1 | SA | S-R-n100-buyuk | 11 | 12 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | SA | S-R-n100-karisik | 5 | 6 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | SA | S-R-n100-kucuk | 2 | 2 | 0 | 1 | 0.5 | aynı (hep eşit) |
| U1 | SA | S-R-n200-buyuk | 22 | 23.97 | 1.967 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | SA | S-R-n200-karisik | 9 | 10 | 1 | 4.32e-07 | 1 | kule plaka ekliyor |
| U1 | SA | S-R-n200-kucuk | 4 | 4 | 0 | 1 | 0.5 | aynı (hep eşit) |
