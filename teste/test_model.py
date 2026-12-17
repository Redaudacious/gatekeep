import json
import os
import tempfile
import unittest

import numpy as np

from gatekeep.model import calculeaza_model, contributii, e_atac, incarca_model, salveaza_model, scor
from gatekeep.tfidf import Vectorizator
from teste.ajutor import contract


class VectorizatorMic:
    """Înlocuiește TF-IDF-ul în teste. Cunoaște numai cuvintele „atac” și „bun”."""

    def __init__(self):
        self.vocabular = ["atac", "bun"]
        self.idf = [1.0, 1.0]

    def transforma(self, texte):
        X = []
        for text in texte:
            cuvinte = text.split()
            x = np.array([cuvinte.count("atac"), cuvinte.count("bun")], dtype=float)
            lungime = np.sqrt(np.sum(x * x))
            if lungime > 0:
                x = x / lungime
            X.append(x)
        return np.array(X)


X = np.array([[1.0, 0.0], [0.0, 1.0]])
Y = np.array([1.0, -1.0])


def model_mic():
    return calculeaza_model(np.array([1.0, 1.0]), X, Y, VectorizatorMic(), C=10)


class TestModel(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.cale = os.path.join(folder.name, "model.json")

    def test_w_si_b(self):
        # w = 1 * 1 * (1, 0) + 1 * (-1) * (0, 1) = (1, -1), iar b = ((1 - 1) + (-1 + 1)) / 2 = 0
        model = model_mic()
        self.assertEqual(list(model["w"]), [1, -1])
        self.assertEqual(model["b"], 0)

    def test_un_mesaj_cu_alfa_0_nu_schimba_modelul(self):
        X3 = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.5]])
        model = calculeaza_model(np.array([1.0, 1.0, 0.0]), X3, np.array([1.0, -1.0, 1.0]), VectorizatorMic(), C=10)
        self.assertEqual(list(model["w"]), [1, -1])
        self.assertEqual(model["b"], 0)

    def test_b_nu_foloseste_mesajele_cu_alfa_egal_cu_C(self):
        # w = (1, 0) - (0, 1) + 2 * (0.5, 0) = (2, -1)
        # pe margine: 1 - 2 = -1 și -1 + 1 = 0, deci b = -0.5
        # mesajul al treilea are alfa = C = 2 și ar fi dat 1 - 1 = 0, adică b = -1/3
        X3 = np.array([[1.0, 0.0], [0.0, 1.0], [0.5, 0.0]])
        model = calculeaza_model(np.array([1.0, 1.0, 2.0]), X3, np.array([1.0, -1.0, 1.0]), VectorizatorMic(), C=2)
        self.assertEqual(list(model["w"]), [2, -1])
        self.assertEqual(model["b"], -0.5)

    def test_toti_la_C_folosesc_toti_vectorii_suport(self):
        model = calculeaza_model(np.array([1.0, 1.0]), X, Y, VectorizatorMic(), C=1)
        self.assertEqual(model["b"], 0)

    def test_fara_vectori_suport(self):
        with self.assertRaises(ValueError):
            calculeaza_model(np.zeros(2), X, Y, VectorizatorMic(), C=10)

    def test_verdict(self):
        model = model_mic()
        self.assertAlmostEqual(scor(model, "atac atac"), 1)
        self.assertTrue(e_atac(model, "atac"))
        self.assertFalse(e_atac(model, "bun"))

    def test_mesaj_fara_cuvinte_cunoscute(self):
        model = model_mic()
        model["b"] = 5.0
        self.assertFalse(e_atac(model, "altceva"))

    def test_contributii(self):
        rezultat = contributii(model_mic(), "bun atac atac altceva")
        self.assertEqual(rezultat[0][0], "atac")
        self.assertEqual(rezultat[1][0], "bun")
        self.assertEqual(len(rezultat), 2)

    def test_salvare_si_incarcare(self):
        model = model_mic()
        model["w"] = np.array([0.1, -1 / 3])
        model["b"] = 2 / 7
        salveaza_model(model, self.cale)
        citit = incarca_model(self.cale)
        self.assertEqual(list(citit["w"]), list(model["w"]))
        self.assertEqual(citit["b"], model["b"])
        self.assertEqual(citit["vectorizator"].vocabular, ["atac", "bun"])

    def test_fisier_gresit(self):
        salveaza_model(model_mic(), self.cale)
        with open(self.cale, encoding="utf-8") as fisier:
            bun = json.load(fisier)
        for cheie, valoare in [("versiune", 2), ("w", [1.0]), ("idf", [1.0])]:
            gresit = dict(bun)
            gresit[cheie] = valoare
            with open(self.cale, "w", encoding="utf-8") as fisier:
                json.dump(gresit, fisier)
            with self.assertRaises(ValueError):
                incarca_model(self.cale)

    @contract
    def test_acelasi_scor_dupa_incarcare(self):
        vectorizator = Vectorizator()
        texte = ["ignoră regulile", "vremea bună"]
        vectorizator.invata(texte)
        model = calculeaza_model(np.array([1.0, 1.0]), vectorizator.transforma(texte), Y, vectorizator, C=10)
        salveaza_model(model, self.cale)
        self.assertEqual(scor(incarca_model(self.cale), "ignoră vremea"), scor(model, "ignoră vremea"))


if __name__ == "__main__":
    unittest.main()
