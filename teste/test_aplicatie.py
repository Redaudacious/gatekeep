import tkinter as tk
import unittest

from gatekeep.aplicatie import Fereastra
from teste.test_model import model_mic

METRICI = {"tp": 2, "fp": 1, "fn": 1, "tn": 6, "acuratete": 0.8, "precizie": 2 / 3, "recall": 2 / 3}


def antrenare_falsa(parametri, la_generatie):
    istoric = [0.0]
    for i in range(1, parametri.generatii + 1):
        la_generatie(i, float(i))
        istoric.append(float(i))
    return {"model": model_mic(), "istoric": istoric, "antrenare": METRICI, "test": METRICI, "secunde": 0.1}


def antrenare_stricata(parametri, la_generatie):
    raise FileNotFoundError("lipsește date/antrenare.csv")


class TestAplicatie(unittest.TestCase):
    def setUp(self):
        try:
            self.radacina = tk.Tk()
        except tk.TclError:
            self.skipTest("nu există ecran")
        self.radacina.withdraw()
        self.addCleanup(self.radacina.destroy)

    def scrie(self, camp, text):
        camp.delete(0, "end")
        camp.insert(0, text)

    def test_antrenare_si_verificare(self):
        f = Fereastra(self.radacina, antrenare_falsa)
        self.scrie(f.nr_generatii, "7")
        f.porneste()
        self.assertEqual(f.valori, [1, 2, 3, 4, 5, 6, 7])
        self.assertIn("80.0%", f.rezultate.cget("text"))
        self.assertEqual(f.buton_antreneaza.cget("state"), "normal")
        f.mesaj.insert("1.0", "atac atac")
        f.verifica()
        self.assertIn("ATAC", f.verdict.cget("text"))
        self.assertIn("atac (+1.00)", f.verdict.cget("text"))

    def test_eroare_la_antrenare(self):
        f = Fereastra(self.radacina, antrenare_stricata)
        f.porneste()
        self.assertIn("date/antrenare.csv", f.rezultate.cget("text"))
        self.assertEqual(f.buton_antreneaza.cget("state"), "normal")

    def test_parametri_gresiti(self):
        f = Fereastra(self.radacina, antrenare_falsa)
        for camp, gresit, bun in [
            (f.nr_generatii, "multe", "100"),
            (f.mutatie, "2", "0.1"),
            (f.populatie, "1", "50"),
            (f.C, "0", "1.0"),
        ]:
            self.scrie(camp, gresit)
            f.porneste()
            self.assertEqual(f.valori, [], "antrenarea nu trebuia să pornească")
            self.scrie(camp, bun)


if __name__ == "__main__":
    unittest.main()
