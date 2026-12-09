# E8 — Çok yazıcılı atama + renge göre gruplama: iş planı

Tasarım kararları `docs/KARARLAR.md`'de: "2026-12-07 — E8 tasarım kararları" ve "2026-12-07 (gece) — E8 renk gruplama"
(öğrenci onaylı). Bu dosya yalnız sırayla yapılacak işleri tutar; biten adımın kutusu işaretlenir.

## Durum (2026-12-08)

- [x] Parça × yazıcı baskı süresi: `tools/sure_olc.py` → `instances/real/sureler.json` (243 × 3, hazırlık dahil;
  c56d81e).
- [x] 1. Renk değişimi süresi (kule) + filament takma süresi: CC2 100,3 s, Kobra X 55,5 s, U1 15,1 s; takma 180 s
- [x] 2. Renk kimliği (hangi parça hangi filament): `tools/renk_ata.py`, R1–R5'e `renkler` + `siparis`
- [x] 3. Süre ve amaç modeli (amaç ağırlıklı süreye değişti, kule kat dilimi modeli; KARARLAR 2026-12-08)
- [x] 4. Kromozom ve operatörler (yazıcı geni iş kalemi başına)
- [x] 5. Çözümleyici: yazıcı → renk grubu → plaka → plaka sırası (`problem/decoder_e8.py`)
- [x] 6. Karşılaştırma yöntemleri (siparişe göre, tek yazıcı, LPT + renk)
- [x] 7. Testler (`tests/test_e8.py`)
- [x] 8. Bütçe pilotu (20 000 FE)
- [x] 9. Deney (seviye 1 ve 2) ve koşu — 1050 + 450 koşu bitti (KARARLAR 2026-12-08 adım 9)
- [x] 10. Doğrulama (tam dilimleme) ve duyarlılık (KARARLAR 2026-12-08 adım 10)
- [x] 10b. Modeli slicer'a uydurma + E8 yeniden koşu (KARARLAR 2026-12-08 adım 10b, a7d8a9d)
- [x] 11. Çözümleme, KARARLAR, README, rapor notu (KARARLAR 2026-12-09; özet `results/e8_karsilastirma_v2/`)
- [x] 12. Sipariş bekleme süresi: karesel akış süresi (KARARLAR 2026-12-09; perm sırası, w_B 0,05, e8b_rect 750 koşu)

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
  yok; sabit **180 s** (öğrenci onayı 2026-12-07). Asıl amaçta süre değil **sayı** olarak girer.
- Çıktı: `results/renk_degisim/<yazici>.json`; `sureler.json`'a `renk_degisim_s` ve `filament_takma_s`.

### 2. Renk kimliği (`tools/renk_ata.py`)
- Katalogda yalnız renk **sayısı** var; gerçek renk müşterinin seçimi ve kaynakta yok. Her örnek için tohumlu ve
  tekrarlanabilir atanır:
  - Palet = atölye stoğu, 13 renk (öğrenci, 2026-12-07): kırmızı, beyaz, gri, ten, sarı, turuncu, pembe, açık mavi,
    mavi, lacivert, yeşil, kahverengi, siyah. Ağırlık: beyaz/siyah/ten/kırmızı daha sık, gerisi eşit (varsayım).
  - Tek renkli parça → 1 renk. k renkli parça → k farklı renk. Figürde ten ve siyah zorunlu, kalanı paletten.
  - Aynı siparişteki aynı tür parçalar aynı rengi alır (R4 `meta.siparisler`).
- Örnek dosyalarına `renkler` alanı eklenir; eski alanlar değişmez, E9 sonuçları bozulmaz.
- Sınırlılık: renk dağılımı varsayım. Duyarlılık için palet büyüklüğü 5 / 8 / 13 denenir (13 = gerçek stok).

### 3. Süre ve amaç modeli (`problem/sure.py`)
- **Plaka türleri:**
  - *Tek filament:* tüm parçalar aynı renk, kule yok (`CC2`, `KOBRA_X`, `U1` plakası).
  - *Çok renk:* renk kümelerinin birleşimi ≤ 4 yuva, kuleli plaka (`*_KULE`). Çok renkli parçaların plakasına,
    rengi bu kümede olan tek renkli parçalar da eklenebilir. Öğrencinin istediği "bu siyah, öbür siyahı da koy" tam
    olarak bu.
- **Plaka süresi** = hazırlık + Σ parça süresi + (çok renkte) en yüksek parçanın kat sayısı × (renk − 1) × kule
  değişim süresi.
- **Filament takma sayısı Y:**
  - Her yazıcı başta 1 beyaz, 2 siyah, 3 ten, 4 kırmızı yuva dizilimiyle başlar (üçü de; öğrenci onayı).
  - Plaka sırası boyunca yuvada olmayan her renk 1 takma sayılır (en uzun süredir kullanılmayan yuva boşaltılır).
- **Amaç (2026-12-08 değişti, öğrenci kararı):** f = M (saat) + 0,5 · Y + 0,25 · P. Eski sözlük sırası
  (P > Y > M) işi tek yazıcıya yığmayı ödüllendiriyordu; gerekçe KARARLAR 2026-12-08.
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
  - palet büyüklüğü (5 / 8 / 13 renk),
  - bir yazıcı tek yuvalı (renk kuralı ancak bu durumda atamayı gerçekten kısıtlar),
  - filament takma süresi (60 / 180 / 300 s).

### 10b. Modeli slicer'a uydurma (2026-12-08, doğrulama bulguları; öğrenci "nasıl istersen")
Doğrulama (`tools/e8_dogrula.py`, `results/e8_dogrulama/OZET.md`): tek profilli plakalarda model ↔ slicer hata
%0,3–6,4; ama üç uyumsuzluk çıktı:
1. **Kobra X kulesi** renk sayısına göre değişiyor (4 renk x 15–45, 2 renk x 15–52, y 177–250); çözümleyicinin yasak
   bölgesi 4 renk ölçümünden. Kuleli Kobra X plakaları CLI'de "WipeTower çakışması" verdi. → Yasak bölge ölçülen
   ayak izlerinin birleşimine büyütülür (2/3/4 renk, 40/120 mm; `tools/kule_olc.py` ile yeniden ölçülür).
2. **Figür profili (ağaç destek)** parça kutusunun dışına taşıyor; 3 mm aralıklı iki parça U1'de çakıştı. → Figür
   parçalarına destek payı (ölçülerek) eklenir.
3. **Karışık plaka** (figür + dekor): model parçaları kendi profilleriyle topluyor, slicer tek profil kullanıyor
   (%17–22 sapma). → Plaka başına tek işlem profili kuralı: figür ve dekor aynı plakaya girmez (çözümleyicide
   renk kümesi gibi ikinci bir gruplama anahtarı).
Sonra testler, e8_rect + e8_poly yeniden koşu, doğrulama tekrar; KARARLAR'da önce/sonra karşılaştırması.

### 11. Belgeler
- KARARLAR'a sonuç bölümü, README'de E8 kutusu, rapor notu.
- Sınırlılıklar: toplama varsayımı, en kötü durum kule değişimi, sentetik renk ataması, K-GAZ-011 voksel onarımı.

### 12. Sipariş bekleme süresi (karesel akış süresi) — öğrenci kararı 2026-12-08
Neden: amaç şu an yalnız toplam süreye (M), takmaya (Y) ve plakaya (P) bakıyor; bir sipariş hep sona kalabilir.
Öğrencinin sözü: "bir sipariş 5 gündür bekliyorsa, tasarımı hazırken daha önce basılmalı; yalnız ne kadar sürdüğü
yetmez." Seçilen ölçü **karesel bekleme**: 5 gün bekleyen, 1 gün bekleyenden 25 kat ağır sayılır; ortalama düşük
kalırken kimse günlerce beklemez.
- **Veri:** her siparişe *hazır zamanı* r_s (tasarımın baskıya hazır olduğu an; şimdiye göre kaç saat önce).
  R1–R5'te gerçek tarih yok → `tools/renk_ata.py` gibi tohumlu atanır (ör. 0–7 gün, eşit dağılım; varsayım,
  duyarlılıkta değiştirilir). Örnek dosyasına `siparis_hazir_saat` alanı; eski alanlar değişmez.
- **Sipariş bitişi:** C_s = siparişin parçalarının bulunduğu plakaların en geç bitişi (decoder zaten plaka bitiş
  saatlerini hesaplıyor).
- **Akış süresi:** F_s = C_s + r_s (saat; şimdi = 0). Bekleme terimi B = Σ_s (F_s / 24)² (gün²).
- **Amaç:** f = M + 0,5·Y + 0,25·P + w_B·B. w_B pilotla seçilir (B'nin tipik büyüklüğü M ile aynı ölçeğe gelecek
  şekilde); duyarlılıkta w_B = 0 (bugünkü E8), küçük, büyük.
- **Plaka sırası:** artık yalnız "en az takma" ile seçilmez. Açgözlü sıra puanı = takma maliyeti − (plakadaki en eski
  siparişin yaşı) ağırlığı; ayrıca GA'nın plaka sırasını genle belirlediği bir sürüm denenir. Hangisi kalacağı
  pilotla seçilir.
- **Karşılaştırma yöntemleri:** FIFO (en eski sipariş önce, renk gruplamasız), bugünkü E8 (w_B = 0), E8 + bekleme.
- **Ölçülecek:** en uzun bekleme (gün), ortalama bekleme, 3 günü geçen sipariş sayısı; karşılığında M ve Y ne kadar
  arttı (renk gruplama ↔ öncelik çatışması).
- **Testler:** bekleme terimi elle hesapla aynı; w_B = 0 iken sonuç bugünkü E8 ile birebir aynı.
- Sıra: adım 11'den sonra; E8 sonuçları bozulmaz (w_B = 0 varsayılan).

## Açık soru yok
Yuva dizilimi, palet ve makara süresi 2026-12-07 gece cevaplandı (KARARLAR). E8 planı bitti; isteğe bağlı: bekleme duyarlılığı (w_B, hazir_carpan).
