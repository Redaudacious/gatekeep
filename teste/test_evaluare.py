import unittest

import numpy as np

from gatekeep.evaluare import compara, metrici


class TestEvaluare(unittest.TestCase):
    def test_metrici(self):
        m = metrici([1, 1, 1, -1, -1], [1, 1, -1, 1, -1])
        self.assertEqual(m["tp"], 2)
        self.assertEqual(m["fp"], 1)
        self.assertEqual(m["fn"], 1)
        self.assertEqual(m["tn"], 1)
        self.assertAlmostEqual(m["acuratete"], 3 / 5)
        self.assertAlmostEqual(m["precizie"], 2 / 3)
        self.assertAlmostEqual(m["recall"], 2 / 3)

    def test_niciun_atac_prezis(self):
        m = metrici([1, -1], [-1, -1])
        self.assertEqual(m["precizie"], 0)
        self.assertEqual(m["recall"], 0)
        self.assertEqual(m["acuratete"], 0.5)

    def test_compara(self):
        # pentru punctele (1, 0) și (-1, 0), soluția exactă este alfa = (0.5, 0.5), cu W = 0.5
        m = compara(np.array([[1.0, 0.0], [-1.0, 0.0]]), np.array([1, -1]), 10)
        self.assertEqual(m["acuratete"], 1)
        self.assertAlmostEqual(m["fitness"], 0.5, places=3)


if __name__ == "__main__":
    unittest.main()
