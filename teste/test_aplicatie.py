import unittest

from teste.test_model import model_mic

# Fără pachetul python3-tk, numai testele ferestrei sunt sărite, nu toată suita.
try:
    import tkinter as tk

    from gatekeep.aplicatie import Fereastra
except ImportError:
    tk = None

METRICI = {"tp": 2, "fp": 1, "fn": 1, "tn": 6, "acuratete": 0.8, "precizie": 2 / 3, "recall": 2 / 3}


def antrenare_falsa(parametri, la_generatie):
    istoric = [0.0]
    for i in range(1, parametri.generatii + 1):
        la_generatie(i, float(i))
        istoric.append(float(i))
    return {"model": model_mic(), "istoric": istoric, "antrenare": METRICI, "test": METRICI, "secunde": 0.1}


def antrenare_stricata(parametri, la_generatie):
    raise FileNotFoundError("lipsește date/antrenare.csv")


def antrenare_cu_fereastra_inchisa(radacina, generatii):
    """Omul închide fereastra după prima generație. Antrenarea continuă până la capăt."""

    def antrenare(parametri, la_generatie):
        la_generatie(1, 1.0)
        radacina.destroy()
        for i in range(2, generatii + 1):
            la_generatie(i, float(i))
        return {"model": model_mic(), "istoric": [1.0], "antrenare": METRICI, "test": METRICI, "secunde": 0.1}

    return antrenare


class TestAplicatie(unittest.TestCase):
    def setUp(self):
        if tk is None:
            self.skipTest("lipsește tkinter")
        try:
            self.radacina = tk.Tk()
        except tk.TclError:
            self.skipTest("nu există ecran")
        self.radacina.withdraw()
        self.addCleanup(self.inchide)

    def inchide(self):
        try:
            self.radacina.destroy()
        except tk.TclError:
            pass  # testul a închis-o deja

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

    def test_fereastra_inchisa_in_timpul_antrenarii(self):
        # 3 generații: eroarea apare la scrierea rezultatelor. 7 generații: la desenul de la generația 5.
        for generatii in (3, 7):
            radacina = tk.Tk()
            radacina.withdraw()
            f = Fereastra(radacina, antrenare_cu_fereastra_inchisa(radacina, generatii))
            f.porneste()  # nu trebuie să dea nicio eroare


if __name__ == "__main__":
    unittest.main()
