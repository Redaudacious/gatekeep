"""Textul transformat în numere. Partea lui David."""

import math
from collections import Counter

import numpy as np


def curata(text: str) -> list[str]:
    """Litere mici, apoi orice semn care nu e literă sau cifră devine spațiu, apoi împărțirea la spații."""
    litere = [c if c.isalnum() else " " for c in text.lower()]
    return "".join(litere).split()


class Vectorizator:
    """Vocabularul și ponderile lui. `invata` le umple, `transforma` le folosește."""

    def __init__(self, marime: int = 500):
        self.marime = marime
        self.vocabular: list[str] = []  # cele mai frecvente cuvinte, la egalitate în ordine alfabetică
        self.idf = np.zeros(0)  # ln(N / df) pentru fiecare cuvânt, în ordinea vocabularului

    def invata(self, texte: list[str]) -> None:
        """Alege vocabularul și calculează idf din mesajele de antrenare."""
        aparitii = Counter()
        mesaje_cu = Counter()
        for text in texte:
            cuvinte = curata(text)
            aparitii.update(cuvinte)
            mesaje_cu.update(set(cuvinte))

        ordonate = sorted(aparitii, key=lambda cuvant: (-aparitii[cuvant], cuvant))
        self.vocabular = ordonate[: self.marime]
        n = len(texte)
        self.idf = np.array([math.log(n / mesaje_cu[cuvant]) for cuvant in self.vocabular])

    def transforma(self, texte: list[str]) -> np.ndarray:
        """Întoarce X, cu un rând pe mesaj și o coloană pe cuvânt: tf * idf, apoi rândul împărțit la lungimea lui.

        Un mesaj fără cuvinte cunoscute are rândul plin de zerouri.
        """
        coloana = {cuvant: j for j, cuvant in enumerate(self.vocabular)}
        X = np.zeros((len(texte), len(self.vocabular)))
        for i, text in enumerate(texte):
            for cuvant in curata(text):
                if cuvant in coloana:
                    X[i, coloana[cuvant]] += 1

        X = X * self.idf
        lungimi = np.linalg.norm(X, axis=1, keepdims=True)
        # un rând nul ar da 0/0, deci îl împărțim la 1 și rămâne nul
        lungimi[lungimi == 0] = 1
        return X / lungimi


def nucleu(X: np.ndarray) -> np.ndarray:
    """Nucleul liniar: K[i][j] e produsul scalar dintre rândurile i și j."""
    raise NotImplementedError("David 3: nucleu")
