import unittest

import numpy as np

from gatekeep.evolutiv import Parametri, ajusteaza, fitness, puncte_2d, rezolva
from teste.ajutor import contract


class Punctele(unittest.TestCase):
    @contract
    def test_forma_si_clasele(self):
        X, y = puncte_2d(40, samanta=3)
        self.assertEqual((X.shape, y.shape), ((40, 2), (40,)))
        self.assertEqual((int((y == 1).sum()), int((y == -1).sum())), (20, 20))
        self.assertTrue((X[y == 1].mean(axis=0) > 1).all() and (X[y == -1].mean(axis=0) < -1).all())

    @contract
    def test_aceeasi_samanta_da_aceleasi_puncte(self):
        np.testing.assert_array_equal(puncte_2d(10, 1)[0], puncte_2d(10, 1)[0])


class Fitness(unittest.TestCase):
    @contract
    def test_exemplul_de_pe_hartie(self):
        y = np.array([1.0, -1.0])
        self.assertAlmostEqual(fitness(np.array([1.0, 1.0]), np.eye(2), y), 1)
        # Două mesaje identice din clase diferite: partea a doua a formulei se anulează.
        self.assertAlmostEqual(fitness(np.array([1.0, 1.0]), np.ones((2, 2)), y), 2)

    @contract
    def test_zero_peste_tot_da_zero(self):
        self.assertAlmostEqual(fitness(np.zeros(2), np.eye(2), np.array([1.0, -1.0])), 0)


class Ajustarea(unittest.TestCase):
    Y = np.array([1.0, 1.0, -1.0, -1.0])

    @contract
    def test_exemplul_de_pe_hartie(self):
        # După pasul 1: (0,5; 1; 0,2; 0). Sumele sunt 1,5 și 0,2, deci clasa +1 se înmulțește cu 0,2 / 1,5.
        a = ajusteaza(np.array([0.5, 2.0, 0.2, -1.0]), self.Y, 1.0)
        np.testing.assert_allclose(a, [0.5 * 0.2 / 1.5, 0.2 / 1.5, 0.2, 0])

    @contract
    def test_constrangerile_tin_pe_vectori_aleatorii(self):
        r = np.random.default_rng(0)
        for _ in range(100):
            y = np.where(r.random(30) < 0.4, 1.0, -1.0)
            C = r.uniform(0.1, 10)
            a = ajusteaza(r.normal(0, 2 * C, 30), y, C)
            self.assertTrue((a >= 0).all() and (a <= C + 1e-12).all())
            self.assertAlmostEqual(float(a @ y), 0)

    @contract
    def test_o_clasa_goala_da_zero(self):
        a = ajusteaza(np.array([0.5, 0.5, 0.0, 0.0]), self.Y, 1.0)
        np.testing.assert_array_equal(a, np.zeros(4))

    @contract
    def test_vectorul_primit_ramane_la_fel(self):
        a = np.array([0.5, 2.0, 0.2, -1.0])
        ajusteaza(a, self.Y, 1.0)
        np.testing.assert_array_equal(a, [0.5, 2.0, 0.2, -1.0])


class Bucla(unittest.TestCase):
    def ruleaza(self, la_generatie=None, **k):
        X, y = puncte_2d(40, samanta=1)
        K = X @ X.T
        p = Parametri(**{"generatii": 30, **k})
        return K, y, p, *rezolva(K, y, p, la_generatie)

    @contract
    def test_istoricul_creste_si_constrangerile_tin(self):
        for fel in ("resetare", "gaussiana"):
            K, y, p, alfa, istoric = self.ruleaza(fel_mutatie=fel)
            self.assertEqual(len(istoric), p.generatii + 1)
            self.assertTrue(all(b >= a - 1e-9 for a, b in zip(istoric, istoric[1:])), "fitness-ul a scăzut")
            self.assertGreater(istoric[-1], istoric[0])
            self.assertTrue((alfa >= 0).all() and (alfa <= p.C + 1e-12).all())
            self.assertAlmostEqual(float(alfa @ y), 0)
            self.assertAlmostEqual(fitness(alfa, K, y), istoric[-1])

    @contract
    def test_aceeasi_samanta_da_acelasi_rezultat(self):
        a, b = self.ruleaza(samanta=5), self.ruleaza(samanta=5)
        np.testing.assert_array_equal(a[3], b[3])
        self.assertFalse(np.array_equal(a[3], self.ruleaza(samanta=6)[3]))

    @contract
    def test_la_generatie_primeste_fiecare_pas(self):
        vazute = []
        *_, istoric = self.ruleaza(lambda numar, f: vazute.append((numar, f)))
        self.assertEqual([n for n, _ in vazute], list(range(1, 31)))
        self.assertEqual([f for _, f in vazute], list(istoric[1:]))

    @contract
    def test_granita_desparte_punctele(self):
        X, y = puncte_2d(40, samanta=1)
        alfa, _ = rezolva(X @ X.T, y, Parametri(generatii=100))
        w = (alfa * y) @ X
        s = alfa > 1e-6
        b = np.mean(y[s] - X[s] @ w)
        self.assertGreaterEqual(np.mean(np.where(X @ w + b >= 0, 1, -1) == y), 0.95)


if __name__ == "__main__":
    unittest.main()
