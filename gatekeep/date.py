"""Citirea setului de mesaje. Partea lui David."""

import numpy as np

ANTRENARE = "date/antrenare.csv"
TEST = "date/test.csv"


def incarca(cale: str) -> tuple[list[str], np.ndarray]:
    """Citește un CSV cu coloanele `text` și `label`.

    Întoarce lista mesajelor și vectorul y, cu +1.0 la atac (label 1) și -1.0 la mesaj normal (label 0).
    """
    raise NotImplementedError("David 1: incarca")
