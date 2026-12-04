"""Genetik operatörler.

Permütasyon çaprazlama: OX (order crossover, Davis 1985) ve PMX (partially mapped, Goldberg & Lingle 1985).
Dönme geni: tek biçimli (uniform) çaprazlama. Dönme genleri parça indeksine bağlıdır (sıraya değil), bu yüzden
permütasyon nasıl karışırsa karışsın her parça kendi dönme genini taşır.
Mutasyon: gen başına pm olasılıkla swap ya da ters çevirme (inversion); dönme geninde farklı bir değere geçiş.
"""
from __future__ import annotations

import numpy as np


def _cut_points(n: int, rng: np.random.Generator) -> tuple[int, int]:
    i, j = rng.choice(n, size=2, replace=False)
    return (int(i), int(j)) if i < j else (int(j), int(i))


def _ox_child(p1: np.ndarray, p2: np.ndarray, i: int, j: int) -> np.ndarray:
    n = len(p1)
    child = np.empty_like(p1)
    child[i:j + 1] = p1[i:j + 1]
    used = np.zeros(n, bool)
    used[p1[i:j + 1]] = True
    order = np.roll(p2, -(j + 1))                 # p2, j+1'den başlayarak (dairesel)
    fill = order[~used[order]]
    positions = np.roll(np.arange(n), -(j + 1))
    positions = positions[(positions < i) | (positions > j)]
    child[positions] = fill
    return child


def ox(p1: np.ndarray, p2: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    i, j = _cut_points(len(p1), rng)
    return _ox_child(p1, p2, i, j), _ox_child(p2, p1, i, j)


def _pmx_child(p1: np.ndarray, p2: np.ndarray, i: int, j: int) -> np.ndarray:
    n = len(p1)
    child = p2.copy()
    child[i:j + 1] = p1[i:j + 1]
    pos1 = np.empty(n, np.int64)
    pos1[p1] = np.arange(n)
    in_seg = np.zeros(n, bool)
    in_seg[p1[i:j + 1]] = True
    for k in list(range(0, i)) + list(range(j + 1, n)):
        g = p2[k]
        while in_seg[g]:
            g = p2[pos1[g]]
        child[k] = g
    return child


def pmx(p1: np.ndarray, p2: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    i, j = _cut_points(len(p1), rng)
    return _pmx_child(p1, p2, i, j), _pmx_child(p2, p1, i, j)


def uniform(r1: np.ndarray, r2: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    mask = rng.random(len(r1)) < 0.5
    return np.where(mask, r1, r2), np.where(mask, r2, r1)


def swap_mutation(perm: np.ndarray, pm: float, rng: np.random.Generator) -> None:
    n = len(perm)
    for i in np.flatnonzero(rng.random(n) < pm):
        j = int(rng.integers(n - 1))
        j += j >= i
        perm[i], perm[j] = perm[j], perm[i]


def inversion_mutation(perm: np.ndarray, pm: float, rng: np.random.Generator) -> None:
    n = len(perm)
    for i in np.flatnonzero(rng.random(n) < pm):
        j = int(rng.integers(n - 1))
        j += j >= i
        a, b = (i, j) if i < j else (j, i)
        perm[a:b + 1] = perm[a:b + 1][::-1].copy()


def rotation_mutation(rot: np.ndarray, pm: float, n_rot: int, rng: np.random.Generator) -> None:
    idx = np.flatnonzero(rng.random(len(rot)) < pm)
    if idx.size and n_rot > 1:
        rot[idx] = (rot[idx] + rng.integers(1, n_rot, idx.size)) % n_rot


CROSSOVERS = {"ox": ox, "pmx": pmx}
MUTATIONS = {"swap": swap_mutation, "inversion": inversion_mutation}
