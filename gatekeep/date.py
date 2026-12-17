"""Citirea setului de mesaje. Partea lui David."""

import csv

import numpy as np

ANTRENARE = "date/antrenare.csv"
TEST = "date/test.csv"


def incarca(cale: str) -> tuple[list[str], np.ndarray]:
    """Citește un CSV cu coloanele `text` și `label`.

    Întoarce lista mesajelor și vectorul y, cu +1.0 la atac (label 1) și -1.0 la mesaj normal (label 0).
    """
    texte = []
    etichete = []
    with open(cale, encoding="utf-8", newline="") as f:
        for rand in csv.DictReader(f):
            texte.append(rand["text"])
            etichete.append(1.0 if int(rand["label"]) == 1 else -1.0)
    return texte, np.array(etichete)
