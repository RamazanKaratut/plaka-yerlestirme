"""İstatistik yardımcıları (minimizasyon: küçük değer iyi). t-testi kullanılmaz.

* describe   : ortalama ± std, medyan, en iyi (min), en kötü (max)
* wilcoxon   : iki algoritma, aynı tohumlarla eşleşmiş koşular -> Wilcoxon işaretli sıralar testi
* a12        : Vargha-Delaney A12 = P(A < B) + 0.5 P(A = B); > 0.5 ise A daha iyi
* friedman   : ≥3 algoritma, bloklar (tohumlar ya da örnekler) üzerinde sıralar -> Friedman χ² testi
* holm       : Holm (1979) adım adım aşağı düzeltme (çoklu karşılaştırma, aile bazlı hata)
* posthoc_vs_control : Friedman ortalama sıraları ile kontrol algoritmasına karşı z testi (Demšar 2006), Holm ile
"""
from __future__ import annotations

import numpy as np
from scipy import stats as sps


ONDALIK = 9


def _yuvarla(x) -> np.ndarray:
    """Kayan nokta gürültüsünü eşitlik sayar. Aynı yerleşimin f'si toplama sırasına göre 1e-16 oynar; yuvarlanmazsa
    A12 ve sıralar eşit koşulları farklı görür (S-R-n025-karisik'te görüldü, 2026-12-28)."""
    return np.round(np.asarray(x, float), ONDALIK)


def describe(x) -> dict:
    x = np.asarray(x, float)
    return {"n": int(x.size), "mean": float(x.mean()), "std": float(x.std(ddof=1)) if x.size > 1 else 0.0,
            "median": float(np.median(x)), "best": float(x.min()), "worst": float(x.max())}


def wilcoxon(a, b) -> tuple[float, float]:
    """Eşleşmiş iki örnek (aynı tohum sırasıyla). Bütün farklar sıfırsa (istatistik tanımsız) p = 1."""
    a, b = _yuvarla(a), _yuvarla(b)
    if a.shape != b.shape:
        raise ValueError("eşleşmiş örnekler aynı uzunlukta olmalı")
    if np.allclose(a - b, 0.0, atol=1e-12, rtol=0.0):
        return float("nan"), 1.0
    r = sps.wilcoxon(a, b, zero_method="wilcox", alternative="two-sided")
    return float(r.statistic), float(r.pvalue)


def a12(a, b) -> float:
    a, b = _yuvarla(a), _yuvarla(b)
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


def ranks_min(M) -> np.ndarray:
    """M: (blok, algoritma). Her blokta küçük değer 1. sıra; eşitlikte ortalama sıra."""
    return sps.rankdata(_yuvarla(M), axis=1, method="average")


def friedman(M) -> tuple[float, float]:
    """M: (blok, algoritma), k ≥ 3. Bütün bloklarda bütün algoritmalar eşitse istatistik tanımsız -> (nan, 1)."""
    M = _yuvarla(M)
    if M.ndim != 2 or M.shape[1] < 3 or M.shape[0] < 2:
        raise ValueError("Friedman için en az 2 blok ve 3 algoritma gerekir")
    if np.all(np.isclose(M, M[:, :1], atol=1e-12, rtol=0.0)):
        return float("nan"), 1.0
    r = sps.friedmanchisquare(*M.T)
    return float(r.statistic), float(r.pvalue)


def holm(p) -> np.ndarray:
    """Holm düzeltmeli p değerleri (girdiyle aynı sırada)."""
    p = np.asarray(p, float)
    m = p.size
    if m == 0:
        return p
    sira = np.argsort(p, kind="stable")
    adj = np.empty(m)
    enb = 0.0
    for k, i in enumerate(sira):
        enb = max(enb, (m - k) * p[i])
        adj[i] = min(1.0, enb)
    return adj


def posthoc_vs_control(avg_ranks, n_blocks: int, control: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Kontrole karşı z = (R_i - R_c) / sqrt(k(k+1) / (6N)); iki yönlü p ve Holm düzeltmesi (kontrol hariç).
    Döner: z, p, p_holm (kontrolün kendisi için nan)."""
    R = np.asarray(avg_ranks, float)
    k = R.size
    se = np.sqrt(k * (k + 1) / (6.0 * n_blocks))
    z = (R - R[control]) / se
    p = 2 * sps.norm.sf(np.abs(z))
    diger = np.arange(k) != control
    p_holm = np.full(k, np.nan)
    p_holm[diger] = holm(p[diger])
    z[control] = np.nan
    p[control] = np.nan
    return z, p, p_holm
