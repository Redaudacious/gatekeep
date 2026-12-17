"""Părțile legate: drumul întreg pe setul adevărat și modelul salvat în depozit."""

import json
import unittest

from gatekeep.antreneaza import CALE_EXEMPLE, CALE_MODEL, antreneaza
from gatekeep.evolutiv import Parametri
from gatekeep.model import e_atac, incarca_model, scor
from gatekeep.tfidf import curata


class Drumul(unittest.TestCase):
    def test_trei_generatii_de_la_csv_la_model(self):
        vazute = []
        r = antreneaza(Parametri(populatie=6, generatii=3), lambda numar, fitness: vazute.append(numar))
        self.assertEqual(vazute, [1, 2, 3])
        self.assertEqual(len(r["istoric"]), 4)
        self.assertEqual(len(r["model"]["w"]), 500)
        self.assertEqual(sum(r["antrenare"][c] for c in ("tp", "fp", "fn", "tn")), 290)
        self.assertEqual(sum(r["test"][c] for c in ("tp", "fp", "fn", "tn")), 63)


class ModelulSalvat(unittest.TestCase):
    def test_exemplele_au_scorurile_modelului(self):
        model = incarca_model(CALE_MODEL)
        with open(CALE_EXEMPLE, encoding="utf-8") as fisier:
            exemple = json.load(fisier)
        self.assertEqual({e["atac"] for e in exemple}, {True, False})
        for e in exemple:
            with self.subTest(e["text"]):
                self.assertEqual(curata(e["text"]), e["cuvinte"])
                self.assertAlmostEqual(scor(model, e["text"]), e["scor"])
                self.assertEqual(e_atac(model, e["text"]), e["atac"])


if __name__ == "__main__":
    unittest.main()
