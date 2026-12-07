# E9 karşılaştırması — dikdörtgen kutu (Seviye 1) vs gerçek ayak izi (Seviye 2)

Kaynak: `e9_rect`, `e9_poly`; CC2, ayarlı GA + SA, R1–R5 × 30 tohum, 20 000 FE.
Üretim: `python -m tools.e9_karsilastir`.

## Toplam plaka (5 örneğin ortalama N toplamı)

| seviye | GA | SA |
|---|---|---|
| cokgen | 23 | 23 |
| dikdortgen | 24 | 24 |

## Seviye etkisi (N üzerinde eşli Wilcoxon, algoritma içinde Holm)

kazanc = N_dikdörtgen − N_çokgen (pozitif: gerçek şekil plaka kazandırıyor); A12 = P(N_çokgen < N_dikdörtgen); sure_orani = çokgen / dikdörtgen koşu süresi.

| algo | instance | n | N_dikdortgen | N_cokgen | kazanc | kazanc_yuzde | LB_dikdortgen | LB_cokgen | p_holm | A12 | sure_orani | sonuc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GA | R1-cakmaklik | 120 | 4 | 4 | 0 | 0 | 3 | 3 | 1 | 0.5 | 4.51 | aynı (hep eşit) |
| GA | R2-anahtarlik | 120 | 4 | 4 | 0 | 0 | 4 | 3 | 1 | 0.5 | 4.189 | aynı (hep eşit) |
| GA | R3-acacak | 72 | 6 | 5 | 1 | 16.67 | 5 | 4 | 2.16e-07 | 1 | 5.445 | çokgen daha az plaka |
| GA | R4-karisik-siparis | 159 | 7 | 7 | 0 | 0 | 7 | 6 | 1 | 0.5 | 6.028 | aynı (hep eşit) |
| GA | R5-buyuk-kafa | 64 | 3 | 3 | 0 | 0 | 3 | 2 | 1 | 0.5 | 3.324 | aynı (hep eşit) |
| SA | R1-cakmaklik | 120 | 4 | 4 | 0 | 0 | 3 | 3 | 1 | 0.5 | 4.349 | aynı (hep eşit) |
| SA | R2-anahtarlik | 120 | 4 | 4 | 0 | 0 | 4 | 3 | 1 | 0.5 | 3.984 | aynı (hep eşit) |
| SA | R3-acacak | 72 | 6 | 5 | 1 | 16.67 | 5 | 4 | 2.16e-07 | 1 | 6.792 | çokgen daha az plaka |
| SA | R4-karisik-siparis | 159 | 7 | 7 | 0 | 0 | 7 | 6 | 1 | 0.5 | 6.844 | aynı (hep eşit) |
| SA | R5-buyuk-kafa | 64 | 3 | 3 | 0 | 0 | 3 | 2 | 1 | 0.5 | 3.214 | aynı (hep eşit) |

## GA vs SA (her seviye içinde; A12 = P(GA < SA), 0,5 üstü GA iyi)

| seviye | olcu | instance | GA | SA | p_holm | A12 | kazanan |
|---|---|---|---|---|---|---|---|
| cokgen | N | R1-cakmaklik | 4 | 4 | 1 | 0.5 | fark yok |
| cokgen | f | R1-cakmaklik | 4.692 | 4.688 | 0.0002373 | 0.1689 | SA |
| cokgen | N | R2-anahtarlik | 4 | 4 | 1 | 0.5 | fark yok |
| cokgen | f | R2-anahtarlik | 4.691 | 4.689 | 0.03706 | 0.3267 | SA |
| cokgen | N | R3-acacak | 5 | 5 | 1 | 0.5 | fark yok |
| cokgen | f | R3-acacak | 5.742 | 5.739 | 5.586e-05 | 0.2067 | SA |
| cokgen | N | R4-karisik-siparis | 7 | 7 | 1 | 0.5 | fark yok |
| cokgen | f | R4-karisik-siparis | 7.534 | 7.529 | 3.459e-05 | 0.1567 | SA |
| cokgen | N | R5-buyuk-kafa | 3 | 3 | 1 | 0.5 | fark yok |
| cokgen | f | R5-buyuk-kafa | 3.701 | 3.699 | 0.04971 | 0.3467 | SA |
| dikdortgen | N | R1-cakmaklik | 4 | 4 | 1 | 0.5 | fark yok |
| dikdortgen | f | R1-cakmaklik | 4.517 | 4.509 | 0.0007689 | 0.2256 | SA |
| dikdortgen | N | R2-anahtarlik | 4 | 4 | 1 | 0.5 | fark yok |
| dikdortgen | f | R2-anahtarlik | 4.463 | 4.46 | 0.0007689 | 0.2244 | SA |
| dikdortgen | N | R3-acacak | 6 | 6 | 1 | 0.5 | fark yok |
| dikdortgen | f | R3-acacak | 6.406 | 6.397 | 6.391e-05 | 0.1889 | SA |
| dikdortgen | N | R4-karisik-siparis | 7 | 7 | 1 | 0.5 | fark yok |
| dikdortgen | f | R4-karisik-siparis | 7.318 | 7.314 | 3.073e-07 | 0.09333 | SA |
| dikdortgen | N | R5-buyuk-kafa | 3 | 3 | 1 | 0.5 | fark yok |
| dikdortgen | f | R5-buyuk-kafa | 3.432 | 3.429 | 0.0007689 | 0.2433 | SA |
