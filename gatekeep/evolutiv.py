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


def selecteaza(populatie: list[np.ndarray], valori: list[float], rng: np.random.Generator) -> np.ndarray:
    """Selecția prin competiție: trage doi indivizi diferiți și îl întoarce pe cel cu fitness-ul mai mare."""
    i, j = rng.choice(len(populatie), size=2, replace=False)
    if valori[i] >= valori[j]:
        return populatie[i].copy()
    return populatie[j].copy()


def incruciseaza(parinte1: np.ndarray, parinte2: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Încrucișarea aritmetică: un singur coeficient a, luat uniform între 0 și 1, pentru tot cromozomul."""
    a = rng.random()
    return a * parinte1 + (1.0 - a) * parinte2


def muta_prin_resetare(copil: np.ndarray, C: float, probabilitate: float, rng: np.random.Generator) -> np.ndarray:
    """Mutația prin resetare: fiecare genă se înlocuiește, cu probabilitatea dată, cu o valoare uniformă în [0, C]."""
    mutat = copil.copy()
    atinse = rng.random(mutat.shape) < probabilitate
    mutat[atinse] = rng.uniform(0.0, C, size=int(atinse.sum()))
    return mutat


def muta_gaussian(copil: np.ndarray, C: float, probabilitate: float, rng: np.random.Generator) -> np.ndarray:
    """Mutația gaussiană: fiecare genă primește, cu probabilitatea dată, un zgomot normal cu deviația 0,1 * C."""
    mutat = copil.copy()
    atinse = rng.random(mutat.shape) < probabilitate
    mutat[atinse] += rng.normal(0.0, 0.1 * C, size=int(atinse.sum()))
    return mutat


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
    rng = np.random.default_rng(parametri.samanta)
    numar_gene = len(y)

    populatie = []
    for _ in range(parametri.populatie):
        alfa = rng.uniform(0.0, parametri.C, numar_gene)
        populatie.append(ajusteaza(alfa, y, parametri.C))
    valori = [fitness(alfa, K, y) for alfa in populatie]

    def cel_mai_bun(populatie, valori):
        loc = int(np.argmax(valori))
        return populatie[loc], valori[loc]

    alfa_bun, valoare_buna = cel_mai_bun(populatie, valori)
    istoric = [valoare_buna]

    for numar in range(1, parametri.generatii + 1):
        alfa_bun, valoare_buna = cel_mai_bun(populatie, valori)
        noua = [alfa_bun.copy()]  # elitism: cel mai bun individ trece neschimbat
        valori_noi = [valoare_buna]

        while len(noua) < parametri.populatie:
            parinte1 = selecteaza(populatie, valori, rng)
            parinte2 = selecteaza(populatie, valori, rng)
            if rng.random() < parametri.incrucisare:
                copil = incruciseaza(parinte1, parinte2, rng)
            else:
                copil = parinte1
            if parametri.fel_mutatie == "gaussiana":
                copil = muta_gaussian(copil, parametri.C, parametri.mutatie, rng)
            else:
                copil = muta_prin_resetare(copil, parametri.C, parametri.mutatie, rng)
            copil = ajusteaza(copil, y, parametri.C)
            noua.append(copil)
            valori_noi.append(fitness(copil, K, y))

        populatie, valori = noua, valori_noi
        alfa_bun, valoare_buna = cel_mai_bun(populatie, valori)
        istoric.append(valoare_buna)
        if la_generatie is not None:
            la_generatie(numar, valoare_buna)

    return alfa_bun, istoric
