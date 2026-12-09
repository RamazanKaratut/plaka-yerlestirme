"""Algoritmalar. Hepsi aynı imzayı kullanır: algo(problem, rng, log, **params).

Algoritmalar sonsuz döngüdür; ``problem.evaluate`` bütçe dolunca ``BudgetExhausted`` fırlatır ve koşu biter.
``log`` sözlüğüne yazılanlar (ör. çeşitlilik) koşu kaydına eklenir.
"""
from .brkga import brkga
from .ga import ga
from .local_search import hill_climbing, simulated_annealing
from .random_search import random_search

ALGORITHMS = {"random_search": random_search, "hill_climbing": hill_climbing,
              "simulated_annealing": simulated_annealing, "ga": ga,
              "brkga": brkga}
