"""İstatistik yardımcıları (minimizasyon: küçük değer iyi). t-testi kullanılmaz.

* describe   : ortalama ± std, medyan, en iyi (min), en kötü (max)
* wilcoxon   : iki algoritma, aynı tohumlarla eşleşmiş koşular -> Wilcoxon işaretli sıralar testi
* a12        : Vargha-Delaney A12 = P(A < B) + 0.5 P(A = B); > 0.5 ise A daha iyi
"""
from __future__ import annotations

import numpy as np
from scipy import stats as sps


def describe(x) -> dict:
    x = np.asarray(x, float)
    return {"n": int(x.size), "mean": float(x.mean()), "std": float(x.std(ddof=1)) if x.size > 1 else 0.0,
            "median": float(np.median(x)), "best": float(x.min()), "worst": float(x.max())}


def wilcoxon(a, b) -> tuple[float, float]:
    """Eşleşmiş iki örnek (aynı tohum sırasıyla). Bütün farklar sıfırsa (istatistik tanımsız) p = 1."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.shape != b.shape:
        raise ValueError("eşleşmiş örnekler aynı uzunlukta olmalı")
    if np.allclose(a - b, 0.0, atol=1e-12, rtol=0.0):
        return float("nan"), 1.0
    r = sps.wilcoxon(a, b, zero_method="wilcox", alternative="two-sided")
    return float(r.statistic), float(r.pvalue)


def a12(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    kucuk = (a[:, None] < b[None, :]).sum()
    esit = (a[:, None] == b[None, :]).sum()
    return float((kucuk + 0.5 * esit) / (a.size * b.size))


def a12_magnitude(v: float) -> str:
    """Vargha & Delaney (2000) eşikleri, |A12 - 0.5| üzerinden simetrik."""
    d = abs(v - 0.5)
    if d < 0.06:
        return "ihmal edilebilir"
    if d < 0.14:
        return "küçük"
    if d < 0.21:
        return "orta"
    return "büyük"
