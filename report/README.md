# Rapor

Türkçe, IEEE konferans biçimi (`IEEEtran`). Bu bilgisayarda LaTeX yok; Overleaf'te derlenir.

1. `python -m tools.rapor_tablolari` → `tablolar/*.tex` ve `sekiller/*.pdf` `results/` altından üretilir
   (elle sayı kopyalanmaz; deney değişirse yeniden çalıştırın).
2. Overleaf: bu klasörü (`makale.tex`, `kaynaklar.bib`, `tablolar/`, `sekiller/`) zip olarak yükleyin, derleyici
   pdfLaTeX, ana dosya `makale.tex`.

Metin kaynağı `docs/KARARLAR.md`. Kaynakça künyeleri teslimden önce DOI'lerinden bir kez kontrol edilmeli.

## E8 rapor notu (2026-12-09)

- Sayılar **v2**'den: `results/e8_karsilastirma_v2/`. v1 yalnız "model düzeltmesinin etkisi" için.
- Doğrulama `results/e8_rect_v2_dogrulama/OZET.md`; duyarlılık `results/e8_duyarlilik/DUYARLILIK.md` (v1 modeliyle).
- Ana mesaj: kazanç algoritmadan çok **problem kurgusundan** (renge göre gruplama, çok yazıcı) geliyor.
