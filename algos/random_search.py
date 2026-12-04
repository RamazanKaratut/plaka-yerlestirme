"""Rastgele arama (taban): her FE'de bağımsız, düzgün dağılımlı bir kromozom değerlendirilir."""
from __future__ import annotations

import numpy as np

from problem.problem import Problem


def random_search(problem: Problem, rng: np.random.Generator, log: dict) -> None:
    while True:
        problem.evaluate(problem.random_solution(rng))
