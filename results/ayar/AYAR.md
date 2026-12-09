# Parametre ayarı

Ayar örnekleri: S-T-n050-buyuk, S-T-n100-karisik, S-T-n100-kucuk; 5 ayar tohumu; MaxFEs = 20000. Hücre = ortalama f (küçük iyi). Sıra: her örnekte yapılandırmalar arası sıra, örnekler üzerinden ortalama.

## GA — seçilen: `GA_k8_sp100_pm1n`

Yapılandırmalar arası Friedman (bloklar = örnek × tohum, 15 blok): χ² = 105.90, p = 1.2e-17.

| yapılandırma | S-T-n050-buyuk | S-T-n100-karisik | S-T-n100-kucuk | ort. sıra |
|---|---|---|---|---|
| GA_k2_sp50_pm1n | 6.3632 | 5.2891 | 2.5389 | 7.33 |
| GA_k2_sp50_pm3n | 6.3657 | 5.2899 | 2.5396 | 9.33 |
| GA_k2_sp100_pm1n | 6.3678 | 5.2906 | 2.5405 | 11.67 |
| GA_k2_sp100_pm3n | 6.3678 | 5.2905 | 2.5402 | 11.33 |
| GA_k4_sp50_pm1n | 6.3521 | 5.2870 | 2.5350 | 3.33 |
| GA_k4_sp50_pm3n | 6.3651 | 5.2873 | 2.5390 | 7.33 |
| GA_k4_sp100_pm1n | 6.3583 | 5.2875 | 2.5374 | 5.00 |
| GA_k4_sp100_pm3n | 6.3662 | 5.2883 | 2.5399 | 9.33 |
| GA_k8_sp50_pm1n | 6.3479 | 5.2869 | 2.5362 | 3.00 |
| GA_k8_sp50_pm3n | 6.3584 | 5.2856 | 2.5379 | 4.67 |
| GA_k8_sp100_pm1n **←** | 6.3454 | 5.2838 | 2.5343 | 1.00 |
| GA_k8_sp100_pm3n | 6.3646 | 5.2855 | 2.5374 | 4.67 |

## HC — seçilen: `HC_swap_r0.1`

Yapılandırmalar arası Friedman (bloklar = örnek × tohum, 15 blok): χ² = 67.37, p = 3.85e-10.

| yapılandırma | S-T-n050-buyuk | S-T-n100-karisik | S-T-n100-kucuk | ort. sıra |
|---|---|---|---|---|
| HC_swap_r0.1 **←** | 6.3324 | 5.2856 | 2.5341 | 1.33 |
| HC_swap_r0.2 | 6.3293 | 5.2881 | 2.5359 | 3.67 |
| HC_swap_r0.4 | 6.3334 | 5.2893 | 2.5355 | 5.33 |
| HC_insert_r0.1 | 6.3476 | 5.2891 | 2.5392 | 9.00 |
| HC_insert_r0.2 | 6.3532 | 5.2893 | 2.5388 | 10.00 |
| HC_insert_r0.4 | 6.3464 | 5.2902 | 2.5395 | 10.00 |
| HC_inversion_r0.1 | 6.3532 | 5.2884 | 2.5398 | 9.67 |
| HC_inversion_r0.2 | 6.3534 | 5.2872 | 2.5377 | 7.67 |
| HC_inversion_r0.4 | 6.3489 | 5.2886 | 2.5391 | 8.67 |
| HC_mixed_r0.1 | 6.3369 | 5.2875 | 2.5362 | 5.33 |
| HC_mixed_r0.2 | 6.3366 | 5.2869 | 2.5364 | 4.33 |
| HC_mixed_r0.4 | 6.3367 | 5.2862 | 2.5344 | 3.00 |

## SA — seçilen: `SA_t0-0.003_te-1e-05`

Yapılandırmalar arası Friedman (bloklar = örnek × tohum, 15 blok): χ² = 107.93, p = 4.74e-18.

| yapılandırma | S-T-n050-buyuk | S-T-n100-karisik | S-T-n100-kucuk | ort. sıra |
|---|---|---|---|---|
| SA_t0-0.1_te-0.001 | 6.3595 | 5.2897 | 2.5417 | 11.33 |
| SA_t0-0.1_te-0.0001 | 6.3404 | 5.2841 | 2.5360 | 6.00 |
| SA_t0-0.1_te-1e-05 | 6.3340 | 5.2851 | 2.5357 | 5.00 |
| SA_t0-0.03_te-0.001 | 6.3486 | 5.2901 | 2.5422 | 11.33 |
| SA_t0-0.03_te-0.0001 | 6.3370 | 5.2842 | 2.5356 | 5.00 |
| SA_t0-0.03_te-1e-05 | 6.3384 | 5.2851 | 2.5347 | 5.67 |
| SA_t0-0.01_te-0.001 | 6.3453 | 5.2887 | 2.5410 | 9.33 |
| SA_t0-0.01_te-0.0001 | 6.3418 | 5.2838 | 2.5360 | 6.33 |
| SA_t0-0.01_te-1e-05 | 6.3346 | 5.2831 | 2.5346 | 3.00 |
| SA_t0-0.003_te-0.001 | 6.3488 | 5.2888 | 2.5400 | 10.00 |
| SA_t0-0.003_te-0.0001 | 6.3323 | 5.2854 | 2.5326 | 3.67 |
| SA_t0-0.003_te-1e-05 **←** | 6.3297 | 5.2825 | 2.5331 | 1.33 |

## BRKGA — seçilen: `BRKGA_sp100_pe0.2_pm0.1_rho0.6`

Yapılandırmalar arası Friedman (bloklar = örnek × tohum, 15 blok): χ² = 76.16, p = 8.12e-12.

| yapılandırma | S-T-n050-buyuk | S-T-n100-karisik | S-T-n100-kucuk | ort. sıra |
|---|---|---|---|---|
| BRKGA_sp50_pe0.1_pm0.1_rho0.6 | 6.3509 | 5.2868 | 2.5358 | 8.67 |
| BRKGA_sp50_pe0.1_pm0.1_rho0.75 | 6.3620 | 5.2877 | 2.5380 | 12.00 |
| BRKGA_sp50_pe0.2_pm0.1_rho0.6 | 6.3486 | 5.2842 | 2.5335 | 4.67 |
| BRKGA_sp50_pe0.2_pm0.1_rho0.75 | 6.3513 | 5.2867 | 2.5360 | 9.00 |
| BRKGA_sp50_pe0.2_pm0.2_rho0.6 | 6.3502 | 5.2831 | 2.5337 | 5.00 |
| BRKGA_sp50_pe0.2_pm0.2_rho0.75 | 6.3520 | 5.2865 | 2.5365 | 9.67 |
| BRKGA_sp100_pe0.1_pm0.1_rho0.6 | 6.3507 | 5.2833 | 2.5327 | 5.00 |
| BRKGA_sp100_pe0.1_pm0.1_rho0.75 | 6.3558 | 5.2842 | 2.5352 | 9.00 |
| BRKGA_sp100_pe0.2_pm0.1_rho0.6 **←** | 6.3440 | 5.2789 | 2.5322 | 1.67 |
| BRKGA_sp100_pe0.2_pm0.1_rho0.75 | 6.3516 | 5.2826 | 2.5341 | 6.33 |
| BRKGA_sp100_pe0.2_pm0.2_rho0.6 | 6.3528 | 5.2787 | 2.5318 | 4.00 |
| BRKGA_sp100_pe0.2_pm0.2_rho0.75 | 6.3491 | 5.2801 | 2.5324 | 3.00 |
