"""Problema duală a SVM, rezolvată cu un algoritm evolutiv. Partea lui Cosmin."""

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


@dataclass
class Parametri:
    """Valorile de pornire sunt recomandările din cursul 4, pagina 85."""

    populatie: int = 50
    generatii: int = 100
    incrucisare: float = 0.9  # probabilitatea pentru o pereche de părinți
    mutatie: float = 0.1  # probabilitatea pentru o genă
    fel_mutatie: str = "resetare"  # sau "gaussiana", cu deviația 0,1 * C
    C: float = 1.0
    samanta: int = 0


def puncte_2d(n: int = 60, samanta: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Puncte de probă: jumătate în jurul lui (2, 2), cu y = +1, și jumătate în jurul lui (-2, -2), cu y = -1."""
    rng = np.random.default_rng(samanta)
    jumatate = n // 2
    rest = n - jumatate
    X_plus = rng.normal(loc=(2, 2), scale=0.5, size=(jumatate, 2))
    X_minus = rng.normal(loc=(-2, -2), scale=0.5, size=(rest, 2))
    X = np.vstack([X_plus, X_minus])
    y = np.concatenate([np.ones(jumatate), -np.ones(rest)])
    return X, y


def fitness(alfa: np.ndarray, K: np.ndarray, y: np.ndarray) -> float:
    """Funcția duală W(alfa) din cursul 12, pagina 27. Algoritmul o maximizează."""
    ay = alfa * y
    return float(np.sum(alfa) - 0.5 * ay @ K @ ay)


def ajusteaza(alfa: np.ndarray, y: np.ndarray, C: float) -> np.ndarray:
    """Întoarce un vector nou, cu 0 <= alfa <= C și suma alfa * y egală cu 0."""
    a = np.clip(np.asarray(alfa, dtype=float), 0.0, C)
    suma_plus = float(np.sum(a[y > 0]))
    suma_minus = float(np.sum(a[y < 0]))
    if suma_plus == 0 or suma_minus == 0:
        return np.zeros_like(a)
    if suma_plus > suma_minus:
        a[y > 0] *= suma_minus / suma_plus
    else:
        a[y < 0] *= suma_plus / suma_minus
    return a


def rezolva(
    K: np.ndarray,
    y: np.ndarray,
    parametri: Parametri,
    la_generatie: Callable[[int, float], None] | None = None,
) -> tuple[np.ndarray, list[float]]:
    """Rulează algoritmul evolutiv. Întoarce cel mai bun alfa și istoricul fitness-ului.

    Istoricul are `generatii + 1` valori: cel mai bun individ de la început și de după fiecare generație.
    `la_generatie(numar, fitness)` se cheamă după fiecare generație, cu numărul pornind de la 1.
    """
    raise NotImplementedError("Cosmin 3: rezolva")
