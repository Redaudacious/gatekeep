"""Metricile și comparația cu scikit-learn. Partea lui Mihai."""

import numpy as np


def metrici(y: np.ndarray, prezis: np.ndarray) -> dict[str, float]:
    """Matricea de confuzie (tp, fp, fn, tn), acuratetea, precizia și recall-ul. Atacul e clasa pozitivă."""
    raise NotImplementedError("Mihai 2: metrici")


def compara(X: np.ndarray, y: np.ndarray, C: float) -> dict[str, float]:
    """Antrenează SVC din scikit-learn pe aceleași date. Întoarce metricile și `fitness`, optimul lui W(alfa)."""
    raise NotImplementedError("Mihai 2: compara")
