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
python -m experiments.tune                                         # parametre ayarı -> experiments/tuned_params.json
python -m experiments.run experiments/configs/e1.json              # E1: RS, HC, SA, GA, GA-T (ayarlı), 30 tohum
python -m experiments.run experiments/configs/e4_secim_baskisi.json # E4: turnuva k = 2 / 4 / 8
python -m experiments.run experiments/configs/uzun_n200.json       # bütçe eğilimi, n=200, 100 000 FE
python -m experiments.run experiments/configs/adim1_demo.json      # 1. adım demosu: RS ve GA
python -m experiments.run experiments/configs/pilot_maxfes.json    # MaxFEs pilotu
python -m experiments.run <config> --analyze-only                  # yalnız analiz (ham sonuçlar varsa)
```

Çıktılar `results/<deney>/` altında: `OZET.md` (özet + testler), `tables/`, `figures/` (PNG + PDF),
`runs.csv` (koşu başına son değerler), `convergence.csv.gz`, `diversity.csv.gz`.
Koşu başına ham JSON'lar (`raw/`) repoya girmez; yarıda kalan deney kaldığı yerden devam eder.
Sentetik test (`instances/synthetic`, S-R-*) ve ayar (`instances/tuning`, S-T-*) örnekleri `python -m problem.synthetic`
ile aynen yeniden üretilir. Ayar yalnız ayar örnekleri ve ayar tohumlarıyla (`experiments/seeds_tuning.txt`) yapılır.

## Yapı

```
problem/      instance (plaka, örnek, JSON), decoder_rect (seviye 1: first-fit + BLF), problem (evaluate + FEs),
              validate (shapely ile bağımsız geçerlilik), heuristics (referans sezgisel), synthetic (örnek üreteci)
algos/        random_search, local_search (HC, SA, ortak komşuluk), ga (+ tohumlu GA), operators, diversity
experiments/  seeds.txt (30 test tohumu), seeds_tuning.txt (ayar tohumları), configs/, run (koşucu), tune (ayar),
              analyze (tablo + grafik), stats (Wilcoxon, A12, Friedman, Holm)
instances/    synthetic/ (10 test örneği), tuning/ (3 ayar örneği); gerçek setler 3. adımda (anonim ayak izleri)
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
- **İstatistik:** t-testi yok. İki algoritma: Wilcoxon (eşleşmiş tohumlar) + Vargha–Delaney A12, örnek içinde Holm;
  çok algoritma: örnek başına Friedman; örnekler üzerinden Friedman + kontrole karşı Holm düzeltmeli post-hoc.

Ayrıntılar ve gerekçeler: [docs/KARARLAR.md](docs/KARARLAR.md).

## E8: çok yazıcılı atama + renge göre gruplama

> **Soru:** siparişler üç yazıcıya (CC2, Kobra X, U1) nasıl dağıtılmalı, plakalar siparişe göre mi renge göre mi
> doldurulmalı?
> **Kromozom:** permütasyon + dönme + iş kalemi başına yazıcı geni. **Amaç (saat, küçük iyi):**
> f = M + 0,5·Y + 0,25·P (M makespan, Y filament takma, P plaka). Süreler slicer CLI ile ölçüldü
> (`tools/sure_olc.py`, `tools/renk_degisim_olc.py`), model 8/8 plakada slicer'a karşı doğrulandı (hata %3,3).
> **Sonuç (v2, R1–R5 × 30 tohum):** renge göre gruplama siparişe göreden %10–34 iyi; üç yazıcı tek yazıcıdan
> %46–81 iyi; GA ≈ SA (örneğe göre biri %2–4 önde); dikdörtgen ↔ gerçek ayak izi farkı yok.
> **Sipariş bekleme (adım 12):** amaca 0,05·Σ(F_s/24)² eklenince R4'te bekleme %37 azalıyor (5 günü geçen sipariş
> 32 → 22), bedeli 8 filament takma; FIFO en uzun beklemeyi kısaltıyor ama plaka 2–5 kat.
> Ayrıntı ve sınırlılıklar: KARARLAR "2026-12-09 — E8 adım 11"; plan `docs/PLAN_E8.md`.

```bash
python -m experiments.run experiments/configs/e8_rect_v2.json --workers 15   # seviye 1 (raporda kullanılan)
python -m experiments.run experiments/configs/e8_poly_v2.json --workers 15   # seviye 2 (gerçek ayak izi)
python -m tools.e8_karsilastir --surum v2     # -> results/e8_karsilastirma_v2/OZET.md
python -m tools.e8_dogrula --deney e8_rect_v2 # slicer doğrulaması (slicer kurulu olmalı)
python -m tools.e8_duyarlilik_ozet            # -> results/e8_duyarlilik/DUYARLILIK.md
python -m tools.hazir_ata                     # adım 12: sipariş hazır zamanları (örneklere yazılmış)
python -m experiments.run experiments/configs/e8b_rect.json --workers 15   # adım 12: sipariş bekleme
python -m tools.e8b_karsilastir e8b_rect --kontrol GA   # -> results/e8b_rect/BEKLEME.md
```

## Veri ve gizlilik

Repoda STL/3MF yoktur: indirilen modellerin lisansları yeniden dağıtıma izin vermeyebilir ve sipariş
dosyaları müşteri verisidir. Gerçek örnekler yalnızca anonimleştirilmiş, sadeleştirilmiş ayak izi
çokgenleri ve yükseklikler olarak tutulur.

## Zinciri sürdürme

Koşucu biten koşuları (`results/<deney>/raw/*.json`) atlar, kaldığı yerden devam eder; durdurulunca yalnız o anda
yarım kalan koşular yeniden koşulur (sonuçlar tohumla belirlendiği için aynı çıkar):

```bash
P=.venv/Scripts/python
for c in e7a_u1 e7a_kobra_x; do $P -m experiments.run experiments/configs/$c.json --workers 15 > results/$c.log 2>&1 < /dev/null || break; done
```

E9 (gerçek setler):

```bash
P=.venv/Scripts/python
for c in e9_rect e9_poly; do $P -m experiments.run experiments/configs/$c.json --workers 15 > results/$c.log 2>&1 < /dev/null || break; done
```

E8 (çok yazıcı + renk gruplama; 2026-12-08 başladı):

```bash
P=.venv/Scripts/python
for c in e8_rect e8_poly; do $P -m experiments.run experiments/configs/$c.json --workers 15 > results/$c.log 2>&1 < /dev/null || break; done
```

2026-12-06 akşam: E7 dahil bütün zincir bitti. Ham dosyalar git dışı olduğu için başka bilgisayarda yarım kalan
zincir orada sürdürülmeli; burada başlatılırsa sıfırdan (ama aynı sonuçla) koşar.

## Durum

- [x] 1. adım: iskelet, sentetik örnekler, seviye 1 decoder, FEs sayaçlı problem, RS + GA, testler, uçtan uca demo
- [x] 2. adım: tepe tırmanma, tavlama benzetimi, tohumlu GA, fenotip çeşitliliği, Friedman + Holm, ayar altyapısı
- [x] Parametre ayarı (2026-12-04): GA k8/SP100/pm 1/n, HC swap r0.1, SA t0 0.003 → 1e-5 (`results/ayar/AYAR.md`)
- [x] E1 (1500 koşu), E4 seçim baskısı (360), bütçe eğilimi n200 (30): 2026-12-05 bitti; özetler `results/<deney>/OZET.md`, yorum `docs/KARARLAR.md`
- [x] E7 plaka/yazıcı (CC2, Kobra X, U1; kulesiz ve kuleli): 5 yapılandırma, 3000 koşu, 2026-12-06 bitti; karşılaştırma `python -m tools.e7_karsilastir` → `results/e7_karsilastirma/OZET.md`
- [x] E8 çok yazıcılı atama + renk gruplama (adım 1–11, 2026-12-09): v2 ana deney 1500 koşu, doğrulama, duyarlılık; özet `results/e8_karsilastirma_v2/OZET.md`, yorum KARARLAR 2026-12-09
- [x] E8 adım 12: sipariş bekleme (karesel akış süresi), e8b_rect 750 koşu, 2026-12-09; özet `results/e8b_rect/BEKLEME.md`
- [x] 3. adım: gerçek setler R1–R5 (`tools/katalog.py` → `instances/real/`, `tools/gercek_setler.py`), çokgen decoder (`problem/decoder_poly.py`)
- [x] E9 gerçek setler, seviye 1 ve 2 (`configs/e9_*.json`): 600 koşu, 2026-12-07 bitti; karşılaştırma `python -m tools.e9_karsilastir` → `results/e9_karsilastirma/OZET.md`
- [ ] 4. adım: E1–E4 deneyleri, rapor, sunum
