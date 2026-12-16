"""Textul transformat în numere. Partea lui David."""

import numpy as np


def curata(text: str) -> list[str]:
    """Litere mici, apoi orice semn care nu e literă sau cifră devine spațiu, apoi împărțirea la spații."""
    raise NotImplementedError("David 2: curata")


class Vectorizator:
    """Vocabularul și ponderile lui. `invata` le umple, `transforma` le folosește."""

    def __init__(self, marime: int = 500):
        self.marime = marime
        self.vocabular: list[str] = []  # cele mai frecvente cuvinte, la egalitate în ordine alfabetică
        self.idf = np.zeros(0)  # ln(N / df) pentru fiecare cuvânt, în ordinea vocabularului

    def invata(self, texte: list[str]) -> None:
        """Alege vocabularul și calculează idf din mesajele de antrenare."""
        raise NotImplementedError("David 2: invata")

    def transforma(self, texte: list[str]) -> np.ndarray:
        """Întoarce X, cu un rând pe mesaj și o coloană pe cuvânt: tf * idf, apoi rândul împărțit la lungimea lui.

        Un mesaj fără cuvinte cunoscute are rândul plin de zerouri.
        """
        raise NotImplementedError("David 2: transforma")


def nucleu(X: np.ndarray) -> np.ndarray:
    """Nucleul liniar: K[i][j] e produsul scalar dintre rândurile i și j."""
    raise NotImplementedError("David 3: nucleu")
