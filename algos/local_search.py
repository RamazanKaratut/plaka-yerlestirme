"""Tek çözümlü yöntemler: tepe tırmanma (HC) ve tavlama benzetimi (SA). İkisi aynı komşuluğu kullanır.

Komşuluk (tek hamle): p_rot olasılıkla rastgele bir parçanın dönme geni değişir; aksi halde permütasyona
``move`` hamlesi uygulanır:
  swap      : iki konum yer değiştirir
  insert    : bir parça çıkarılıp başka bir konuma sokulur (sıra kaydırma)
  inversion : iki konum arasındaki dilim ters çevrilir
  mixed     : her adımda bu üçünden biri eşit olasılıkla

HC: rastgele başlangıç; komşu eşit ya da daha iyiyse kabul (eşit kabul plato üzerinde yürümeyi sağlar).
SA: aynı başlangıç ve komşuluk; Metropolis kabulü, bütçeye bağlı geometrik soğutma
    T(t) = t0 · (t_end / t0)^(FEs / MaxFEs). MaxFEs tek durdurma ölçütü olduğundan soğutma çizelgesi ona göre kurulur.
Amaç ölçeği: plaka sayısındaki 1 fark f'de 1 birimdir; eşitlik bozucu terim farkları tipik olarak 1e-3–1e-1.
"""
from __future__ import annotations

import math

import numpy as np

from problem.problem import Chromosome, Problem

MOVES = ("swap", "insert", "inversion")


def _two_positions(n: int, rng: np.random.Generator) -> tuple[int, int]:
    i = int(rng.integers(n))
    j = int(rng.integers(n - 1))
    return i, j + (j >= i)


def neighbor(x: Chromosome, rng: np.random.Generator, n_rot: int, move: str = "mixed",
             p_rot: float = 0.2, problem=None, p_y: float = 0.2, p_g: float = 0.1) -> Chromosome:
    """E8'de (x.asg dolu) önce yazıcı geni hamlesi denenir: p_g renk grubunu taşı, p_y bir kalemin yazıcısını
    değiştir (``E8Problem.asg_komsu``); olmadıysa olağan hamle. E1–E9'da (asg yok) çekiliş dizisi değişmez."""
    y = x.copy()
    if y.asg is not None and problem is not None and problem.asg_komsu(y, rng, p_y, p_g):
        return y
    n = len(y.perm)
    if n_rot > 1 and (n < 2 or rng.random() < p_rot):
        i = int(rng.integers(n))
        y.rot[i] = (y.rot[i] + rng.integers(1, n_rot)) % n_rot
        return y
    if n < 2:
        return y
    m = MOVES[int(rng.integers(3))] if move == "mixed" else move
    i, j = _two_positions(n, rng)
    if m == "swap":
        y.perm[i], y.perm[j] = y.perm[j], y.perm[i]
    elif m == "insert":
        g = y.perm[i]
        if i < j:
            y.perm[i:j] = y.perm[i + 1:j + 1].copy()
        else:
            y.perm[j + 1:i + 1] = y.perm[j:i].copy()
        y.perm[j] = g
    elif m == "inversion":
        a, b = (i, j) if i < j else (j, i)
        y.perm[a:b + 1] = y.perm[a:b + 1][::-1].copy()
    else:
        raise ValueError(f"bilinmeyen hamle: {m}")
    return y


def hill_climbing(problem: Problem, rng: np.random.Generator, log: dict, move: str = "mixed",
                  p_rot: float = 0.2, p_y: float = 0.2, p_g: float = 0.1) -> None:
    log["kabul"] = 0
    log["iyilesme"] = 0
    x = problem.random_solution(rng)
    fx = problem.evaluate(x)
    while True:
        y = neighbor(x, rng, problem.n_rot, move, p_rot, problem, p_y, p_g)
        fy = problem.evaluate(y)
        if fy <= fx:
            log["kabul"] += 1
            log["iyilesme"] += fy < fx
            x, fx = y, fy


def simulated_annealing(problem: Problem, rng: np.random.Generator, log: dict, t0: float = 0.03,
                        t_end: float = 1e-4, move: str = "mixed", p_rot: float = 0.2, p_y: float = 0.2,
                        p_g: float = 0.1) -> None:
    if not 0 < t_end < t0:
        raise ValueError("0 < t_end < t0 olmalı")
    log["kabul"] = 0
    log["kotu_kabul"] = 0
    oran = math.log(t_end / t0)
    x = problem.random_solution(rng)
    fx = problem.evaluate(x)
    while True:
        T = t0 * math.exp(oran * problem.fes / problem.max_fes)
        y = neighbor(x, rng, problem.n_rot, move, p_rot, problem, p_y, p_g)
        fy = problem.evaluate(y)
        d = fy - fx
        if d <= 0 or rng.random() < math.exp(-d / T):
            log["kabul"] += 1
            log["kotu_kabul"] += d > 0
            x, fx = y, fy
