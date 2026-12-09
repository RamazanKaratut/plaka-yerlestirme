# Rapor

IEEE benzeri LaTeX makale iskeleti 4. adımda buraya gelecek (Türkçe; hocanın dil tercihi beklenirken).
Şekiller `results/*/figures/*.pdf`, tablolar `results/*/tables/*.csv` dosyalarından üretilir; elle sayı kopyalanmaz.

## E8 rapor notu (2026-12-09)

- Sayılar **v2**'den: `results/e8_karsilastirma_v2/` (`ozet_rect.csv`, `kontrol_testleri_rect.csv`,
  `friedman_rect.csv`, `*_poly.csv`, `seviye_testi.csv`). v1 (`results/e8_karsilastirma/`) yalnız "model
  düzeltmesinin etkisi" paragrafında (R4'te f +%2–3, v1 uygulanamayan karışık plakalar içeriyordu).
- Yakınsama/kutu grafikleri: `results/e8_rect_v2/figures/`, `results/e8_poly_v2/figures/`.
- Doğrulama tablosu: `results/e8_rect_v2_dogrulama/OZET.md`; duyarlılık: `results/e8_duyarlilik/DUYARLILIK.md`
  (v1 modeliyle, sınırlılıkta yazılı).
- Önerilen yapı: problem tanımı → süre ölçümü (slicer CLI) → çözümleyici (renk kümesi, tek profil, kule, zarf)
  → amaç ve ağırlıkların gerekçesi → deney (rakipler aynı GA ve bütçeyle, fark yalnız kural) → sonuçlar (gruplama,
  çok yazıcı, GA↔SA, seviye) → doğrulama → duyarlılık → sınırlılıklar. Metin kaynağı: `docs/KARARLAR.md`
  2026-12-07…2026-12-09 bölümleri.
- Ana mesaj: kazanç algoritmadan çok **problem kurgusundan** (renge göre gruplama, çok yazıcı) geliyor; GA ile SA
  arasındaki fark küçük ve örneğe bağlı.
