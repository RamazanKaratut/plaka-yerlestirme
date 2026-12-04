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
