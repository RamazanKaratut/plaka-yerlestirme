# Kararlar kaydı

Rapordaki "yöntem" bölümünün kaynağı. Tarihli; değişen karar silinmez, üstü çizilip yenisi yazılır.

## 2026-12-04 — kapsam ve problem tanımı (öğrenciyle kararlaştırıldı)

- **Problem:** 2B çok plakalı yerleştirme (bin packing / nesting). Parçanın XY ayak izi plakaya yerleşir;
  yükseklik yalnız kısıt (Z sınırını aşan parça örnekten reddedilir). Hangi yüzün aşağı geleceği ilk sürümde yok.
- **Kademeler:** (1) sınırlayıcı dikdörtgen, (2) gerçek ayak izi çokgeni, (3) isteğe bağlı yüz seçimi.
  Büyük deneyler seviye 1'de; çokgen seviyesi birkaç örnekte.
- **Plaka:** ana plaka Elegoo Centauri Carbon 2 (256×256×256, yasak bölge x 246–256, y 0–20).
  İkinci örnek Anycubic Kobra X (260×260×260). Plaka parametredir; temel deneylere ek plaka girmez.
- **Boşluk / kenar payı:** parçalar arası 3 mm, plaka kenarına ve yasak bölgeye 3 mm; ikisi de parametre.
- **"Çöp" = boş plaka alanı (a).** Amaç fonksiyonu önce plaka sayısı, eşitlikte doluluk dağılımı.
  Plaka başına sabit atık (purge çizgisi, skirt) raporda **maliyet metriği (b)** olarak hesaplanır,
  amaç fonksiyonuna girmez. Süre ve renk (c) kapsam dışı; amaç fonksiyonuna süre konmaz.
- **Rapor:** hoca cevap verene kadar Türkçe, IEEE benzeri LaTeX.
- **Öncelik:** E1–E4; E5 (OX/PMX) ve E6 (ölçeklenme) zaman kalırsa.
- **MaxFEs:** pilot koşudan sonra öğrenci onaylar.
- **Veri:** repoya STL/3MF girmez (lisans, müşteri gizliliği); yalnız anonim ayak izi çokgenleri.
  Gerçek karışık sipariş seti (R4) `_Atolye-Siparisler` kayıtlarından; diğer gerçek setlerin adetleri öğrenciye onaylatılır.

## 2026-12-04 — 1. adımda verilen teknik kararlar

- **Kodlama:** kromozom = parça permütasyonu + parça başına dönme geni (gen parça indeksine bağlı).
  Seviye 1'de dikdörtgen için 180° = 0° olduğundan dönme geni 2 değerli (0°/90°); çokgen seviyesinde 4 değer.
- **Decoder:** çok plakalı first-fit + bottom-left-fill (en alttaki, eşitlikte en soldaki konum; delikler dahil).
  Aday konumlar {0 ∪ sağ kenarlar} × {0 ∪ üst kenarlar}; bu küme BL ölçütü için tamdır (testte kaba kuvvetle doğrulandı).
  Her kromozom geçerli bir yerleşime çözülür. Gen yönü boş plakaya bile sığmıyorsa decoder parçayı çevirir (onarım).
- **Boşluk işleme:** parça (w+g)×(d+g) büyütülür, (W−2m+g)×(D−2m+g) çerçeveye yerleşir; yasak bölge çerçevede engel.
  Bu, eksen hizalı (Chebyshev) boşluktur: Öklid boşluk ≥ g'yi garanti eder, çaprazdaki daha sıkı dizilimi dışarıda bırakır.
- **Amaç:** f = N + (1 − Σuᵢ²/N), uᵢ = i. plakada parça alanı / kullanılabilir alan (Falkenauer tipi).
  İkinci terim [0, 1) aralığında olduğundan plaka sayısı her zaman önceliklidir.
- **Alt sınır:** LB = ceil(Σ(w+g)(d+g) / çerçeve serbest alanı) (boşluklu alan sınırı; salt alan sınırından sıkı).
  Yakınsama grafiğinde y = f − LB (log).
- **Referans:** alan azalan sıra + BLF sezgiseli (1 çözüm), tablolarda ve grafiklerde kesikli çizgi.
- **FEs:** sayaç `Problem.evaluate` içinde; bütçe dolunca sayaç artmadan `BudgetExhausted`. Elitler saklı
  uygunlukla aktarılır (FE yok). GA'da her yavru değerlendirilir (ebeveyn kopyası olsa bile). Koşucu,
  bütçenin tam kullanıldığını ve en iyi yerleşimin bağımsız geçerlilik denetiminden geçtiğini doğrular.
- **Çeşitlilik:** permütasyonda ortalama ikili konumsal Hamming, dönme geninde Hamming, uygunluk std.
- **Sentetik örnekler:** 3 boyut dağılımı (küçük 10–50, büyük 40–120, karışık) × n ∈ {25, 50, 100, 200};
  küçük dağılımda n=25 ve n=50 tek plakaya sığdığı (bütün çözümler eşit) için çıkarıldı → 10 örnek.
- **Tohumlar:** `experiments/seeds.txt`, SeedSequence(20261204) ile üretilmiş 30 tohum; her algoritma aynı tohumları kullanır.
- **Paralellik:** koşular süreç havuzunda; her süreç tek iş parçacıklı BLAS (süre ölçümü tutarlı).

## 2026-12-04 — MaxFEs pilotu (resmi deney değil; `results/pilot_maxfes`)

GA k=2 ve k=8, 10 tohum, 30 bin FE, 4 örnek. Bulgular:
- k=2: popülasyon yakınsamıyor (permütasyon çeşitliliği ~0,95'te kalıyor). n=200 karışıkta 30 bin FE'de bile
  ortalama sezgiselin gerisinde; bir koşu 11 plakada kaldı (sezgisel 10).
- k=8: ~2 bin FE içinde çeşitlilik ~0,15'e iniyor (hızlı yakınsama — erken duruş riski izlenecek), ama 4 örneğin
  hepsinde k=2'den iyi (Wilcoxon p ≤ 0,006, A12 büyük).
- Plaka sayısı: n=100 büyükte GA 13 (sezgisel 14, LB 11); karışık örneklerde GA, sezgiselin plaka sayısını geçemedi.
- Öneri: MaxFEs = 20 000 (bütün örnekler ve algoritmalar için eşit). Öğrenci onayı bekleniyor.
- Decoder 1,4× hızlandırıldı (np.unique yerine sıralama); 140 kayıtlı en iyi çözüm birebir aynı değere çözüldü.

## 2026-12-04 — öğrenci onayı (pilot sonrası)

- **MaxFEs = 20 000** (E1 ve E4; bütün örnek ve algoritmalar için eşit).
- **Bütçe eğilimi:** n=200 örneklerinde ayarlı GA ve SA, 5 test tohumu, 100 000 FE (`configs/uzun_n200.json`).
  Resmi karşılaştırma değil; 20 000 FE'den sonra ne kadar iyileşme kaldığını göstermek için.
- **Ayar ızgarasına k=4 eklendi** (k ∈ {2, 4, 8}).
- **Gerçek set adetleri (onaylı):** R1 çakmaklık 8 kılıf × 5 = 40; R2 anahtarlık 12 model × 5 = 60;
  R3 gazoz açacağı 6 model × 4 = 24; R5 büyük kafalı figür 2 kişilik set (kafa+gövde+bacak+stand) × 2 sipariş = 16 parça.
  **R4 dönemi henüz verilmedi** (onay mesajında tarih aralığı yeri boş kaldı) — 3. adımdan önce sorulacak.
- **Kopya simetrisi:** aynı modelin kopyaları permütasyonda yer değiştirince yerleşim değişmez (aynı fenotip, farklı
  genotip). Raporda not edilir; çeşitlilik genotip ve fenotip olarak ayrı raporlanır (aşağıda).
- **Atık gramı (maliyet metriği b):** slicer komut satırıyla ölçülecek; düşük öncelik, deneyleri bekletmez.
- **Snapmaker U1:** deneylere girmez (onay mesajında var/yok yeri boş; plaka zaten parametre).
- **Tohumlu GA (GA-T):** ilk popülasyonun bir bireyi sezgisel kromozom (alan azalan sıra, uzun kenar x); ayrı algoritma
  olarak raporlanır. Ayrı ayarlanmaz, GA'nın seçilen parametrelerini kullanır (fark yalnız başlangıç popülasyonu).

## 2026-12-04 — 2. adım: rakipler, ayar, istatistik

- **Komşuluk (HC ve SA ortak):** p_rot olasılıkla tek parçanın dönme geni değişir; aksi halde permütasyona swap /
  insert / inversion (ya da her adımda üçünden rastgele biri = mixed).
- **HC:** rastgele başlangıç, komşu eşit ya da daha iyiyse kabul (plato üzerinde yürür), yeniden başlatma yok.
- **SA:** aynı başlangıç ve komşuluk; Metropolis; bütçeye bağlı geometrik soğutma T = t0·(t_end/t0)^(FEs/MaxFEs).
- **Ayar (eşit ayar bütçesi):** GA, HC, SA 12'şer yapılandırma; her biri 3 ayar örneğinde (S-T-n050-buyuk,
  S-T-n100-karisik, S-T-n100-kucuk; test örnekleriyle aynı üreteç, ayrı tohum, ortak parça yok — testte denetlenir)
  × 5 ayar tohumu (`seeds_tuning.txt`, test tohumlarıyla kesişmez) × 20 000 FE.
  - GA: k ∈ {2,4,8} × SP ∈ {50,100} × pm ∈ {1/n, 3/n}; pc 0,9, e 2, OX + swap sabit.
  - HC: hamle ∈ {swap, insert, inversion, mixed} × p_rot ∈ {0,1; 0,2; 0,4}.
  - SA: t0 ∈ {0,1; 0,03; 0,01; 0,003} × t_end ∈ {1e-3; 1e-4; 1e-5}; hamle mixed, p_rot 0,2.
  - Seçim kuralı (önceden sabit): her ayar örneğinde ortalama f'ye göre sıra, örnekler üzerinden ortalama sıra en küçük
    olan; eşitlikte ızgaradaki ilk. Sonuç `experiments/tuned_params.json`, tablo `results/ayar/AYAR.md`.
  - Test örnekleri ve test tohumları ayarda hiç kullanılmaz.
- **Çeşitlilik ölçüleri:** genotip = permütasyon Hamming, dönme Hamming, tip dizisi Hamming (kopya simetrisinden
  arındırılmış); fenotip = farklı yerleşim oranı (anahtar: plaka başına (tip, dönme, x, y) çokluğu, plakalar sırasız),
  doluluk profili L1 uzaklığı, uygunluk std. Fenotip aynı FE'nin yerleşiminden alınır (ek FE yok).
- **İstatistik:** örnek içinde ikili Wilcoxon + A12, çiftler üzerinden Holm; ≥3 algoritmada örnek başına Friedman
  (bloklar = tohumlar); örnekler üzerinden Friedman (bloklar = örnekler, değer = ortalama f) + en iyi ortalama sıraya
  (kontrol) karşı z testi, Holm düzeltmeli (Demšar 2006; García & Herrera 2008).
- **Koşucu:** kayıtlı ham sonucun parametresi/bütçesi yapılandırmayla uyuşmazsa toplama durur (eski sonuç karışmaz);
  işler uzun olan önce dağıtılır.

## 2026-12-04 (akşam) — Snapmaker U1, E7, E8, R4

- ~~Snapmaker U1 temel deneylere girmez.~~ **U1 deneylere dahil** (öğrenci kararı). Zincir (ayar → E1 → E4 → bütçe eğilimi)
  değiştirilmedi; U1 **E7'de ana deney** olarak yer alır.
- **U1 plakası:** 270 × 270 × 270 mm (üretici; slicer printable_area ile aynı).
- **U1 kule (yasak bölge) ölçümü:** Snapmaker Orca 2.4.2 bu bilgisayara kuruldu; Yula-Dekor profili (en büyük
  prime_volume = 25 mm³; diğer Yula profilleri 20 / 15) sistem profilleriyle birleştirilip komut satırından 4 renkli
  deneme tablası (4 küp, 40 mm ve 120 mm) dilimlendi. G-code'da "Prime tower" tipindeki ekstrüzyonların ayak izi
  (her kafa değişiminde nesne başında yapılan kısa prime hareketleri hariç): ilk katman brim dahil 45,5 × 45,1 mm,
  yükseklikten bağımsız. Konum slicer varsayılanı (wipe_tower_x = 31, wipe_tower_y = 135 → plakanın sol kenar ortası).
  Model: `U1_KULE` plakası, yasak bölge x 25,5–71,5, y 129–174,5 (plaka koordinatı, dışa yuvarlanmış).
- **E7 iki koşul:** E7a tek renk (kule yok; CC2'nin bed_exclude_area'sı her zaman var) ve E7b çok renk (her yazıcının
  kendi kulesi). Aynı E1 örnekleri, 30 test tohumu, 20 000 FE; ayarlı GA ve E1'in en iyi rakibi.
  CC2 ve Kobra X kuleleri de aynı yöntemle (kendi slicer'larının komut satırı) ölçülecek; yapılandırmalar E1 bittikten
  sonra (en iyi rakip belli olunca) yazılır.
- **E8 — çok yazıcılı atama (ek problem):** sipariş → yazıcı ataması + yerleştirme. Her siparişin uygun yazıcı listesi
  (ör. 4 renk → yalnız U1); kromozoma sipariş başına yazıcı geni. Amaç: önce plaka sayısı, sonra en yoğun yazıcının
  toplam süresi (makespan). Süre yalnız E8'in amacında; ana problemin amacı değişmez. Plaka süreleri slicer tahmininden.
  Gerçek setlerden (R4) sonra, E1–E4 bitince.
- **R4 dönemi:** 14–26 Kasım 2026 siparişleri ("Örnek" klasörleri hariç; ~34 sipariş).

## 2026-12-05 — Ayar sonucu, zincir duraklatıldı

- **Ayar bitti** (3 ayar örneği × 5 ayar tohumu × 20 000 FE, 12'şer yapılandırma). Seçilenler: GA `k=8, SP=100,
  pm=1/n` (üç örnekte de birinci), HC `swap, p_rot=0.1`, SA `t0=0.003, t_end=1e-5`. Yapılandırmalar arası Friedman
  p < 1e-9 (üç ailede de). Ayrıntı `results/ayar/AYAR.md`, seçim `experiments/tuned_params.json`.
- **Sınırlılık (raporda yazılacak):** üç seçim de ızgara kenarında (GA'da en büyük k, SA'da en küçük t0 ve t_end, HC'de
  en küçük p_rot). En iyi değer ızgaranın dışında olabilir. İsteğe bağlı ek ayar (ör. k=12, t0=0.001) zincir bittikten
  sonra, ayrı ve yine yalnız ayar örnekleri/tohumlarıyla.
- **Zincir duraklatıldı** (öğrenci isteği, gece bilgisayar kapanacak): E1'in 368/1500 koşusu hazır (n200-buyuk 150,
  n200-kucuk 150, n200-karisik 68). Bozuk/yarım ham dosya yok (hepsi okunup doğrulandı). Devam komutu README'de; ayar
  yeniden koşulmaz.

## 2026-12-05 — CC2 ve Kobra X kule ölçümü (E7b yasak bölgeleri)

- **Yöntem tekrarlanabilir betiğe alındı:** `tools/kule_olc.py` (sistem profilleri + Yula-Dekor işlem profili, 4 küp ×
  4 filament, 40 ve 120 mm). Kule ayak izi = `Prime tower` ekstrüzyonlarının 1 mm ızgarada en büyük bağlı kümesi
  (nesne başındaki sıfır uzunluklu prime hareketleri bu yolla dışarıda kalır). U1 bu betikle yeniden ölçüldü; önceki
  sonuçla aynı (x 26,09–71,56, y 130,11–175,23). Sonuçlar `results/kule/*.json`.
- **Ortak koşul:** katman başına 3 renk değişimi (4 renkte en kötü durum), 280 mm³ temizleme matrisi × makinenin
  çarpanı (U1 0,3, Kobra X 0,7, CC2 1). Kule derinliği değişim sayısına bağlıdır: atölyedeki gerçek CC2 işlerinde
  14–28 mm ölçüldü; ölçülen değer üst sınırdır (yasak bölge temkinli tarafta).
- **CC2:** prime_volume 45 (Yula-Dekor'da değer yok → sistem), kule genişliği 35, varsayılan konum x 15 / y 220.
  Ayak izi x 9,84–55,16, y 213,14–255,16 → `CC2_KULE` (sağ ön bed_exclude_area ile birlikte).
  ElegooSlicer komut satırı `--load-filament-ids` ile ve düzleştirilmiş makine/filament profiliyle çok renkte
  çöküyor; renkler boyalı 3MF (atölye 3MF'leriyle aynı biçim) ve sistem profil dosyalarıyla verildi.
- **Kobra X:** prime_volume 90 (atölyenin renk bulaşmasına karşı seçtiği değer), kule genişliği 30. Varsayılan konumda
  (x 15 / y 220; STL girdide 45 / 250) kule ~69 mm derinleşip plakadan taşıyor; 120 mm'de slicer kuleyi kendiliğinden
  kapattı. Kule plakaya sığan en yakın konuma (y 185, yine sol arka) alındı: x 15,25–44,75, y 179,97–249,33 →
  `KOBRA_X_KULE`. **Raporda sınırlılık:** konum ölçüm için seçildi; gerçek baskıda kullanıcı kuleyi başka yere
  koyabilir, alan aynı kalır.
- E7 yapılandırmaları (GA + E1'in en iyi rakibi; CC2 / KOBRA_X / U1 ve *_KULE) E1 bitince yazılır.

## 2026-12-05 (akşam) — E1, E4, bütçe eğilimi sonuçları; E7 başlatıldı

- **E1 (10 örnek × 5 algoritma × 30 tohum, CC2, 20 000 FE):** örnekler üzerinden Friedman χ² = 29,0, p = 7,8e-6.
  Ortalama sıra: GA-T 1,75 (kontrol), SA 2,05, HC 2,65, GA 3,55, RS 5,0. Holm sonrası GA-T ile SA ve HC arasında
  anlamlı fark yok; GA (p_holm 0,033) ve RS kontrolden kötü.
  - Tohumlu GA (GA-T) en çok n200-küçük'te ayrışıyor: 30 koşunun hepsi 4 plaka (alt sınır), tohumsuz GA hep 5, SA/HC
    çoğunlukla 5. n200-büyük'te GA-T en iyi koşuda 24 plaka (alt sınır 22, sezgisel 26).
  - Tohumsuz GA küçük/orta örneklerde (n025-büyük, n050-büyük, n050-karışık) SA ve HC'nin anlamlı olarak gerisinde.
  - n025-karışık bütün algoritmalarda aynı (1 plaka, f eşit) → test anlamsız (p = 1); raporda "ayırt edici değil".
  - Sezgisel (alan azalan + BLF) n100-büyük (14) ve n200-büyük'te (26) bütün arama yöntemlerinden kötü; küçük
    örneklerde zaten en iyi plaka sayısını buluyor.
- **E4 (seçim baskısı, k = 2/4/8, 4 örnek):** Friedman p = 0,018; sıra k8 < k4 < k2. Örnek başına bütün ikili
  karşılaştırmalar anlamlı (k8 en iyi); k2 n100-büyük ve n200-karışık'ta zaman zaman 1 fazla plaka. Ayarda seçilen
  k = 8 doğrulandı; ızgara kenarı sınırlılığı geçerli (k > 8 denenmedi).
- **Bütçe eğilimi (n200, GA ve SA, 5 tohum, 100 000 FE):** SA n200-büyük'te 5/5 koşuda 24 plakaya indi (GA hep 25);
  n200-küçük'te SA 4/5, GA 2/5 koşuda 4 plaka. Yalnız 5 tohum → Wilcoxon en küçük p 0,0625; resmi sonuç değil,
  "tohumsuz GA'nın yakınsaması daha yavaş" eğilimi olarak raporlanır.
- **E7 rakibi:** E1'in en iyi GA-dışı yöntemi SA (sıra 2,05). E7 = ayarlı GA + ayarlı SA, E1'in 10 örneği, 30 tohum,
  20 000 FE. Beş yapılandırma: E7b `u1_kule`, `cc2_kule`, `kobra_x_kule`; E7a `u1`, `kobra_x`. E7a'nın CC2 kolu ayrı
  koşulmaz: E1'deki GA/SA koşularıyla birebir aynı (plaka, tohum, ayar).

## 2026-12-06 — E7b bitti, E7a yarıda durduruldu

- **E7b (kuleli) üç yazıcıda bitti.** İlk gözlemler (E7a bitince resmi karşılaştırma yapılacak):
  - CC2'de kule plaka ekliyor: n200-büyük GA 25,07 → 26,67, n100-büyük GA 13,0 → 13,67, n200-karışık 10 → 11
    (E1'in kulesiz CC2 koşularıyla aynı tohumlar). Küçük örneklerde fark yok.
  - Kuleli U1, kulesiz CC2'den az plaka kullanıyor (n200-büyük ~24 / 25, n200-küçük 4 / ~5): büyük tabla kuleyi
    karşılıyor.
  - SA, GA'dan üç yazıcıda da çoğu örnekte anlamlı olarak iyi; tek istisna CC2_KULE n100-küçük (GA iyi).
- **Durduruldu (öğrenci isteği):** E7a U1 255/600, E7a Kobra X 0/600. Ham dosyalar doğrulandı (bozuk yok).
  Devam komutu README "Zinciri sürdürme".

## 2026-12-06 akşam — E7 bitti (E7a U1 + Kobra X, 1200 koşu)

- E7a bu bilgisayarda sıfırdan koşuldu (ham dosyalar git dışı, öteki PC'deki 255 koşu gelmedi); tohumlar sabit
  olduğu için sonuç aynı. Karşılaştırma `python -m tools.e7_karsilastir` → `results/e7_karsilastirma/`.
- **Yöntem kararı:** kule etkisi plaka sayısı N üzerinde test edilir, f üzerinde değil. Kule kullanılabilir alanı
  küçültünce doluluk oranı yapay büyür ve aynı N'de kuleli f "daha iyi" çıkıyordu (A12 ≈ 0). f yalnız aynı plaka
  içinde karşılaştırılır; raporda belirtilecek.
- **Kule maliyeti (10 örneğin ortalama N toplamı, SA):** CC2 76,8 → 79,1 (+2,3), Kobra X 72,9 → 77,8 (+4,9),
  U1 66,0 → 72,2 (+6,2). Anlamlı (Holm) örnek sayısı SA/GA: CC2 2/3, Kobra X 5/5, U1 6/7. Kule yalnız n ≥ 50 ve
  büyük/karışık örneklerde plaka ekliyor; n100-küçük ve n025-karışık hiç değişmiyor.
- Tabla büyüdükçe kulenin göreli maliyeti artıyor gibi görünüyor: U1'in kulesiz kazancı (CC2'ye göre ~11 plaka) kuleyle
  ~7'ye iniyor. Neden: U1'de kulesiz yerleşim tablayı tam kullanıyor, 45×45 kule tam "son parçanın sığdığı" köşeyi
  alıyor. Raporda yorum olarak, kanıt değil.
- **Yazıcı sırası (kuleli, gerçek kullanım):** U1 72,2 < Kobra X 77,8 < CC2 79,1 plaka. E8 (sipariş → yazıcı
  atama) için girdi: aynı yük U1'de ~%9 daha az tabla.
- SA, GA'dan E7a'da da çoğu örnekte anlamlı olarak iyi (Kobra X: 8/10 örnekte SA iyi, 2'si fark yok). Tohumlu GA
  (GA-T) E7'ye alınmadı; E1'de SA ile farkı yoktu.

## 2026-12-06 gece — 3. adım: gerçek setler ve çokgen decoder

- **Veri kaynağı değişti (öğrenci kararı):** gerçek setlerde arkadaş/müşteri dosyası KULLANILMAZ (hocaya sunulacak);
  yalnız indirilmiş hazır modeller. R4 artık atölye sipariş kayıtları değil, katalogdan sabit tohumlu (20261206)
  rastgele 60 sipariş (kol standı, kulaklık standı, kitap köşesi parçası, tütsülük, figür, anahtarlık, açacak...).
  R5 = indirilmiş çok parçalı büyük kafa figürler (4 + 2 + 2 parçalı üç figür) × 8 sipariş.
- **Adetler büyütüldü:** onaylı adetlerle (40/60/24/16) CC2'de R5 tek plakaya sığıyor, R2/R3'te her yöntem alt sınırı
  buluyordu (pilot, 1000 FE) -> ayırt edici değil. Modeller aynı, adetler: R1 8×15 = 120, R2 12×10 = 120,
  R3 6×12 = 72, R4 60 sipariş = 159 parça, R5 64 parça. Toptan sipariş atölyede gerçek bir durum (100'lük anahtarlık).
- **Katalog** (`tools/katalog.py`, `tools/ayak_izi.py`): 208 dosya -> 243 parça. Parça = XY izdüşümleri kesişen gövdeler
  (çok renkli 3MF'in renk parçaları tek nesne). Ayak izi = tüm yükseklik boyunca XY izdüşümü (kafa başka parçanın
  üstünden geçemez), dosyadaki baskı yönünde. 0,25 mm raster + kapama + delik doldurma + 1 hücre dışa büyütme
  (tutucu, en fazla ~0,5 mm). 40'tan çok nesneli proje dosyaları (kesilmiş parça yığınları) atlandı; ölçü süzgeci
  8 mm <= kenar <= 250 mm. Repoya yalnız anonim kimlik + çokgen girer; kaynak yolları `data_local/` (git dışı).
- **Seviye 2 decoder** (`problem/decoder_poly.py`): raster BLF, 1 mm hücre, 4 dönme. Parça gap/2 (+0,05 mm, yay
  yaklaşımı payı) büyütülüp "dokunan hücre dolu" rasterlanır; plaka hücresi büyütülmüş parçanın bulunabileceği
  bölgenin tamamen içindeyse serbest. Arama numba ile derlendi (60 parçada ~34 ms/decode; seviye 1 ~3 ms).
- **Yöntem kararı:** seviye 2'de kenar ve yasak bölge payı **Öklid** uzaklığıdır (yasak kutu yuvarlak köşeyle
  büyütülür). Seviye 1'deki kare köşeli pay çokgende anlamsız: testte kuleden 3,9 mm uzak bir parça kare köşeye
  0,03 mm² taşıyıp geçersiz sayılmıştı. Denetim (`validate.check_layout(..., geoms)`) gerçek çokgenlerle, decoder'dan
  bağımsız.
- **E9** (`configs/e9_rect.json`, `e9_poly.json`): R1–R5 × {GA, SA} × 30 tohum × 20 000 FE, CC2; iki seviye.
  Seviye karşılaştırması N üzerinden (f'in doluluk terimi seviye 1'de kutu alanıyla hesaplanıyor).


## 2026-12-07 — E9 sonuçları (dikdörtgen kutu vs gerçek ayak izi)

600 koşu (R1–R5 × GA/SA × 30 tohum × 2 seviye, CC2, 20 000 FE). Özet `results/e9_karsilastirma/OZET.md`.
- **Plaka sayısı:** gerçek ayak izi yalnız R3 (açacak) örneğinde fark yaratıyor: 6 → 5 plaka (%16,7), her iki
  algoritmada 30/30 tohumda (Holm p = 2,2e-7, A12 = 1). R1, R2, R4, R5'te N her tohumda eşit. Toplam 24 → 23 plaka.
  Yorum: kutu ile gerçek şekil arasındaki boşluk ancak parça şekli kutuyu az dolduruyorsa (açacak: delikli, yuvarlak
  uçlu) ve plaka sınırına yakın bir doluluktaysa plaka kazandırıyor; alt sınır (LB) çokgende her örnekte 1 düşük,
  yani kalan örneklerde de teorik pay var ama mevcut bütçe/decoder ile kullanılamıyor.
- **Maliyet:** çokgen decoder koşu süresini 3,2–6,8 kat artırıyor.
- **GA vs SA:** N'de hiçbir örnekte fark yok; f'de (doluluk terimi) SA her örnekte, her iki seviyede küçük ama anlamlı
  biçimde iyi (A12 0,09–0,35). E1/E7 bulgularıyla tutarlı.

## 2026-12-07 — E8 tasarım kararları (öğrenci onayı)

- **Süre kaynağı:** katalogdaki her parça (243) üç yazıcının kendi slicer'ının komut satırıyla bir kez dilimlenir
  (Yula-Dekor işlem profili, tek parça, plakanın ortasında) → parça × yazıcı baskı süresi tablosu. Plaka süresi =
  parça sürelerinin toplamı + plaka başına sabit hazırlık (ısıtma, kalibrasyon; slicer'ın boş plaka tahmininden) +
  çok renkli plakada renk değişimi süresi (kule ölçümündeki gibi slicer'dan). Toplama yaklaşımı (parçalar arası
  hareket, aynı katmandaki birleşik baskı yok sayılır) raporda sınırlılık; en iyi çözümlerin birkaç plakası tam
  dilimlenip tahminle karşılaştırılarak doğrulanır.
- **Uygunluk:** siparişin renk sayısı kaynak 3MF'ten (renk parçası / malzeme sayısı). Tek renk → üç yazıcı, kulesiz
  plaka; çok renk → yalnız renk sayısı yazıcının yuva sayısını aşmayan yazıcılar, kuleli plaka (`*_KULE`). Not: üç
  yazıcının da 4 yuvası var; bu durumda renk kuralı yazıcı seçimini değil plaka türünü belirler (kısıt zayıf) —
  raporda açıkça yazılır, gerekirse duyarlılık analizi (ör. bir yazıcıyı 1 yuvalı varsayarak).
- **Amaç (sözlük sırası):** f = toplam plaka sayısı + makespan / T_üst, T_üst = tüm parçaların en yavaş yazıcıdaki
  süre toplamı + n × hazırlık (makespan/T_üst ∈ [0, 1)). Önce plaka, eşitlikte en yoğun yazıcının bitiş süresi.
- **Kromozom:** (permütasyon, dönme, sipariş başına yazıcı geni). Çözümleme: her yazıcı kendi parçalarını
  permütasyon sırasıyla, tek renk ve çok renk ayrı plaka gruplarında yerleştirir (seviye 1 ve 2'yi destekler).
- **5–6 renkli parçalar (16 parça, çoğu figür):** renk = min(renk, 4); atölyede figürler 4 renkle basılır, fazlası
  birleştirilir ya da elle boyanır. Renk sayısı 3MF boya kodlarının (TriangleSelector) çözülmesiyle bulunur:
  171 tek, 24 iki, 18 üç, 14 dört, 12 beş, 4 altı renk.
- **Renk değişimi süresi:** her yazıcıda kule ölçümündeki 4 küplü 3MF tek ve çok renk dilimlenir; fark / renk değişimi
  sayısı = değişim başına süre. Plaka süresine (plakadaki en yüksek çok renkli parçanın kat sayısı) × (renk − 1) ×
  değişim süresi eklenir (her katta her rengin kullanıldığı en kötü durum; raporda sınırlılık).
- **Ölçüm tuzağı:** ElegooSlicer'a sistem profil dosyasının yolu verilince `inherits` çözülmüyor, makine sınırları
  genel varsayılana düşüyor (X ivmesi 1000 yerine 20 000; süre ~2 kat). Süre ölçümünde düzleştirilmiş profil verilir.
  Kule ölçümü etkilenmez (yalnız geometri).

## 2026-12-07 — E8 süre ölçümü bitti

`python -m tools.sure_olc` → `instances/real/sureler.json` (243 parça × 3 yazıcı, slicer CLI, hazırlık düşülmüş).
- Hazırlık (boş plaka) süresi: CC2 128 s, Kobra X 19 s, U1 36 s.
- Toplam (tüm katalog tek tek): CC2 431,5 sa, Kobra X 442,4 sa, U1 418,8 sa; medyan parça ~27 dk (0,8 dk – 32 sa).
  Parça başına en hızlı yazıcı: CC2 114, U1 89, Kobra X 40 parça → yazıcı ataması anlamlı (tek yazıcı her parçada
  en iyi değil).
- Renk (min 4): 171 tek, 24 iki, 18 üç, 30 dört renk.
- Bir parça (K-GAZ-011) üç slicer'da da "found error" ile dilimlenmedi: kaynak ağ kapalı değil. 0,25 mm voksel ile
  yeniden ağlanıp ölçüldü (yalnız yerel `data_local` STL'i; ayak izi kataloğu değişmedi). Raporda dipnot.

## 2026-12-07 (gece) — E8 renk gruplama (öğrenci cevapları)

- **Seviye 2 (çokgen) E8'e girer**; seviye 1 ve 2 ikisi de koşulur.
- **Renge göre gruplama:** aynı filament rengindeki parçalar siparişten bağımsız aynı plakada toplanır. Öğrenci:
  "tablaya siyahı koyunca öbür siparişin siyah parçasını da koy desin, tekrar tekrar uğraştırmasın".
  Bu yüzden:
  - yazıcı geni sipariş başına değil **parça türü başına**;
  - SA/HC'ye "renk grubunu başka yazıcıya taşı" hamlesi eklenir;
  - çok renkli plakaya rengi kümede olan tek renkli parçalar da doldurulur;
  - amaca operatörün **filament takma sayısı** girer. Sözlük sırası: plaka sayısı > filament takma > makespan.
- **Renk kimliği** kaynakta yok (yalnız sayı); örneklere tohumlu, stok paletinden atanır. Bu bir sınırlılıktır ve
  palet büyüklüğü duyarlılığa girer.
- **Ana rakip "siparişe göre" yöntemi:** bugünkü atölye yöntemi, renk gruplaması yok. Gruplamanın kazancı buna
  karşı gösterilir.
- **Bütçe:** R4'te 50 000 FE'lik pilotun yakınsamasına göre seçilir (20 000 yeterse karşılaştırılabilirlik için o).
- İş planı: `docs/PLAN_E8.md`.
- **Varsayımlar (öğrenci cevabı):**
  - Palet = atölye stoğu, 13 renk: kırmızı, beyaz, gri, ten, sarı, turuncu, pembe, açık mavi, mavi, lacivert, yeşil,
    kahverengi, siyah.
  - Üç yazıcı da başta 1 beyaz, 2 siyah, 3 ten, 4 kırmızı yuvalarıyla başlar.
  - Makara değiştirme 180 s.

## 2026-12-08 — E8 adım 1–2: renk değişimi süresi ve renk kimliği

- **Renk değişimi süresi** (`python -m tools.renk_degisim_olc` → `results/renk_degisim/*.json`): kule ölçümündeki
  2 × 2 küplü 3MF, aynı geometri, tek renk (dört küp aynı filament, kule yok) ve 4 renk (kuleli, katman başına 3
  değişim) dilimlendi; Yula-Dekor düzleştirilmiş profil (sure_olc ile aynı). Değişim başına süre =
  (t_4renk − t_tek) / G-code'daki takım değişimi sayısı:

  | yazıcı | 40 mm | 120 mm | kullanılan |
  |---|---|---|---|
  | CC2 | 100,3 s | 100,3 s | 100,3 s |
  | Kobra X | 55,6 s | 55,4 s | 55,5 s |
  | U1 | 15,2 s | 15,1 s | 15,1 s |

  İki yükseklik arasındaki fark ≤ %1 → değişim başına sabit süre (doğrusal model) yeterli. U1 takım değiştiricili
  (4 kafa) olduğu için çok hızlı; CC2'de slicer'ın yükleme süresi tek başına 51 s. Bu, E8'de yazıcı seçimini
  anlamlı kılar: çok renkli plaka U1'de ~7 kat ucuz. `sureler.json`'a `renk_degisim_s` ve `filament_takma_s` (180)
  eklendi.
- **Ölçüm tuzakları (Kobra X):** Anycubic her renk değişimi bloğuna (`FLUSH_START…FLUSH_END`) birikimli ara süre
  satırı yazar ve dosya sonunda normal / sessiz / spor üç süre verir. Süre = bloklar dışındaki son **normal mod**
  satırı (sure_olc'un okuduğu değerle aynı).
- **Renk kimliği** (`python -m tools.renk_ata`): R1–R5'te her parça kaydına kopya başına `renkler` ve `siparis`
  listesi eklendi (eski alanlar aynı; E1–E9 sonuçları etkilenmez). Palet sırası beyaz, siyah, ten, kırmızı, gri,
  sarı, turuncu, pembe, açık mavi, mavi, lacivert, yeşil, kahverengi; ilk dördü 3 kat ağırlıklı; çok renkli figürde
  ten + siyah zorunlu; aynı siparişteki aynı tür aynı renk. Sipariş: R4 `meta.siparisler`, R5 8 sipariş × her türden
  1, R1–R3 her tür {1,1,1,2,2,3,4,5} büyüklüğünde sahte siparişlere bölündü. Tohum 20261208 (+ set adı).
  Sonuç: R1 53 sipariş (15 çok renkli kopya), R2 55 (10), R3 37 (0), R4 60 (34), R5 8 (48).

## 2026-12-08 — E8 adım 3–8: model, çözümleyici, amaç değişikliği, SA kalibrasyonu

- **Çözümleyici** `problem/decoder_e8.py`, problem `problem/problem_e8.py` (E1–E9 kodu değişmedi; decoder'lara
  geriye uyumlu `strict` bayrağı, `Chromosome`'a isteğe bağlı `asg` geni eklendi; eski testler aynen geçiyor).
  Yazıcı geni **iş kalemi** başına: aynı model + aynı renkler (R4'te aynı model farklı siparişte farklı renk
  alabildiği için "parça türü" yerine). Uygun olmayan gen sıradaki uygun yazıcıya onarılır.
- **Plaka sayısını renk belirliyor:** alan alt sınırı 3–6 plaka iken çözümler 12–25 plaka; seviye 1 ve 2 aynı
  rastgele çözümlerde çoğunlukla aynı P'yi veriyor. E8'de yerleştirme geometrisi ikinci planda (raporda bulgu).
- **Kule süresi kat dilimi modeline alındı** (plandaki "en yüksek parça × (renk − 1)" yerine): her kat aralığında o
  kata ulaşan parçaların renk birleşimi − 1 değişim. Eski formül, kuleli plakaya giren uzun tek renkli parça için
  çok renkli parça bittikten sonraki katlarda da değişim yazıyordu (bir plaka 62 saat çıktı). Yeni model de üst
  sınırdır (çok renkli parçanın tüm renkleri tüm katlarında var sayılır).
- **Amaç değişti (öğrenci kararı):** onaylı sözlük sırası P > Y > M işi tek yazıcıya yığmayı ödüllendiriyordu: aynı
  renkler tek yazıcıda daha iyi toplanır. R4'te SA 15 000 FE ile hem çok yazıcılı hem yalnız-U1 çözüm 15 plaka verdi,
  makespan tohuma göre 114–248 sa oynadı. Yeni amaç **ağırlıklı süre (saat)**:
  f = M + 0,5 · Y + 0,25 · P (operatör zahmetinin süre karşılığı). Ağırlıklar duyarlılık analizine girer. Makara
  değişiminin makine süresi (180 s) M'nin içinde ayrıca vardır; 0,5 sa ceza operatör zahmetidir.
- **Karşılaştırma kipleri** aynı çözümleyicide: `mod="siparis"` (bugünkü atölye yöntemi: plaka yalnız kendi
  siparişinin parçalarını alır), `sabit_yazici` (tek yazıcı) ve açgözlü **LPT + renk** sezgiseli (renk grupları
  süreye göre büyükten küçüğe, grup bitince en erken biten yazıcıya; GA-T tohumu ve referans). Böylece rakipler aynı
  algoritma ve FE bütçesiyle optimize edilir; fark yalnız gruplama/atama kuralından gelir.
- **SA sıcaklığı kalibrasyonu** (`tools/e8_sa_kalibre.py`, yeni ayar bütçesi yok): E1'de ayarlı SA'nın (t0 0,003)
  ayar örneklerindeki başlangıç kabul oranı χ0 = 0,50 (Ben-Ameur 2004 tanımı; klasik 0,5 ile aynı). E8'de her örnek
  ve seviye için aynı χ0'ı veren t0 ikiye bölmeyle bulundu (R4 rect 4,36 sa; tüm örnekler 1,0–7,1 sa), t_end/t0
  oranı korunur. Örnekleme ayar tohumlarıyla, FE bütçesi dışında. GA turnuva seçimi ölçekten bağımsız olduğundan
  ayarlı parametreleri aynen kullanılır; yazıcı geni için tek biçimli çaprazlama + gen başına 1/m mutasyon.
- **Koşucu:** yapılandırmada `"problem": "e8"`, `"e8": {...}` (mod, ağırlıklar, yuva, takma_s), örnek başına
  parametre `"instance_params"`. Her plaka kendi türünde (yazıcı, kuleli/kulesiz) bağımsız doğrulanır.

## 2026-12-08 — E8 adım 9: ana deney sonuçları (seviye 1: 1050 koşu, seviye 2: 450 koşu)

Kaynak `results/e8_karsilastirma/OZET.md` (`python -m tools.e8_karsilastir`); R1–R5 × 30 tohum, 20 000 FE,
f = M (sa) + 0,5·Y + 0,25·P.

1. **Renge göre gruplama, siparişe göre gruplamadan her örnekte daha iyi** (f %12–33 düşük; Holm p < 1e-7, A12 = 1).
   Kazancın çoğu plaka sayısından gelir: P %63–76 az (R4: 72 → 22). Y R1/R4/R5'te anlamlı az, R2/R3'te fark yok.
   M R1–R3'te aynı (yazıcılar zaten dengeli), R4'te %2,5, R5'te %28 kısa.
2. **Üç yazıcıyı birlikte kullanmak tek yazıcıdan %46–83 iyi.** Tek yazıcı daha az plaka ve takma ister (iş tek
   yerde toplanır) ama M 2–6 kat uzar; amaç ağırlıklarıyla bu kazanılmaz. Tek yazıcılar arasında U1 > Kobra X > CC2
   (kule değişim süresi sırasıyla 15 / 56 / 100 s).
3. **GA ≈ SA.** Friedman sıralarında R1, R3, R4'te GA; R2, R5'te SA önde. Eşli testte GA R1 ve R4'te anlamlı iyi
   (%3), SA R5'te anlamlı iyi (%2–3, seviye 2'de daha belirgin). İkisi de RS'den ve LPT + renk sezgiselinden iyi
   (R4: 145,6 → 107,8, %26); yalnız R3'te sezgisel (15,70) GA/SA ortalamasından (15,9) biraz iyi. E8'de GA
   sezgiselle tohumlanmadı (`seed_heuristic` kapalı, rastgele başlangıç); R3 az renkli ve sezgisel orada zaten
   iyi. Tohumlu GA (GA-T) adım 10'da denenebilir.
4. **Seviye (dikdörtgen ↔ çokgen) etkisi yok**: hiçbir algoritma/örnekte anlamlı fark yok (Holm p ≥ 0,98).
   Sebep: E8'de plaka sayısını geometri değil renk belirliyor (alan alt sınırı 3–6 plaka, çözümler 9–22).
   E9'da çokgen dizilim plaka azaltıyordu; burada plakalar renk yüzünden zaten seyrek dolu.
5. Sınırlılıklar (adım 10–11'de raporlanacak): renk ataması sentetik, filament takma 180 s sabit, kule süresi
   kat-dilim modeliyle tahmin; tam dilimleme doğrulaması henüz yapılmadı.

Ayrıca: `experiments/analyze.py` E8 özetlerinde eski E1 amaç açıklamasını yazıyordu; E8 koşularında doğru formülü
yazacak şekilde düzeltildi (sayılar değişmedi).

## 2026-12-08 — E8 adım 10: doğrulama ve duyarlılık

**Doğrulama** (`python -m tools.e8_dogrula` → `results/e8_dogrulama/OZET.md`): R4 en iyi GA çözümünden plakalar
parçaların çözümleyici konumlarıyla 3MF'e dizilip (parça başına ayrı nesne) slicer'da dilimlendi. Kuleli plakada her
parça ilk rengine boyandı, model aynı renklerle hesaplandı.
- Tek profilli plakalarda model ↔ slicer: CC2 tek renk −0,7 %, CC2 kuleli +0,3 % (değişim 295 / 296), Kobra X tek
  renk +6,4 %, U1 kuleli +1,7 % (38 / 39). Toplama varsayımı ve kat dilimi kule modeli tutuyor.
- Üç uyumsuzluk (adım 10b'de düzeltilecek):
  1. Kobra X kuleli plakalar CLI'de "WipeTower çakışması" verdi. Kule ayak izi renk sayısıyla değişiyor
     (2 renk: x 15–52, y 177–212; 4 renk: x 15–45, y 180–249); çözümleyicinin yasak bölgesi yalnız 4 renk ölçümü.
     Kuleyi boş yere taşımak da çözmedi; ayak izi ölçüm koşullarından (küp) farklı.
  2. U1'de Figür profiliyle iki parça çakıştı (ağaç destek parça kutusunun dışına taşıyor, aralık 3 mm).
  3. Figür + dekor karışık plakada model parçaları kendi profilleriyle topluyor, slicer tek profil kullanıyor:
     Dekor ile +1,7 / +21,5 %, Figür ile −18 % sapma.

**Duyarlılık** (`python -m tools.e8_duyarlilik_ozet` → `results/e8_duyarlilik/DUYARLILIK.md`; R4, 30 tohum):
renge göre gruplamanın siparişe göre gruplamaya kazancı her koşulda anlamlı (Holm p < 1e-7, A12 = 1):
takma süresi 60 / 180 / 300 s → %13,0 / 12,8 / 12,1; w_Y 0,25 / 0,5 / 1 → %11,4 / 12,8 / 11,7; palet 5 / 8 / 13 →
%24,2 / 14,8 / 12,8 (az renkte gruplama daha çok kazandırıyor: P 11 ↔ 64); CC2 tek yuvalı → %13,9.
CC2 tek yuvalı iken f daha iyi (104,2 ↔ 107,8): CC2'nin kule değişimi pahalı (100 s), kısıt onu çok renkten
uzak tutuyor; 4 yuvalı serbest aramada GA bunu kendiliğinden bulamıyor → yazıcı başına "kule izni" de bir karar
olabilir (gelecek çalışma).

**Tohumlu GA (GA-T)**: R5'te anlamlı iyi (84,8 → 83,0, p_holm 0,02), R3'te sezgiselin değerine (15,70) ulaşıyor
(p_holm 1e-4), R1/R2/R4'te fark yok. Tohumlamak zarar vermiyor.

## 2026-12-08 — E8 adım 10b: model düzeltmeleri (v2) ve yeniden doğrulama

Üç uyumsuzluk için E8 ayarlarına (`experiments/configs/e8_rect_v2.json`, `e8_poly_v2.json`) eklendi:
`tek_profil` (Figür ve Dekor parçası aynı plakaya girmez), `destek_pay` 6 mm (figür zarfı; U1 ağaç destek ölçümü
en çok 10,75 mm, p90 5,29 mm → `results/destek_pay/U1.json`), `kule_yasak` (renk sayısından bağımsız ölçülmüş
kule bölgesi: Kobra X x 15–52, y 177–250; U1 x 10–56, y 215–260,5). Doğrulama slicer'ı `--arrange 0 --orient 0`
ile çağrılıyor (önceden CLI parçaları yeniden diziyor / döndürüyordu; v1 doğrulaması da bununla yeniden koşuldu:
tek profilde ortalama %2,1, en çok %5,4).

**Doğrulama v2** (`python -m tools.e8_dogrula --deney e8_rect_v2` → `results/e8_rect_v2_dogrulama/OZET.md`;
R4 en iyi GA, f = 104,84): 8 plakanın 8'i dilimlendi, çakışma yok (v1'de 5 plaka dilimlenemiyordu). Tüm plakalar tek
profilli; ortalama mutlak hata %3,3, en çok %7,8 (Kobra X tek renk, küçük plaka 1,49 ↔ 1,39 sa). Renk değişimi
model ↔ G-code 250/250, 607/607, 229/228, 126/126; yalnız Kobra X 2 renkli plakada 19 ↔ 29 (slicer kuleye fazladan
temizleme ekliyor).

**v1 ↔ v2 ana deney** (ortalama f, 30 tohum): kısıtlar yalnız karışık örnekte (R4) bağlıyor. R4: GA 107,8 → 111,3
(+%3,2), SA 111,3 → 114,5 (+%2,8), plaka 22 → 29; poly'de GA +%2,5, SA +%1,8. R1/R2/R3/R5'te fark ≤ %1,4 (R3
değişmedi). Sezgisel R4'te 145,6 → 140,0 (rect) / 136,4 (poly). Sonuç sıraları değişmedi: GA ≈ SA (Friedman+Holm
fark yok), ikisi de siparişe göre gruplamadan anlamlı iyi; renk gruplamanın kazancı R4'te %10'un üzerinde kalıyor.
Yorum: v1'in f değerleri R4'te birkaç yüzde iyimserdi (uygulanamayan karışık plakalar); raporda v2 sayıları kullanılır.

## 2026-12-09 — E8 adım 11: sonuçların toplu hali (raporun E8 bölümü)

Raporda **v2** sayıları kullanılır: `results/e8_karsilastirma_v2/OZET.md` (`python -m tools.e8_karsilastir --surum v2`;
v1 özeti `results/e8_karsilastirma/` karşılaştırma için kalır). R1–R5 × 30 tohum, 20 000 FE,
f = M (sa) + 0,5·Y + 0,25·P; kontrol = GA (renge göre gruplama, üç yazıcı). Eşli Wilcoxon, örnek içinde Holm, A12.

**Problem (rapor için tek paragraf):** siparişlerdeki parçalar üç FDM yazıcıya (Elegoo CC2, Anycubic Kobra X,
Snapmaker U1; hepsi 4 yuvalı) atanır, her yazıcıda plakalara yerleştirilir ve plakalar sıralanır. Kromozom =
(permütasyon, dönme, iş kalemi başına yazıcı geni). Çözümleyici aynı renk kümesindeki parçaları siparişten bağımsız
aynı plakada toplar; plaka başına tek işlem profili (figür ↔ dekor); kuleli plakada ölçülmüş kule yasak bölgesi;
figürlere 6 mm destek zarfı. Süreler slicer CLI ölçümü (243 parça × 3 yazıcı), renk değişimi kat dilimi modeli,
makara değişimi 180 s.

**Bulgular:**
1. **Renge göre gruplama, bugünkü siparişe göre gruplamadan her örnekte anlamlı iyi**: f %10–34 düşük (R4 %10,0,
   R1 %14,8, R3 %27,0, R5 %31,0, R2 %33,5; Holm p < 1e-7, A12 = 1). Kazancın kaynağı plaka sayısı (P %60–76 az;
   R4 72 → 29). Filament takma R1 (%15) ve R5'te (%30) anlamlı az; makespan yalnız R5'te (%28) kısa, diğerlerinde
   fark yok.
2. **Üç yazıcıyı birlikte kullanmak, bileşik amaç f'de en iyi tek yazıcıdan (U1) %46–62 iyi** (Kobra X'ten %51–73,
   CC2'den %52–81). Bu süre kazancı değildir; yalnız makespan'de U1'e göre %49–68. (2026-12-30 düzeltmesi: önce
   "tek yazıcıdan %46–81" yazıyordu, ölçü ve rakip belirtilmemişti.) Tek yazıcı genellikle daha az plaka ve takma
   ister ama makespan 2–6 kat uzar. Tek yazıcılar arasında U1 > Kobra X > CC2 (renk değişimi 15 / 56 / 100 s).
3. **GA ≈ SA.** Seviye 1'de GA R1 (%4,2) ve R4'te (%2,8) anlamlı iyi, SA R5'te (%1,8) anlamlı iyi, R2/R3 fark yok.
   Seviye 2'de GA R1'de, SA R2 ve R5'te iyi (%2). Hangisinin önde olduğu örneğe bağlı; farklar %5'in altında.
4. **Optimizasyonun katkısı:** GA, LPT + renk sezgiselinden R1 %26,5, R4 %20,5, R2 %17,9, R5 %2,6 iyi; R3'te
   (az renkli, tek renkli dekor) sezgisel %1,2 iyi. Sezgiselle tohumlanmış GA-T (adım 10) R3'te bu açığı kapatıyor,
   R5'te anlamlı iyileştiriyor, başka yerde zarar vermiyor. RS'ye göre GA %8–17 iyi.
5. **Seviye (dikdörtgen ↔ gerçek ayak izi) etkisi yok** (15 karşılaştırmanın hepsinde Holm p ≥ 0,19). E8'de plaka
   sayısını geometri değil renk belirliyor (alan alt sınırı 3–6 plaka, çözümler 9–29). E9'daki çokgen kazancı
   (R3 6 → 5 plaka) renk kısıtı altında kayboluyor.
6. **Model doğrulaması:** R4 en iyi çözümünün 8 plakası slicer'da dilimlendi (8/8), plaka süresi ortalama mutlak
   hata %3,3 (en çok %7,8); renk değişimi sayısı 5 kuleli plakanın 4'ünde ±1 içinde
   (250/250, 607/607, 229/228, 126/126; Kobra X 2 renk 19/29).
7. **Duyarlılık (adım 10, R4):** gruplamanın kazancı takma süresi 60–300 s, takma ağırlığı 0,25–1 ve palet 5–13
   renkte anlamlı kalıyor (%11–24; az renkte daha büyük). CC2'yi tek yuvalı varsaymak f'yi iyileştirdi → yazıcı
   başına "kuleye izin" kararı gelecek çalışma.

**Sınırlılıklar (raporda ayrı alt başlık):**
- **Toplama varsayımı:** plaka süresi = parça süreleri + hazırlık + renk değişimi; parçalar arası hareket ve aynı
  katta birlikte basmanın kazancı yok sayılır (doğrulamada hata %3,3).
- **Kule değişimi en kötü durum:** çok renkli parçanın bütün renklerinin bütün katlarında kullanıldığı varsayılır
  (kat dilimi modeli üst sınır). Kobra X 2 renkli plakada slicer fazladan temizleme ekliyor (19 ↔ 29 değişim).
- **Renk ataması sentetik:** kaynak 3MF'lerde renk sayısı var, renk kimliği yok; kimlik tohumlu olarak 13 renkli
  stok paletinden atandı (`tools/renk_ata.py`). Sipariş yapısı R4'te gerçek, R1–R3 ve R5'te sentetik.
  5–6 renkli 16 parça 4 renge indirildi.
- **K-GAZ-011 onarımı:** kaynak ağ kapalı değil; süresi 0,25 mm voksel ile yeniden ağlanmış kopyadan ölçüldü
  (ayak izi değişmedi).
- **Duyarlılık ve GA-T v1 modeliyle koşuldu** (adım 10, 10b'den önce). v1 ↔ v2 farkı R4'te f'de %2–3; göreli
  sonuçlar (gruplama kazancı, sıralar) aynı kaldığı için yeniden koşulmadı.
- **Sabit varsayımlar:** üç yazıcı aynı başlangıç yuvalarıyla (beyaz, siyah, ten, kırmızı), makara değişimi 180 s,
  amaç ağırlıkları (0,5 / 0,25) operatör zahmetinin süre karşılığı olarak seçildi.
- **Sipariş bekleme süresi** amaçta yok: bir sipariş sona kalabilir → adım 12.

## 2026-12-09 — E8 adım 12: sipariş bekleme (model + pilot)

- **Hazır zamanı** (`python -m tools.hazir_ata`): her siparişe eşit dağılımlı 0–7 gün (tohum 20261209 + set adı),
  örnek dosyasında `meta.siparis_hazir_saat`. Gerçek tarih yok → varsayım (sınırlılık); ölçek `hazir_carpan` ile
  duyarlılıkta değişir. Ortalama yaş 3,1–3,7 gün.
- **Model** (`problem/decoder_e8.py`): C_s = siparişin plakalarının en geç bitişi, F_s = C_s + r_s,
  B = Σ (F_s/24)² gün², f = M + 0,5·Y + 0,25·P + w_B·B. Plaka sırası kuralı `sira`: takma (eski), yas (takma maliyeti
  − w_yas × en eski siparişin yaşı), perm (plakalar ilk parçalarının perm konumuna göre; sırayı GA belirler, yeni gen
  yok), fifo (en eski sipariş önce; FIFO rakibi = siparişe göre kip + fifo). w_B = 0 + takma iken eski E8 ile birebir
  aynı (adım 12'den önce kaydedilen 20 değerle test). Bekleme ölçüleri her koşuda kaydedilir (B, en uzun/ortalama
  akış, 3 ve 5 günü geçen sipariş).
- **w_B = 0,05:** R4 sezgisel çözümünde M ≈ 115 sa, B'nin hazır yaşından gelmeyen kısmı ≈ 1600 gün² → iki terim aynı
  ölçekte.
- **Pilot** (`results/e8b_pilot/BEKLEME.md`; R1 + R4, 5 ayar tohumu, GA): ortak amaçta en iyi **perm** (R1 121,4,
  R4 186,6), sonra yas (w_yas 1 / 4), takma, bugünkü E8, FIFO. R4'te bugünkü E8'e göre perm: B 2200 → 1402 (−%36),
  en uzun akış 10,5 → 9,2 gün, 5 günü geçen sipariş 30,8 → 21,8; karşılığında Y 26 → 35, P 28 → 31, M aynı.
  FIFO bekleme bakımından E8'den iyi ama plaka 72 (renk gruplaması yok) → ortak amaçta en kötü. Seçim: **perm**.
- **SA** yeni amaçla aynı χ0 (0,50) ile yeniden kalibre (`tools/e8_sa_kalibre.py --e8 ... --seviye rect`,
  `results/e8b_pilot/sa_kalibrasyon.json`; R4 t0 6,0 sa).
- **Ana deney** `experiments/configs/e8b_rect.json`: R1–R5 × 30 tohum, 20 000 FE; GA (kontrol), SA, GA-takma,
  GA-E8 (w_B 0; e8_rect_v2 GA ile aynı tohumlarla aynı olmalı → tutarlılık denetimi), GA-FIFO.
  Özet: `python -m tools.e8b_karsilastir e8b_rect --kontrol GA` → `results/e8b_rect/BEKLEME.md`.

## 2026-12-09 — E8 adım 12: ana deney sonuçları (e8b_rect, 750 koşu)

Kaynak `results/e8b_rect/BEKLEME.md` (`python -m tools.e8b_karsilastir e8b_rect --kontrol GA`); R1–R5 × 30 tohum,
20 000 FE, ortak ölçek f = M + 0,5·Y + 0,25·P + 0,05·B. Tutarlılık: GA-E8 (w_B 0) 150 koşuda e8_rect_v2 GA ile birebir
aynı f (fark 0,0).

| örnek | B (E8 → bekleme) | en uzun akış (gün) | 5 günü geçen sipariş | takma Y | plaka P | makespan M (sa) |
|---|---|---|---|---|---|---|
| R1 | 1377 → 1242 (−%9,8) | 8,13 → 7,70 | 25,9 → 22,7 | 14,9 → 18,1 | 16,8 → 18,9 | 45,6 → 45,0 |
| R2 | 1133 → 1097 (−%3,2) | 7,24 → 7,13 | 21,0 → 20,3 | 9,9 → 10,7 | 13,3 → 14,2 | 12,5 → 12,6 |
| R3 | 542 → 536 (−%1,1) | 7,15 → 7,15 | 8,8 → 8,5 | 8,0 → 8,0 | 13,6 → 13,5 | 8,5 → 8,6 |
| R4 | 2259 → 1428 (−%36,8) | 10,49 → 9,39 | 32,0 → 21,9 | 27,1 → 35,0 | 28,6 → 30,1 | 90,6 → 91,5 |
| R5 | 414 → 385 (−%6,9) | 9,37 → 9,04 | 6,0 → 5,9 | 11,1 → 12,0 | 9,3 → 10,0 | 77,0 → 76,8 |

1. **Bekleme cezası beklemeyi her örnekte anlamlı azaltıyor** (B, Holm p < 0,05); kazanç en çok gerçek sipariş
   yapılı ve uzun kuyruklu R4'te (−%37, en uzun bekleme 1,1 gün kısa, 5 günü geçen sipariş −%32). Bedeli filament
   takma (R4 +8, R1 +3) ve 1–2 plaka; makespan değişmiyor. Yani renk gruplama ↔ öncelik çatışması gerçek ama ucuz:
   0,05 ağırlıkla bir takma ~1 gün² beklemeye değiş tokuş ediliyor. Az ve kısa siparişli R2/R3'te kazanç küçük (iş
   zaten 9–13 saatte bitiyor, bekleme hazır yaşından geliyor).
2. **Plaka sırasını GA'nın belirlemesi (perm) açgözlü takma sırasından iyi**: aynı amaçla GA-takma'ya göre R1–R4'te
   anlamlı iyi (R4 f 196,4 → 187,9), R5'te fark yok. Sıra yeni gen istemeden perm'den okunuyor.
3. **FIFO** en uzun beklemeyi en kısa tutuyor (R4 8,7 gün) ama renk gruplaması olmadığı için plaka 2–5 kat
   (R4 71) ve ortak amaçta her örnekte en kötü (R5 %41 kötü). Saf "en eski önce" kuralı atölye için pahalı; ceza
   terimli renk gruplaması ikisinin ortası.
4. **GA ≈ SA**: SA R2/R4/R5'te %0,8–2,6 iyi, GA R1'de %0,9 iyi (Holm p < 0,05), R3 fark yok — E8'deki tabloyla aynı
   (örneğe bağlı, farklar küçük).
5. **Sınırlılık:** hazır zamanları sentetik (eşit 0–7 gün), w_B tek değer (0,05) ve pilotla; duyarlılık (w_B,
   hazir_carpan) koşulmadı. Sezgisel referans (LPT + renk) bekleme bilmiyor; burada karşılaştırılmadı. Bekleme
   ölçüsünde hazır yaşı da var (F = C + r): yöntemler yalnız C'yi değiştirebilir, F>3 gün sayısı bu yüzden yüksek.

## 2026-12-09 — veri kaynağı (öğrenci kararı, makale öncesi)

- Gerçek setler indirilmiş hazır modellerle kalır; kendi modellerimizle yeniden kurulmaz (yeniden ölçüm + 3000'i aşkın
  koşu; sonuçların mesajı model kaynağına bağlı değil).
- Makalede: modeller lisans nedeniyle paylaşılmaz, yalnız anonim ayak izi + ölçülmüş süre + renk sayısı repoda.
- Sunumda modeller ve görselleri hocaya ayrıca, yalnız ona açık (liste dışı, satışa kapalı) bir sayfada gösterilir;
  kaynak/tasarımcı bilgisi sayfada yazılır.
- İsteğe bağlı ek: kendi şablonlarından gerçek renkli küçük set (R6) ile E8 karşılaştırması (renk kimliği
  sınırlılığını kapatır), zaman kalırsa.

## 2026-12-09 — E8 adım 12 duyarlılığı (e8b_duyarlilik, 240 koşu)

Kaynak `results/e8b_duyarlilik/DUYARLILIK.md` (`python -m tools.e8b_duyarlilik_ozet`); R4, GA, 30 tohum, 20 000 FE,
perm sırası. Her yaş ölçeğinde bugünkü E8 (w_B 0, takma sırası) aynı ölçekle ayrıca koşuldu. Tutarlılık: w_B 0,05 /
0–7 gün koşulu e8b_rect GA ile aynı (B 1428 ↔ 2259).

| koşul | B | F_max | F>5g | Y | P | M |
|---|---|---|---|---|---|---|
| w_B 0,02 | −%33 | −%11 | −%26 | +%22 | +%1 (fark yok) | +%1 (fark yok) |
| w_B 0,05 | −%37 | −%11 | −%32 | +%29 | +%5 | +%1 (fark yok) |
| w_B 0,15 | −%40 | −%11 | −%33 | +%43 | +%15 | +%4 |
| 0–3 gün | −%51 | −%7 | −%80 | +%25 | +%3 | +%2 (fark yok) |
| 0–14 gün | −%24 | −%10 | −%15 | +%35 | +%9 | +%3 |

- Bekleme kazancı her koşulda anlamlı (Holm p < 0,05). w_B'de azalan getiri: B kazancı %33 → %40, bedel (Y, P, M)
  hızla artıyor; 0,02–0,05 uzlaşma aralığı (0,02'de P ve M değişmiyor).
- Yaş ölçeği küçükken bekleme hizmet sırasından gelir ve ceza en etkili; eski kuyrukta B'nin çoğu hazır yaşından
  gelir, kazanç küçülür. Makalede `tablolar/duyarlilik.tex` + paragraf (adım 12 sınırlılığındaki "duyarlılık
  koşulmadı" maddesi kapandı).
- Makale: "İlgili Çalışmalar" `docs/LITERATUR.md` kaynaklarıyla genişletildi (Li 2017, Kucukkoc 2019, Oh 2020, Pinto
  2024, Sugianto–Kim, Hergel–Lefebvre) + karşılaştırma tablosu. Oh 2020 taksonomisinin kategorileri tam metin
  okunmadan yazılmadı; tablo özetlerden derlenen 4 özellik üzerinden.

## BRKGA sonuçları (2026-12-09)
- E1 (10 sentetik örnek): örnekler üzerinden ortalama sıra 3,6 (GA-T 1,8 / SA 2,4 / HC 3,1 / GA 4,1 / RS 6). Kontrol GA-T'den ayrışmaz (p_holm 0,094). Eşli testte tohumsuz GA'dan 4 örnekte iyi, 2'de kötü; GA-T'ye karşı 9 örnekte kötü.
- E8 (R1–R5): ortalama sıra SA 1,8 / GA 2,0 / BRKGA 2,2, anlamlı fark yok. R1 ve R4'te en iyi ortalama (R4: GA'dan %2,3, SA'dan %5 iyi), R2'de ikisinden kötü.
- Sonuç: rastgele anahtar kodlaması sezgisel tohumun yerini tutmuyor; "algoritma ikinci planda" bulgusu güçlü rakiple de korunuyor. Makaleye eklendi.

## 2026-12-28 — Rapor genişletildi (6 → 10 sayfa) ve eşitlik düzeltmesi

- **Eşitlik hatası:** S-R-n025-karisik'te bütün yöntemler aynı çözümü bulur, ama f toplama sırasına göre 1e-16 oynadığı
  için A12 ve ortalama sıralar bunu fark sayıyordu. `experiments/stats.py` değerleri artık 9 ondalığa yuvarlıyor (test
  eklendi). Bütün deneyler yeniden denetlendi: hiçbir testin sonucu ve ayar seçimi değişmedi; yalnız E1 ortalama sıraları
  kaydı (GA-T 1,80 → 1,85, SA 2,40 → 2,45, HC 3,10 → 3,15, BRKGA 3,60 → 3,65, GA 4,10 → 4,15, RS 6,00 → 5,75).
- **Makalede düzeltilen ifadeler:** Şekil 1 ortalama çiziyordu, altyazı "medyan" diyordu. "Popülasyon ~2000 FE'de
  yakınsıyor" yanlıştı: ortalama Hamming 2000 FE'de ~0,5, 5000 FE'de ~0,3, sonra 0,2–0,3. Renge göre gruplamada makespan
  R5'te de iyileşiyor (107 → 77 saat).
- **Eklenenler:** sözde kod, deney özeti, GA-T'nin örnek başına testleri, E4 tablosu ve çeşitlilik şekli, bütçe tablosu,
  gerçek setlerde alt sınır / sezgisel / doluluk, R3 yerleşimi, R4 zaman çizelgesi, E1 ayrıntı eki.
- **Dürüst sonuç:** gerçek setlerin dikdörtgen seviyesinde GA/SA, büyükten küçüğe dizme sezgiselinin plaka sayısını
  azaltmıyor (R2, R4, R5'te sezgisel zaten alt sınırda). Kazanç R3'ün gerçek ayak izinde (kutusunun %55'i dolu; öteki
  setlerde %68–80) ve Problem 2'de.
