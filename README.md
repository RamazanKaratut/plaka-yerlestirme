# Genetik Algoritma ile 3D Baskı Plakasına Parça Yerleştirme

"Zeki Optimizasyon Teknikleri" dersi dönem projesi. FDM yazıcıda basılacak parçaların XY ayak izleri,
en az sayıda plakaya ve en az boş alanla yerleştirilir. Genetik algoritma; rastgele arama, tepe tırmanma
ve tavlama benzetimi ile eşit FE bütçesinde, 30 bağımsız koşu ve parametrik olmayan testlerle karşılaştırılır.

## Kurulum

```bash
python -m venv .venv
.venv\Scripts\activate            # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt   # sürümler sabit
python -m pytest                  # geçerlilik, FEs, operatör ve istatistik testleri
```

Python 3.12 ile denendi.

## Deneyleri yeniden üretme

Her deney bir yapılandırma dosyasıdır; tek komutla koşar, sonuçları toplar, tablo ve grafikleri üretir:

```bash
python -m experiments.run experiments/configs/adim1_demo.json      # 1. adım: RS ve GA, 30 tohum
python -m experiments.run experiments/configs/pilot_maxfes.json    # MaxFEs pilotu
python -m experiments.run <config> --analyze-only                  # yalnız analiz (ham sonuçlar varsa)
```

Çıktılar `results/<deney>/` altında: `OZET.md` (özet + testler), `tables/`, `figures/` (PNG + PDF),
`runs.csv` (koşu başına son değerler), `convergence.csv.gz`, `diversity.csv.gz`.
Koşu başına ham JSON'lar (`raw/`) repoya girmez; yarıda kalan deney kaldığı yerden devam eder.
Sentetik örnekler `python -m problem.synthetic` ile aynen yeniden üretilir.

## Yapı

```
problem/      instance (plaka, örnek, JSON), decoder_rect (seviye 1: first-fit + BLF), problem (evaluate + FEs),
              validate (shapely ile bağımsız geçerlilik), heuristics (referans sezgisel), synthetic (örnek üreteci)
algos/        random_search, ga, operators (OX, PMX, tek biçimli, swap, ters çevirme, dönme)
experiments/  seeds.txt (30 ortak tohum), configs/, run (koşucu), analyze (tablo + grafik), stats (Wilcoxon, A12)
instances/    synthetic/ (10 sentetik dikdörtgen örnek); gerçek setler 3. adımda (anonim ayak izleri)
results/      deney çıktıları
report/       makale (LaTeX, 4. adım)
docs/         KARARLAR.md: tasarım ve protokol kararları (raporun yöntem bölümünün kaynağı)
tests/        pytest
```

## Model özeti

- **Kromozom:** parça permütasyonu + parça başına dönme geni (seviye 1'de 0°/90°).
- **Decoder:** parçalar sırayla, açık plakalar 1, 2, … sırasıyla denenir; parça sığdığı ilk plakada en alttaki,
  eşitlikte en soldaki konuma (delikler dahil) konur; sığmazsa yeni plaka açılır. Geçersiz çözüm üretilmez.
- **Boşluk:** parçalar arası `gap`, plaka kenarına ve yasak bölgeye `margin` (varsayılan 3 / 3 mm).
- **Amaç (küçük iyi):** `f = N + (1 − Σuᵢ²/N)`; N plaka sayısı, uᵢ plaka doluluğu. Plaka sayısı her zaman önce gelir.
- **Bütçe:** yalnız MaxFEs. Sayaç `Problem.evaluate` içinde; elitler FE harcamaz.
- **İstatistik:** t-testi yok. İki algoritma: Wilcoxon (eşleşmiş tohumlar) + Vargha–Delaney A12;
  çok algoritma / çok örnek: Friedman + Holm (2. adım).

Ayrıntılar ve gerekçeler: [docs/KARARLAR.md](docs/KARARLAR.md).

## Veri ve gizlilik

Repoda STL/3MF yoktur: indirilen modellerin lisansları yeniden dağıtıma izin vermeyebilir ve sipariş
dosyaları müşteri verisidir. Gerçek örnekler yalnızca anonimleştirilmiş, sadeleştirilmiş ayak izi
çokgenleri ve yükseklikler olarak tutulur.

## Durum

- [x] 1. adım: iskelet, sentetik örnekler, seviye 1 decoder, FEs sayaçlı problem, RS + GA, testler, uçtan uca demo
- [ ] 2. adım: tepe tırmanma, tavlama benzetimi, Friedman + Holm, ayar (eşit ayar bütçesi)
- [ ] 3. adım: gerçek ürün setleri (ayak izi çıkarma), çokgen decoder
- [ ] 4. adım: E1–E4 deneyleri, rapor, sunum
