"""Popülasyon çeşitliliği: genotip ve fenotip ayrı ölçülür.

Genotip (kromozom düzeyi)
  div_perm : permütasyonlarda ortalama ikili konumsal Hamming uzaklığı (0-1)
  div_rot  : dönme genlerinde ortalama ikili Hamming uzaklığı (0-1)
  div_tip  : simetriden arındırılmış genotip — her konumdaki (parça tipi, dönme geni) çifti üzerinden Hamming.
             Aynı modelin kopyaları birbirinin yerine geçtiğinden, kopyaları yer değiştirmiş iki permütasyon
             div_perm'de farklı, div_tip'te aynı görünür. Bütün parçaları farklı olan örnekte div_tip ≈ div_perm.

Fenotip (yerleşim düzeyi; decoder çıktısı, aynı FE'den alınır)
  fen_benzersiz : popülasyondaki farklı yerleşim sayısı / SP. Yerleşim anahtarı kopya simetrisine ve plaka
                  sırasına göre değişmez: her plakada (tip, dönme, x, y) çokluğu, plakalar da sırasız küme.
  fen_doluluk   : plaka doluluk profillerinin (azalan sıralı, sıfırla tamamlanmış) ortalama ikili L1 uzaklığı.
  fit_std       : uygunluk standart sapması.
"""
from __future__ import annotations

import hashlib

import numpy as np

from problem.decoder_rect import Layout


def mean_pairwise_hamming(M: np.ndarray) -> float:
    """M: (SP, n) tamsayı matrisi -> ortalama ikili Hamming / n."""
    sp, n = M.shape
    if sp < 2:
        return 0.0
    farkli = 0
    for a in range(sp - 1):
        farkli += int((M[a + 1:] != M[a]).sum())
    return farkli / (n * sp * (sp - 1) / 2)


def type_sequences(perms: np.ndarray, rots: np.ndarray, types: np.ndarray, n_rot: int) -> np.ndarray:
    """(SP, n) permütasyonları, konum başına (tip, dönme) koduna çevirir."""
    return types[perms] * n_rot + np.take_along_axis(rots, perms, axis=1)


def layout_key(lay: Layout, types: np.ndarray) -> bytes:
    """Kopya simetrisinden ve plaka sırasından bağımsız yerleşim anahtarı."""
    plakalar = []
    for p in range(lay.n_plates):
        i = np.flatnonzero(lay.plate == p)
        satir = np.c_[types[i], lay.rot[i], np.round(lay.x[i], 4), np.round(lay.y[i], 4)]
        satir = satir[np.lexsort(satir.T[::-1])]
        plakalar.append(satir.tobytes())
    govde = b"".join(len(b).to_bytes(4, "little") + b for b in sorted(plakalar))
    return hashlib.blake2b(govde, digest_size=16).digest()      # süreçten bağımsız (hash() tuzlu)


def fill_profile(lay: Layout) -> np.ndarray:
    return np.sort(lay.fill)[::-1]


def mean_pairwise_fill_l1(profiles: list[np.ndarray]) -> float:
    sp = len(profiles)
    if sp < 2:
        return 0.0
    L = max(len(p) for p in profiles)
    M = np.zeros((sp, L))
    for i, p in enumerate(profiles):
        M[i, :len(p)] = p
    toplam = 0.0
    for a in range(sp - 1):
        toplam += float(np.abs(M[a + 1:] - M[a]).sum())
    return toplam / (sp * (sp - 1) / 2)
