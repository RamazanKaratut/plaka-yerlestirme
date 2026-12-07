# E8 — Çok yazıcılı atama + renge göre gruplama: iş planı

Tasarım kararları `docs/KARARLAR.md`'de: "2026-12-07 — E8 tasarım kararları" ve "2026-12-07 (gece) — E8 renk gruplama"
(öğrenci onaylı). Bu dosya yalnız sırayla yapılacak işleri tutar; biten adımın kutusu işaretlenir.

## Durum (2026-12-07 gece)

- [x] Parça × yazıcı baskı süresi: `tools/sure_olc.py` → `instances/real/sureler.json` (243 × 3, hazırlık dahil;
  c56d81e).
- [ ] 1. Renk değişimi süresi (kule) + filament takma süresi
- [ ] 2. Renk kimliği (hangi parça hangi filament)
- [ ] 3. Süre ve amaç modeli
- [ ] 4. Kromozom ve operatörler
- [ ] 5. Çözümleyici: yazıcı → renk grubu → plaka → plaka sırası
- [ ] 6. Karşılaştırma yöntemleri
- [ ] 7. Testler
- [ ] 8. Bütçe pilotu
- [ ] 9. Deney (seviye 1 ve 2) ve koşu
- [ ] 10. Doğrulama (tam dilimleme) ve duyarlılık
- [ ] 11. Çözümleme, KARARLAR, README, rapor notu

## Öğrenci cevapları (2026-12-07)
1. **Çokgen (seviye 2) E8'e girer.** Seviye 1 ve 2 ikisi de koşulur, E9 gibi.
2. **Atama renge göre gruplanır, siparişe göre değil.** Öğrencinin sözü: "2 farklı siparişin birer parçası siyahsa,
   tablaya siyahı koyunca öbür siparişin siyah parçasını da koy desin; tekrar tekrar uğraştırmasın."
   Yani aynı filament rengindeki parçalar siparişten bağımsız aynı plakada toplanır. Amaç, operatörün filament
   takma/çıkarma sayısını da en aza indirir (bkz. 3).
3. **Bütçe:** karar bende. Pilotla belirlenir (bkz. 8).

## Adımlar

### 1. Renk değişimi ve filament takma süresi (~30 dk)
- **Kule değişimi (makine):** `tools/kule_olc.py`'nin 4 küplü tablası her yazıcıda tek renk ve 4 renk dilimlenir.
  Profil düzleştirilmiş verilir (KARARLAR'daki ElegooSlicer "Ölçüm tuzağı"). Değişim başına süre = fark / G-code'daki
  takım değişimi sayısı; 40 ve 120 mm küplerle tutarlılık kontrolü.
- **Filament takma (operatör):** plakalar arasında yuvada olmayan bir renk gerekirse makara değişir. Bu slicer'da
  yok; sabit varsayım (ör. 180 s, öğrenciye sorulup yazılır). Asıl amaçta süre değil **sayı** olarak girer.
- Çıktı: `results/renk_degisim/<yazici>.json`; `sureler.json`'a `renk_degisim_s` ve `filament_takma_s`.

### 2. Renk kimliği (`tools/renk_ata.py`)
- Katalogda yalnız renk **sayısı** var; gerçek renk müşterinin seçimi ve kaynakta yok. Her örnek için tohumlu ve
  tekrarlanabilir atanır:
  - Palet = stoktaki renkler (beyaz, siyah, ten, kırmızı, mavi, ...; ağırlık = gerçek kullanım sıklığı, yaklaşık).
  - Tek renkli parça → 1 renk. k renkli parça → k farklı renk. Figürde ten ve siyah zorunlu, kalanı paletten.
  - Aynı siparişteki aynı tür parçalar aynı rengi alır (R4 `meta.siparisler`).
- Örnek dosyalarına `renkler` alanı eklenir; eski alanlar değişmez, E9 sonuçları bozulmaz.
- Sınırlılık: renkler sentetik dağılımdan. Duyarlılık için palet büyüklüğü 3 / 5 / 8 denenir.

### 3. Süre ve amaç modeli (`problem/sure.py`)
- **Plaka türleri:**
  - *Tek filament:* tüm parçalar aynı renk, kule yok (`CC2`, `KOBRA_X`, `U1` plakası).
  - *Çok renk:* renk kümelerinin birleşimi ≤ 4 yuva, kuleli plaka (`*_KULE`). Çok renkli parçaların plakasına,
    rengi bu kümede olan tek renkli parçalar da eklenebilir. Öğrencinin istediği "bu siyah, öbür siyahı da koy" tam
    olarak bu.
- **Plaka süresi** = hazırlık + Σ parça süresi + (çok renkte) en yüksek parçanın kat sayısı × (renk − 1) × kule
  değişim süresi.
- **Filament takma sayısı Y:**
  - Her yazıcı başta gerçek yuva dizilimiyle başlar (Kobra X: 1 beyaz, 2 siyah, 3 ten, 4 kırmızı; diğerleri sorulur,
    bilinmezse aynı).
  - Plaka sırası boyunca yuvada olmayan her renk 1 takma sayılır (en uzun süredir kullanılmayan yuva boşaltılır).
- **Amaç (sözlük sırası):** önce toplam plaka sayısı, sonra Y, sonra makespan.
  - f = P + (Y + M / T_üst) / (Y_üst + 1), burada Y_üst = parça sayısı × 4 (üst sınır).
  - Makespan M her yazıcı için Σ plaka süresi + Y × takma süresi üzerinden hesaplanır.
- **Uygunluk:** parçanın renk sayısı ≤ yazıcının yuva sayısı. Şimdilik üçü de 4 yuvalı; kısıt kodda genel tutulur.

### 4. Kromozom ve operatörler (`algos/operators.py`'ye ek)
- Kromozom = (permütasyon, dönme, **parça türü başına yazıcı geni**). Sipariş başına gen kalktı: renk gruplaması
  siparişleri zaten böler.
- GA: mevcut çaprazlama ve mutasyon + yazıcı geni için uniform çaprazlama ve 1/m mutasyon.
- HC/SA: komşuluğa "bir parça türünün yazıcısını değiştir" ve "bir **renk grubunun** tümünü başka yazıcıya taşı"
  hamleleri eklenir. İkincisi gruplamayı korur. Olasılıklar p_y = 0,2 ve p_g = 0,1 (pilotla bakılır).

### 5. Çözümleyici (`problem/decoder_e8.py`)
1. Her yazıcı kendi parçalarını alır.
2. Çok renkli parçalar permütasyon sırasıyla renk kümesine göre kuleli plakalara dizilir: aynı ya da birleşimi
   ≤ 4 olan kümeler bir plakada toplanır (ilk sığan). Ardından rengi plakanın kümesinde olan tek renkli parçalar
   boşluğa doldurulur.
3. Kalan tek renkli parçalar renge göre gruplanır ve her renk kendi kulesiz plakalarına dizilir.
4. Yerleştirme `decoder_rect` (seviye 1) ya da `decoder_poly` (seviye 2) ile; mevcut arayüz değişmez.
5. Plaka sırası: açgözlü, en az filament takma gerektiren plaka sıradaki olur (eşitlikte uzun olan önce).
6. Çıktı yazıcı başına sıralı plakalar, her plaka için yuva dizilimi ve "takılacak renk" listesi. Bu, öğrencinin
   istediği "şunu tak, şunları koy" yönergesinin çıktısıdır; raporda örnek tablo olarak gösterilir.

### 6. Karşılaştırma yöntemleri
- **Tek yazıcı:** her şey CC2 / U1 / Kobra X.
- **Siparişe göre (bugünkü atölye yöntemi):** her sipariş kendi plakalarında, renk gruplaması yok. Gruplamanın
  kazancını gösteren ana karşılaştırma budur.
- **Açgözlü (LPT + renk):** renk grupları süreye göre büyükten küçüğe, en erken bitecek yazıcıya. Ayrı rakip olur ve
  GA'ya tohum verir.
- **Deney grubu:** ayarlı GA (yazıcı genli), SA (yeni hamlelerle), RS.

### 7. Testler (`tests/test_e8.py`)
- Her parça tam bir kez, uygun bir yazıcıda.
- Tek filament plakasında tek renk; çok renkli plakada renk birleşimi ≤ yuva sayısı.
- Çakışma ve sınır `validate.py` ile denetlenir.
- Y elle sayımla aynı; f'nin bileşenleri sözlük sırasını bozmuyor.
- Aynı tohumla aynı sonuç.

### 8. Bütçe pilotu
- R4'te seviye 1, GA ve SA, 5 tohum, 50 000 FE; yakınsama eğrisine bakılır.
- 20 000 FE'de iyileşme durmuşsa 20 000 (E1/E9 ile karşılaştırılabilir). Durmamışsa 50 000 ve raporda gerekçesi.
- Seviye 2 için aynı bütçe; süre tahmini pilottan çıkarılır (E9'da poly 3–7 kat yavaştı).

### 9. Deney (`experiments/configs/e8_rect.json`, `e8_poly.json`)
- Örnekler R1–R5 (sentetik setlerde gerçek süre yok). Ana örnek R4: 67 parça, siparişli, renkleri en karışık.
- 30 test tohumu, bütçe pilottan. Arka planda koşar.
- Çıktı `results/e8_*`; özet `tools/e8_karsilastir.py` → `OZET.md`. İstatistik Friedman + Holm.

### 10. Doğrulama ve duyarlılık
- R4'ün en iyi çözümünden yazıcı başına 2–3 plaka gerçekten dilimlenir; tahmin–slicer hata yüzdesi raporlanır.
- Duyarlılık:
  - palet büyüklüğü (3 / 5 / 8 renk),
  - bir yazıcı tek yuvalı (renk kuralı ancak bu durumda atamayı gerçekten kısıtlar),
  - filament takma süresi (60 / 180 / 300 s).

### 11. Belgeler
- KARARLAR'a sonuç bölümü, README'de E8 kutusu, rapor notu.
- Sınırlılıklar: toplama varsayımı, en kötü durum kule değişimi, sentetik renk ataması, K-GAZ-011 voksel onarımı.

## Yarın sorulacak (küçük)
- CC2 ve U1'de şu an hangi yuvada hangi renk duruyor? Bilinmezse Kobra X ile aynı varsayılır.
- Bir makarayı çıkarıp yenisini takmak ortalama kaç dakika sürüyor? Bilinmezse 3 dk.
