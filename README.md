# Genetik Algoritma ile 3D Baskı Plakasına Parça Yerleştirme

"Zeki Optimizasyon Teknikleri" dersi dönem projesi — Ramazan Karatut.

**Rapor (10 sayfa, 23 kaynak): [report/makale.pdf](report/makale.pdf)**

3B baskı atölyesinin iki günlük kararı optimize edilir: (1) parçaların XY ayak izlerini en az plakaya yerleştirmek,
(2) çok renkli siparişleri üç yazıcıya dağıtmak. Genetik algoritma (GA, sezgiselle tohumlu GA-T); rastgele arama, tepe
tırmanma, tavlama benzetimi ve BRKGA ile **eşit bütçede (20 000 FE), 30 ortak tohumla ve parametrik olmayan testlerle**
karşılaştırılır. Toplam 9780 koşu.

## Sonuçlar bir bakışta

| Soru | Sonuç | Nerede |
|---|---|---|
| Hangi algoritma daha iyi? (E1, 10 örnek) | Ortalama sıra: GA-T 1,85 · SA 2,45 · HC 3,15 · BRKGA 3,65 · GA 4,15 · RS 5,75. SA, HC ve BRKGA, GA-T'den anlamlı olarak ayrışmıyor; tohumsuz GA ve RS anlamlı olarak kötü (Friedman + Holm). | [OZET](results/e1/OZET.md) |
| Seçim baskısı? (E4, k = 2/4/8) | k = 8 her örnekte en iyi. k = 2'de popülasyon hiç yoğunlaşmıyor. | [OZET](results/e4_secim_baskisi/OZET.md) |
| Gerçek ürünlerde işe yarıyor mu? (E9, R1–R5) | Büyükten küçüğe dizmek çoğu sette zaten yeterli. Gerçek ayak izi yalnız açacaklarda plaka kazandırıyor (6 → 5, 30/30 koşu). | [OZET](results/e9_karsilastirma/OZET.md) |
| Çok yazıcı + renk gruplama? (E8) | Bileşik amaçta (f = M + 0,5·Y + 0,25·P; süre kazancı değil) renge göre gruplama siparişe göreden %10–34, üç yazıcı en iyi tek yazıcıdan (U1) %46–62 iyi. Süre modeli dilimleyiciye karşı %3,3 hatalı. | [OZET](results/e8_karsilastirma_v2/OZET.md) |
| Bekleyen siparişler? (E8b) | Bekleme cezası R4'te karesel beklemeyi %37 azaltıyor, bedeli 8 filament takma. | [BEKLEME](results/e8b_rect/BEKLEME.md) |

![E1 yakınsama](docs/sekiller/e1_yakinsama.png)
*E1 yakınsaması: f − alt sınır (log), 30 koşu ortalaması ve çeyrekler arası bant.*

![R3 yerleşimi](docs/sekiller/r3_yerlesim.png)
*72 açacağın en iyi yerleşimi: üstte dikdörtgen kutularla 6, altta gerçek ayak iziyle 5 plaka.*

![R4 çizelgesi](docs/sekiller/e8_cizelge_R4.png)
*R4'ün en iyi çözümleri: plakaları siparişe göre doldurmak 72, renge göre doldurmak 30 plaka.*

**Yapay zekâ kullanımı:** kod, deneylerin yürütülmesi, şekiller ve metin yazımında Claude (Claude Code) kullanıldı;
ayrıntılı beyan raporun sonundadır.

## Kurulum

```bash
git clone https://github.com/RamazanKaratut/plaka-yerlestirme.git
cd plaka-yerlestirme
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
python -m experiments.run experiments/configs/e1.json              # E1: RS, HC, SA, GA, GA-T, BRKGA (ayarlı), 30 tohum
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
algos/        random_search, local_search (HC, SA, ortak komşuluk), ga (+ tohumlu GA), brkga, operators, diversity
experiments/  seeds.txt (30 test tohumu), seeds_tuning.txt (ayar tohumları), configs/, run (koşucu), tune (ayar),
              analyze (tablo + grafik), stats (Wilcoxon, A12, Friedman, Holm)
instances/    synthetic/ (10 test örneği), tuning/ (3 ayar örneği); real/ (R1–R5, anonim ayak izleri)
results/      deney çıktıları
report/       makale (LaTeX + PDF); tablolar ve şekiller tools/ betiklerinden üretilir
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
> **Sonuç (v2, R1–R5 × 30 tohum):** f'de renge göre gruplama siparişe göreden %10–34 iyi; üç yazıcı en iyi tek yazıcıdan
> (U1) %46–62, tek CC2'den %52–81 iyi (yalnız makespan'de U1'e göre %49–68); GA ≈ SA (örneğe göre biri %2–4 önde); dikdörtgen ↔ gerçek ayak izi farkı yok.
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

## Yarıda kalan deneyi sürdürme

Koşucu biten koşuları (`results/<deney>/raw/*.json`) atlar; aynı komut kaldığı yerden devam eder. Sonuçlar tohumla
belirlendiği için yeniden koşulan koşu aynı çıkar. Ham dosyalar git dışıdır: başka bilgisayarda deney baştan koşar.

## Raporu yeniden üretme

```bash
python -m tools.rapor_tablolari    # report/tablolar/*.tex
python -m tools.rapor_sekilleri    # report/sekiller/*.pdf ve docs/sekiller/*.png (yerleşim şekilleri raw/ ister)
cd report && pdflatex makale && bibtex makale && pdflatex makale && pdflatex makale
```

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
- [x] BRKGA rakibi (E1 ve E8 v2'ye eklendi), 2026-12-09
- [x] 4. adım: rapor (`report/makale.pdf`), 2026-12-28
- [ ] Sunum
