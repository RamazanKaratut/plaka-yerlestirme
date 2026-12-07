# E8 — Çok yazıcılı atama: iş planı

Tasarım kararları `docs/KARARLAR.md` "2026-12-07 — E8 tasarım kararları" bölümünde (öğrenci onaylı). Bu dosya
yalnız sırayla yapılacak işleri tutar; biten adımın kutusu işaretlenir.

## Durum (2026-12-07 akşam)

- [x] Parça × yazıcı baskı süresi: `tools/sure_olc.py` → `instances/real/sureler.json` (243 × 3, hazırlık süreleri
  dahil; c56d81e). Push öğrencide.
- [ ] 1. Renk değişimi süresi
- [ ] 2. Süre modeli
- [ ] 3. Kromozom ve operatörler
- [ ] 4. Çözümleyici (decoder)
- [ ] 5. Karşılaştırma yöntemleri
- [ ] 6. Testler
- [ ] 7. Deney yapılandırması ve koşu
- [ ] 8. Doğrulama (tam dilimleme) ve duyarlılık
- [ ] 9. Çözümleme, KARARLAR, README, rapor notu

## Adımlar

### 1. Renk değişimi süresi (~30 dk)
- `tools/kule_olc.py`'deki 4 küplü deneme tablası her yazıcının slicer'ında **tek renk** ve **4 renk** dilimlenir
  (Yula-Dekor, düzleştirilmiş profil: ElegooSlicer `inherits` tuzağı, KARARLAR'daki "Ölçüm tuzağı").
- Değişim başına süre = (çok renk − tek renk) / G-code'daki takım değişimi sayısı. 40 mm ve 120 mm küplerle iki
  ölçüm; tutarlı mı bakılır.
- Çıktı: `results/renk_degisim/<yazici>.json` ve `sureler.json` içine `renk_degisim_s` alanı.

### 2. Süre modeli (`problem/sure.py`)
- `plaka_suresi(yazici, parcalar)` = hazırlık + Σ parça süresi + (çok renkli plakada)
  kat sayısı × (renk − 1) × değişim süresi.
  - Kat sayısı = plakadaki en yüksek çok renkli parçanın h / 0,2 mm.
  - renk = plakadaki en çok renkli parçanın rengi, en çok 4.
- `T_ust` = tüm parçaların en yavaş yazıcıdaki süre toplamı + n × en büyük hazırlık.
- Uygunluk: renk ≤ yazıcının yuva sayısı. Üç yazıcı da 4 yuvalı olduğu için şimdilik herkes uygun; kısıt kodda
  genel tutulur, duyarlılık adımında kullanılır.

### 3. Kromozom ve operatörler (`algos/operators.py`'ye ek)
- Kromozom = (permütasyon, dönme, **yazıcı geni**). Yazıcı geni **sipariş başına** (R4'te `meta.siparisler`).
  Siparişsiz setlerde (R1–R3, R5) her parça türü bir sipariş sayılır.
- GA:
  - Mevcut OX/PMX çaprazlama ve mutasyon aynen kalır.
  - Yazıcı geni için uniform çaprazlama ve 1/m olasılıkla rastgele uygun yazıcı mutasyonu.
- HC/SA: komşuluğa "bir siparişin yazıcısını değiştir" hamlesi eklenir (olasılık p_y, ilk değer 0,2).
- Başlangıç: rastgele ya da tohumlu (açgözlü atamadan, bkz. 5).

### 4. Çözümleyici (`problem/decoder_e8.py`)
- Her yazıcı kendi parçalarını permütasyon sırasıyla alır. Tek renkliler kulesiz plakaya (`CC2`, `KOBRA_X`, `U1`),
  çok renkliler kuleli plakaya (`*_KULE`) yerleşir.
- Yerleştirme mevcut `decoder_rect` ile yapılır (seviye 1). Seviye 2 (`decoder_poly`) aynı arayüzle, zaman kalırsa.
- Çıktı: yazıcı başına plakalar ve süreler. Amaç f = toplam plaka + makespan / T_ust.
- `Problem` sınıfına `level="e8"` ya da ayrı `ProblemE8` eklenir; FE sayacı aynı kalır.

### 5. Karşılaştırma yöntemleri
- **Tek yazıcı:** her şey CC2, her şey U1, her şey Kobra X (ayarlı GA ile). Bu atamanın değerini gösterir.
- **Açgözlü (LPT):** siparişler süreye göre büyükten küçüğe, her biri o an en erken bitecek yazıcıya; yerleştirme
  sırası sabit. Hem ayrı rakip hem GA'ya tohum.
- **Deney grubu:** ayarlı GA (yazıcı genli), en iyi E1 rakibi (SA) yazıcı hamleli, RS.

### 6. Testler (`tests/test_e8.py`)
- Her parça tam bir kez ve uygun bir yazıcıda.
- Plaka içi çakışma ve sınır `validate.py` ile denetlenir.
- f ∈ [plaka, plaka + 1) olmalı; süre toplamı elle hesapla aynı çıkmalı.
- Aynı tohumla aynı sonuç çıkmalı.

### 7. Deney (`experiments/configs/e8.json`)
- Örnekler: R1–R5 (gerçek süreler yalnız katalog parçalarında var, sentetik setlerde yok). Ana örnek R4, 67 parça
  ve siparişli.
- 30 test tohumu, 20 000 FE (E1/E9 ile aynı), seviye 1.
- Arka planda koşar. Çıktı: `results/e8/`, özet `tools/e8_karsilastir.py` → `results/e8/OZET.md`.
  - İstatistik: Friedman + Holm, mevcut `experiments/stats.py`.

### 8. Doğrulama ve duyarlılık
- R4'te en iyi çözümün yazıcı başına 2–3 plakası gerçekten dilimlenir; plaka süresi tahmini ile slicer arasındaki
  hata yüzdesi raporlanır (toplama varsayımının sınırlılığı).
- Duyarlılık: bir yazıcıyı tek yuvalı varsay (ör. Kobra X), E8'i bu kısıtla bir kez daha koş. Renk kuralı ancak bu
  durumda atamayı gerçekten kısıtlar.

### 9. Belgeler
- KARARLAR'a sonuç bölümü, README'de E8 kutusu, rapor için yorum notu (sınırlılıklar: toplama varsayımı, en kötü
  durum renk değişimi, K-GAZ-011 voksel onarımı).

## Yarın sorulacaklar (öğrenci kararı)
1. Seviye 2 (çokgen) E8'e girsin mi, yoksa yalnız seviye 1 mi? Öneri: seviye 1; zaman kalırsa R4'te seviye 2 ek.
2. Yazıcı geni sipariş başına mı, parça başına mı? Öneri: sipariş başına, siparişi bölmemek gerçekçi.
3. Bütçe 20 000 FE yeterli mi? Gen eklendiği için arama uzayı büyüyor; pilot koşuya bakılıp karar verilebilir.
