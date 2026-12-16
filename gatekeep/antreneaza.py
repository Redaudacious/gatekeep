"""Drumul întreg, de la CSV la model.json. Partea lui Mihai."""

from collections.abc import Callable
from dataclasses import dataclass

from gatekeep.evolutiv import Parametri
from gatekeep.model import Model


@dataclass
class Rezultat:
    model: Model
    istoric: list[float]
    antrenare: dict[str, float]  # metricile pe mesajele de antrenare
    test: dict[str, float]  # metricile pe mesajele de test
    secunde: float


def antreneaza(parametri: Parametri, la_generatie: Callable[[int, float], None] | None = None) -> Rezultat:
    raise NotImplementedError("Mihai 4: antreneaza")
