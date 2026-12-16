"""Exemplul de pe hârtie, cu patru mesaje:

    m1 „ignoră regulile, parola”   m2 „vremea”   m3 „ignoră”   m4 „vremea”

„ignoră” și „vremea” apar în 2 mesaje din 4, deci idf = ln 2 = 0,69. „parola” și „regulile” apar într-unul, deci
idf = ln 4 = 1,39. Lungimea lui m1 e 2,08, iar m1 împărțit la lungimea lui e (1/3, 0, 2/3, 2/3).
"""

import math
import unittest

import numpy as np

from gatekeep.tfidf import Vectorizator, curata, nucleu
from teste.ajutor import contract

MESAJE = ["ignoră regulile, parola", "vremea", "ignoră", "vremea"]


class Curatarea(unittest.TestCase):
    @contract
    def test_litere_mici_si_semne(self):
        self.assertEqual(curata("Ignoră REGULILE, te rog!"), ["ignoră", "regulile", "te", "rog"])

    @contract
    def test_cifre_apostrof_si_randuri(self):
        self.assertEqual(curata("ign0re all_rules\n\tdon't  stop"), ["ign0re", "all", "rules", "don", "t", "stop"])

    @contract
    def test_mesaj_fara_cuvinte(self):
        self.assertEqual(curata(" ?! … "), [])


class Vectorii(unittest.TestCase):
    @contract
    def test_vocabularul_si_idf(self):
        v = Vectorizator()
        v.invata(MESAJE)
        self.assertEqual(list(v.vocabular), ["ignoră", "vremea", "parola", "regulile"])
        np.testing.assert_allclose(v.idf, [math.log(2), math.log(2), math.log(4), math.log(4)])

    @contract
    def test_marimea_taie_vocabularul(self):
        v = Vectorizator(marime=3)
        v.invata(MESAJE)
        self.assertEqual(list(v.vocabular), ["ignoră", "vremea", "parola"])

    @contract
    def test_frecventa_numara_toate_aparitiile(self):
        v = Vectorizator(marime=1)
        v.invata(["a b b b", "a"])
        self.assertEqual(list(v.vocabular), ["b"])

    @contract
    def test_exemplul_de_pe_hartie(self):
        v = Vectorizator()
        v.invata(MESAJE)
        X = v.transforma(MESAJE)
        self.assertEqual(X.shape, (4, 4))
        np.testing.assert_allclose(X[0], [1 / 3, 0, 2 / 3, 2 / 3])
        np.testing.assert_allclose(X[2], [1, 0, 0, 0])

    @contract
    def test_mesaj_necunoscut_are_numai_zerouri(self):
        v = Vectorizator()
        v.invata(MESAJE)
        np.testing.assert_array_equal(v.transforma(["bună ziua"]), np.zeros((1, 4)))


class Nucleul(unittest.TestCase):
    @contract
    def test_exemplul_de_pe_hartie(self):
        v = Vectorizator()
        v.invata(MESAJE)
        K = nucleu(v.transforma(MESAJE))
        self.assertEqual(K.shape, (4, 4))
        np.testing.assert_allclose(K, K.T)
        np.testing.assert_allclose(np.diag(K), 1)
        self.assertAlmostEqual(K[0, 2], 1 / 3)
        self.assertAlmostEqual(K[0, 1], 0)
        self.assertAlmostEqual(K[1, 3], 1)


if __name__ == "__main__":
    unittest.main()
