"""Operatörler: çocuklar geçerli permütasyon/dönme geni olmalı ve operatörün tanımına uymalı."""
from __future__ import annotations

import numpy as np
import pytest

from algos.operators import (_ox_child, _pmx_child, inversion_mutation, ox, pmx, rotation_mutation, swap_mutation,
                             uniform)

RNG = np.random.default_rng(11)


def _is_perm(x, n):
    return sorted(x.tolist()) == list(range(n))


@pytest.mark.parametrize("cx", [ox, pmx])
@pytest.mark.parametrize("n", [2, 3, 10, 57])
def test_crossover_returns_permutations(cx, n):
    for _ in range(200):
        p1, p2 = RNG.permutation(n), RNG.permutation(n)
        c1, c2 = cx(p1, p2, RNG)
        assert _is_perm(c1, n) and _is_perm(c2, n)


def test_ox_definition():
    p1 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8])
    p2 = np.array([8, 2, 6, 7, 1, 5, 4, 0, 3])
    c = _ox_child(p1, p2, 3, 5)                       # kesim [3, 5] -> p1'den 3 4 5
    assert c[3:6].tolist() == [3, 4, 5]
    # kalanlar p2'nin 6. konumundan başlayan dairesel sırasıyla (4 0 3 8 2 6 7 1 5 -> 0 8 2 6 7 1), 6. konumdan yazılır
    assert c.tolist() == [6, 7, 1, 3, 4, 5, 0, 8, 2]


def test_pmx_definition():
    p1 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8])
    p2 = np.array([8, 2, 6, 7, 1, 5, 4, 0, 3])
    c = _pmx_child(p1, p2, 3, 5)
    assert c[3:6].tolist() == [3, 4, 5]
    assert _is_perm(c, 9)
    # segment genleriyle çakışmayan p2 genleri yerinde kalır
    for k in list(range(3)) + list(range(6, 9)):
        if p2[k] not in (3, 4, 5):
            assert c[k] == p2[k]


def test_uniform_takes_each_gene_from_a_parent():
    r1, r2 = RNG.integers(0, 4, 100), RNG.integers(0, 4, 100)
    c1, c2 = uniform(r1, r2, RNG)
    assert np.all((c1 == r1) | (c1 == r2)) and np.all((c2 == r1) | (c2 == r2))
    assert np.array_equal(np.sort(np.stack([c1, c2]), axis=0), np.sort(np.stack([r1, r2]), axis=0))


@pytest.mark.parametrize("mut", [swap_mutation, inversion_mutation])
def test_mutations_keep_permutation(mut):
    for n in (2, 5, 80):
        for pm in (0.0, 1.0 / n, 0.5, 1.0):
            x = RNG.permutation(n)
            mut(x, pm, RNG)
            assert _is_perm(x, n)
    x = np.arange(30)
    mut(x, 0.0, RNG)
    assert np.array_equal(x, np.arange(30))


def test_rotation_mutation_changes_to_other_value():
    r = np.zeros(1000, np.int8)
    rotation_mutation(r, 1.0, 4, RNG)
    assert np.all((r >= 1) & (r <= 3))
    r2 = np.zeros(1000, np.int8)
    rotation_mutation(r2, 1.0, 2, RNG)
    assert np.all(r2 == 1)
