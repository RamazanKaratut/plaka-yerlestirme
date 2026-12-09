# Literatür taraması (2026-12-09)

Amaç: makaleyi yayına çevirmeden önce "çok yazıcılı FDM'de renge göre gruplama + kule + sipariş bekleme" kurgusunu
daha önce yapan var mı, makalenin konumu ne olmalı. Web aramasıyla yapıldı (özet ve kayıt sayfaları; tam metinler
okunmadı). Künyeler kaynağa eklenmeden önce DOI'den doğrulanmalı. **[doğrula]** = yazar listesi/künye eksik.

## 1. Derlemeler (makalede mutlaka atıf)

- **Oh, Witherell, Lu, Sprock (2020)**, *Nesting and scheduling problems for additive manufacturing: A taxonomy and
  review*, Additive Manufacturing 36, 101492, doi 10.1016/j.addma.2020.101492. 53 çalışma; Parça–Yapım–Makine
  boyutlu sınıflama. Bizim problemi bu sınıflamaya yerleştirmek konumlamanın en hızlı yolu.
- **Pinto, Silva, Thürer, Moniz (2024)**, *Nesting and scheduling optimization of additive manufacturing systems:
  Mapping the territory*, Computers & Operations Research. En güncel derleme. [doğrula: cilt/sayfa]
- *Scheduling for Additive Manufacturing: a literature review*, Gestão & Produção (SciELO, açık erişim). [doğrula]
- *A framework for production planning in additive manufacturing*, Int. J. Production Research (2022/23),
  doi 10.1080/00207543.2022.2160026. [doğrula: yazarlar]

## 2. Eklemeli üretimde yerleştirme + çizelgeleme (modeller)

- **Li, Kucukkoc, Zhang (2017)**, *Production planning in additive manufacturing and 3D printing*, Computers &
  Operations Research 83, 157–172, doi 10.1016/j.cor.2017.01.013. Parçaları makine gruplarına atama, birim malzeme
  maliyeti; MILP + best-fit sezgiselleri. Alanın başlangıç makalesi.
- **Kucukkoc (2019)**, *MILP models to minimise makespan in additive manufacturing machine scheduling problems*,
  Computers & Operations Research 105, 58–67, doi 10.1016/j.cor.2019.01.006. Tek, özdeş ve özdeş olmayan paralel
  makine; makespan. **Hakem bu tür bir kesin modelle karşılaştırma isteyebilir.**
- Cakici, Kucukkoc, Akdemir (2025), kısıt programlama, SLM makineleri, J. Oper. Res. Soc. 76(3), 590–605. [doğrula]
- Logic-based Benders ayrıştırması, ilişkisiz paralel AM makineleri, Annals of OR (2026). [doğrula]
- Rodriguez vd. (2025), *Nesting and scheduling in AM: the impact of practical nesting strategies on overall
  makespan efficiency*, IET Collaborative Intelligent Manufacturing, doi 10.1049/cim2.70036. Bizim "geometri ikinci
  planda" bulgumuzla doğrudan ilgili.
- Stott, Sriskandarajah, Stauffer (2026), geç parça sayısını en küçükleme, karmaşıklık + algoritmalar, Production
  and Operations Management (Sage). Sipariş bekleme bölümüyle ilgili.
- Pikselli yerleştirme + rastgele anahtarlı GA (BRKGA), *An efficient pixel-based packing algorithm for additive
  manufacturing production planning* (Optimization Online 2022). Bizim seviye-2 raster çözümleyicimize çok yakın;
  **BRKGA güçlü rakip olarak önerilebilir.** [doğrula]
- Branch-and-cut, PBF'de bütünleşik yerleştirme + parti çizelgeleme (arXiv 2308.09468). [doğrula]

## 3. Malzeme/renk değişimli AM çizelgeleme (bize en yakın)

- Tavakkoli-Moghaddam, Shirazian, Vahedi-Nouri vd. (2020), *A bi-objective scheduling model for AM with multiple
  materials and sequence-dependent setup time*, APMS 2020, Springer, doi 10.1007/978-3-030-57997-5_52. Makespan +
  gecikme, malzemeye bağlı hazırlık süresi, artırılmış ε-kısıt. [doğrula: tam yazar listesi]
- Aynı ekipten IJPR (2021), doi 10.1080/00207543.2021.1987550. [doğrula]
- *Single batch processing machine scheduling with sequence-dependent setup times and multi-material parts in AM*,
  CIRP J. Manufacturing Science and Technology (2022). [doğrula]
- Sugianto, Kim, *Rule-based genetic algorithms for integrated scheduling of parallel batch AM and batch delivery*
  (SSRN 4255722): özdeş olmayan paralel AM makineleri, aynı malzemeli parçalar aynı yapımda, sıraya bağlı hazırlık.
  **Kurgu olarak bize en yakın çalışma; farkı mutlaka yazılmalı.** [doğrula: yayımlandığı dergi]
- Çok malzemeli parçaların PBF'de yerleştirilmesi ve çizelgelenmesi (ICLS 2022, MILP, gecikme). [doğrula]
- Benzer yapı başka sektörde: baskı makinelerinde renk partilemesi, ilişkisiz paralel makine + sıraya bağlı hazırlık
  (GRASP); tekstil boyamada renk ailesi uyumlu paralel partileme (MDPI Mathematics). Analoji olarak atıf.

## 4. FDM'e özgü çok renk / çok yazıcı

- **Hergel, Lefebvre (2014)**, *Clean color: Improving multi-filament 3D prints*, Computer Graphics Forum 33(2),
  469–478, doi 10.1111/cgf.12318. Takım yolu düzeyinde çok filament kalitesi; kule/temizleme literatürünün kaynağı.
- Sıralı (nesne nesne) baskıda yerleştirme + çizelgeleme, renk değişimini azaltma motivasyonlu, doğrusal aritmetik
  model + CEGAR çözücü (arXiv 2503.05071) ve devamı (arXiv 2603.12224). **Tek yazıcı, tek plaka**; çok yazıcıya
  dağıtım yok.
- Paprocka, Kempa (2021), FDM makinesi darboğazlı iş atölyesi, bakım kaynaklı kullanılamazlık, karınca kolonisi.
- Bulut AM'de çok FDM yazıcıya çok görev, NSGA-II (J. Industrial Engineering and Management). [doğrula]
- Çok ekstruderli eşzamanlı FFF'de takım yolu ataması (yazıcı içi paralellik; farklı problem).
- Dilimleyiciler (BambuStudio ToolOrdering, SuperSlicer, OrcaSlicer "no sparse layers") katman içinde değişim
  sırasını en iyiler; plaka/yazıcı düzeyinde gruplama yapmaz. Akademik değil, gerekçe için dipnot olabilir.

## 5. Sonuç: boşluk ve makalenin konumu

**Literatürün çoğu toz yataklı füzyon (SLM/SLS)** üzerine: orada yapım bir *parti işleme makinesidir*, süre
yüksekliğe/hacme bağlıdır, malzeme değişimi yapımlar *arasında* bir hazırlık süresidir. **FDM'de** ise:
1. plaka süresi parçaların toplamıdır (partileme süre kazandırmaz, yalnız hazırlık/plaka sayısı kazandırır);
2. renk değişimi plakanın *içinde* olur ve plakada yer kaplayan bir kule yasak bölgesi doğurur;
3. çok renkli parçalar ve yazıcıya göre çok farklı değişim süreleri (takım değiştirici 15 s ↔ tek nozul 100 s) var.

Bulduğum hiçbir çalışma bu üçünü birlikte, **siparişten bağımsız renk kümesi gruplaması + yazıcıya atama +
ölçülmüş kule** olarak modellemiyor; dilimleyiciyle ölçüm ve tam plaka doğrulaması da yaygın değil (çoğu çalışma
süre için analitik formül kullanıyor). Bu, bir tarama sonucu, kanıt değil: Google Scholar'da "multi-color FDM
scheduling", "filament change", "print farm" ile tam metin kontrolü önerilir.

**Önerilen konumlama:** "Toz yataklı AM için geliştirilen malzeme-gruplamalı yerleştirme/çizelgeleme yaklaşımını
çok renkli FDM'e uyarlıyoruz; FDM'e özgü üç fark (toplamsal süre, plaka içi renk değişimi ve kule, yazıcıya özgü
değişim süresi) modele giriyor ve gerçek dilimleyiciyle doğrulanıyor."

## 6. Yayın için yapılacaklar (taramadan çıkan)

1. İlgili çalışmalar bölümünü yukarıdaki 1–4 ile yeniden yaz (özellikle Oh 2020, Li 2017, Kucukkoc 2019, Sugianto–Kim,
   Tavakkoli-Moghaddam 2020, Hergel–Lefebvre 2014, sıralı baskı arXiv).
2. Rakip: BRKGA (yerleştirme literatüründe standart) ve küçük örneklerde Kucukkoc tipi MILP alt sınırı/kesin çözüm.
3. Gerçek renkli/tarihli sipariş seti (R6).
4. Taksonomi (Oh 2020) içinde problemin sınıfını bir tabloyla göster.
