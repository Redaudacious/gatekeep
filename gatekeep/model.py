"""Granița, verdictul și fișierul modelului. Partea lui Mihai."""

import numpy as np

from gatekeep.tfidf import Vectorizator


class Model:
    @classmethod
    def din_alfa(cls, alfa: np.ndarray, X: np.ndarray, y: np.ndarray, vectorizator: Vectorizator) -> "Model":
        """Calculează w și b din multiplicatori."""
        raise NotImplementedError("Mihai 1: din_alfa")

    def scor(self, text: str) -> float:
        """w * x + b pentru un mesaj."""
        raise NotImplementedError("Mihai 1: scor")

    def e_atac(self, text: str) -> bool:
        """Adevărat la scor >= 0. Un mesaj fără cuvinte cunoscute e normal."""
        raise NotImplementedError("Mihai 1: e_atac")

    def salveaza(self, cale: str) -> None:
        """Scrie model.json."""
        raise NotImplementedError("Mihai 1: salveaza")

    @classmethod
    def incarca(cls, cale: str) -> "Model":
        """Citește model.json."""
        raise NotImplementedError("Mihai 1: incarca")
