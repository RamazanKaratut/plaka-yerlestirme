# Rapor

Türkçe, IEEE konferans biçimi (`IEEEtran`), 10 sayfa: [makale.pdf](makale.pdf).

1. `python -m tools.rapor_tablolari` → `tablolar/*.tex`; `python -m tools.rapor_sekilleri` → `sekiller/*.pdf`
   (elle sayı kopyalanmaz; deney değişirse yeniden çalıştırın).
2. Derleme: `pdflatex makale && bibtex makale && pdflatex makale && pdflatex makale` (MiKTeX/TeX Live) ya da bu klasörü
   Overleaf'e zip olarak yükleyin (pdfLaTeX, ana dosya `makale.tex`).

Basılacak kopya (öğrenci numaralı kapak, git dışı): `kapak_ozel.tex` içine `\renewcommand{\ogrencino}{Öğrenci No: ...\\}`
yazılır, sonra `pdflatex -jobname=makale_baski "\def\baski{}\input{makale}"` (bibtex `makale_baski` ile aynı döngü).

Metin kaynağı `docs/KARARLAR.md`. Kaynakça künyeleri 2026-12-28'de Crossref/yayıncı kayıtlarından kontrol edildi.

## E8 rapor notu (2026-12-09)

- Sayılar **v2**'den: `results/e8_karsilastirma_v2/`. v1 yalnız "model düzeltmesinin etkisi" için.
- Doğrulama `results/e8_rect_v2_dogrulama/OZET.md`; duyarlılık `results/e8_duyarlilik/DUYARLILIK.md` (v1 modeliyle).
- Ana mesaj: kazanç algoritmadan çok **problem kurgusundan** (renge göre gruplama, çok yazıcı) geliyor.
