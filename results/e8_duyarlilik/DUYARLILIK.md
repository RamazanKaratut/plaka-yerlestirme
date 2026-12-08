# E8 duyarlılık (adım 10)

R4, seviye 1, 30 tohum, 20 000 FE. Her koşulda renge göre GA ile siparişe göre GA (bugünkü yöntem) aynı tohumlarla. kazanç = (siparişe göre − renge göre) / siparişe göre, f üzerinden. p_holm: koşullar üzerinden Holm. A12 = P(renk < sipariş). Hücrelerde renk / sipariş ortalaması.

| koşul | n | f renk | f sipariş | kazanç % | p_holm | A12 | P | Y | M (sa) | sezgisel f |
|---|---|---|---|---|---|---|---|---|---|---|
| temel (180 s, palet 13, 4 yuva, w_Y 0,5) | 30 | 107.80 | 123.64 | 12.8 | 1.5e-08 | 1.00 | 22.0 / 72.2 | 25.6 / 27.5 | 89.5 / 91.8 | 145.56 |
| takma 60 s | 30 | 107.21 | 123.24 | 13.0 | 1.5e-08 | 1.00 | 21.3 / 72.1 | 25.5 / 27.4 | 89.1 / 91.5 | 145.32 |
| takma 300 s | 30 | 109.23 | 124.28 | 12.1 | 1.5e-08 | 1.00 | 21.9 / 72.1 | 25.8 / 27.2 | 90.9 / 92.6 | 145.79 |
| CC2 tek yuvalı | 30 | 104.18 | 120.99 | 13.9 | 1.5e-08 | 1.00 | 23.9 / 71.5 | 28.5 / 31.5 | 83.9 / 87.4 | 136.30 |
| w_Y = 0,25 | 30 | 101.78 | 114.83 | 11.4 | 1.5e-08 | 1.00 | 21.6 / 71.6 | 26.5 / 28.9 | 89.8 / 89.7 | 137.81 |
| w_Y = 1 | 30 | 121.12 | 137.13 | 11.7 | 1.5e-08 | 1.00 | 21.0 / 72.2 | 23.8 / 26.0 | 92.0 / 93.1 | 161.06 |
| palet 5 | 30 | 73.56 | 97.08 | 24.2 | 1.5e-08 | 1.00 | 11.4 / 63.6 | 2.5 / 2.8 | 69.4 / 79.8 | 87.63 |
| palet 8 | 30 | 95.63 | 112.21 | 14.8 | 1.5e-08 | 1.00 | 15.7 / 69.4 | 12.8 / 14.2 | 85.3 / 87.7 | 105.67 |

## Tohumlu GA (GA-T, ilk bireyi LPT + renk sezgiseli) ↔ GA (rastgele başlangıç)

| örnek | GA | GA-T | sezgisel | p (Wilcoxon) | p_holm | A12 = P(GA-T < GA) |
|---|---|---|---|---|---|---|
| R1-cakmaklik | 57.28 | 56.78 | 77.85 | 0.017 | 0.052 | 0.65 |
| R2-anahtarlik | 20.83 | 20.81 | 25.28 | 0.81 | 1 | 0.49 |
| R3-acacak | 15.89 | 15.70 | 15.70 | 1.9e-05 | 9.7e-05 | 0.88 |
| R4-karisik-siparis | 107.80 | 108.09 | 145.56 | 0.67 | 1 | 0.44 |
| R5-buyuk-kafa | 84.76 | 83.01 | 87.17 | 0.005 | 0.02 | 0.70 |
