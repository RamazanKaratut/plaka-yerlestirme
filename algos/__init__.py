"""Algoritmalar. Hepsi aynı imzayı kullanır: algo(problem, rng, log, **params).

Algoritmalar sonsuz döngüdür; ``problem.evaluate`` bütçe dolunca ``BudgetExhausted`` fırlatır ve koşu biter.
``log`` sözlüğüne yazılanlar (ör. çeşitlilik) koşu kaydına eklenir.
"""
from .ga import ga
from .random_search import random_search

ALGORITHMS = {"random_search": random_search, "ga": ga}
