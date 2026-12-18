"""Fereastra programului. Partea lui Mihai."""

import os
import tkinter as tk
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from gatekeep.antreneaza import antreneaza
from gatekeep.evolutiv import Parametri
from gatekeep.model import contributii, e_atac, incarca_model, scor

FISIER_MODEL = "model.json"


def text_metrici(nume, m):
    """Scrie metricile pe un rând, cu procente."""
    return (
        f"{nume}: acuratețe {m['acuratete'] * 100:.1f}%, precizie {m['precizie'] * 100:.1f}%, "
        f"recall {m['recall'] * 100:.1f}% (atacuri găsite {m['tp']}, scăpate {m['fn']}, alarme false {m['fp']})"
    )


class Fereastra:
    def __init__(self, radacina, functie_antrenare):
        self.radacina = radacina
        self.functie_antrenare = functie_antrenare
        self.model = None
        self.generatii = []
        self.valori = []
        radacina.title("Gatekeep")

        # parametrii, în stânga
        self.stanga = tk.Frame(radacina, padx=12, pady=12)
        self.stanga.grid(row=0, column=0, sticky="n")
        implicit = Parametri()
        self.populatie = self.adauga_camp(0, "Populația", implicit.populatie)
        self.nr_generatii = self.adauga_camp(1, "Generațiile", implicit.generatii)
        self.incrucisare = self.adauga_camp(2, "Încrucișarea (0–1)", implicit.incrucisare)
        self.mutatie = self.adauga_camp(3, "Mutația pe genă (0–1)", implicit.mutatie)
        self.C = self.adauga_camp(4, "C", implicit.C)
        self.samanta = self.adauga_camp(5, "Sămânța", implicit.samanta)
        tk.Label(self.stanga, text="Felul mutației").grid(row=6, column=0, sticky="w")
        self.fel_mutatie = ttk.Combobox(self.stanga, values=["resetare", "gaussiana"], state="readonly", width=12)
        self.fel_mutatie.set(implicit.fel_mutatie)
        self.fel_mutatie.grid(row=6, column=1)
        self.buton_antreneaza = tk.Button(self.stanga, text="Antrenează", command=self.porneste)
        self.buton_antreneaza.grid(row=7, column=0, columnspan=2, sticky="ew", pady=10)

        # graficul, în dreapta
        figura = Figure(figsize=(6, 3.2), layout="constrained")
        self.grafic = figura.add_subplot()
        self.panza = FigureCanvasTkAgg(figura, master=radacina)
        self.panza.get_tk_widget().grid(row=0, column=1)
        self.deseneaza()

        # rezultatele și verificarea unui mesaj, jos
        jos = tk.Frame(radacina, padx=12, pady=12)
        jos.grid(row=1, column=0, columnspan=2, sticky="ew")
        self.rezultate = tk.Label(jos, text="Antrenează un model ca să vezi cifrele.", justify="left", wraplength=800)
        self.rezultate.pack(anchor="w")
        tk.Label(jos, text="Mesajul de verificat:").pack(anchor="w")
        self.mesaj = tk.Text(jos, height=4, wrap="word")
        self.mesaj.pack(fill="x")
        self.buton_verifica = tk.Button(jos, text="Verifică", command=self.verifica, state="disabled")
        self.buton_verifica.pack(anchor="w", pady=6)
        self.verdict = tk.Label(jos, text="", justify="left", wraplength=800)
        self.verdict.pack(anchor="w")

    def adauga_camp(self, rand, nume, valoare):
        """Pune un rând cu numele parametrului și căsuța lui."""
        tk.Label(self.stanga, text=nume).grid(row=rand, column=0, sticky="w")
        camp = tk.Entry(self.stanga, width=14)
        camp.insert(0, str(valoare))
        camp.grid(row=rand, column=1)
        return camp

    def citeste_parametri(self):
        """Ia valorile din căsuțe. int() și float() dau ValueError dacă textul nu este un număr."""
        p = Parametri()
        p.populatie = int(self.populatie.get())
        p.generatii = int(self.nr_generatii.get())
        p.incrucisare = float(self.incrucisare.get())
        p.mutatie = float(self.mutatie.get())
        p.C = float(self.C.get())
        p.samanta = int(self.samanta.get())
        p.fel_mutatie = self.fel_mutatie.get()
        return p

    def parametri_buni(self, p):
        if p.populatie < 2 or p.generatii < 1 or p.samanta < 0:
            return False
        if p.incrucisare < 0 or p.incrucisare > 1 or p.mutatie < 0 or p.mutatie > 1:
            return False
        return p.C > 0

    def porneste(self):
        """Butonul „Antrenează”."""
        try:
            p = self.citeste_parametri()
        except ValueError:
            self.rezultate.config(text="Parametrii trebuie să fie numere. Scrie zecimalele cu punct, de exemplu 0.1.")
            return
        if not self.parametri_buni(p):
            self.rezultate.config(
                text="Populația este cel puțin 2, generațiile cel puțin 1, sămânța cel puțin 0, "
                "încrucișarea și mutația între 0 și 1, iar C mai mare decât 0."
            )
            return

        self.generatii = []
        self.valori = []
        self.buton_antreneaza.config(state="disabled")
        self.rezultate.config(text="Antrenez...")
        self.radacina.update()
        try:
            rezultat = self.functie_antrenare(p, self.la_generatie)
            self.pune_model(rezultat["model"])
            self.rezultate.config(
                text=text_metrici("Antrenare", rezultat["antrenare"])
                + "\n"
                + text_metrici("Test", rezultat["test"])
                + f"\nFitness {rezultat['istoric'][-1]:.2f}, în {rezultat['secunde']:.1f} secunde."
            )
            self.deseneaza()
            self.buton_antreneaza.config(state="normal")
        except tk.TclError:
            pass  # fereastra a fost închisă în timpul antrenării, deci nu mai avem unde scrie
        except Exception as eroare:
            self.rezultate.config(text=f"Antrenarea s-a oprit: {eroare}")
            self.deseneaza()
            self.buton_antreneaza.config(state="normal")

    def la_generatie(self, numar, fitness):
        """Algoritmul evolutiv apelează funcția asta după fiecare generație."""
        self.generatii.append(numar)
        self.valori.append(fitness)
        if numar % 5 == 0:  # desenul durează, deci îl refacem numai la 5 generații
            self.deseneaza()
        self.radacina.update()  # fără update, fereastra ar părea blocată până la final

    def deseneaza(self):
        self.grafic.clear()
        self.grafic.set_xlabel("Generația")
        self.grafic.set_ylabel("Fitness-ul celui mai bun individ")
        self.grafic.plot(self.generatii, self.valori)
        self.panza.draw()

    def pune_model(self, model):
        self.model = model
        self.buton_verifica.config(state="normal")

    def verifica(self):
        """Butonul „Verifică”."""
        text = self.mesaj.get("1.0", "end").strip()
        if text == "":
            return
        if e_atac(self.model, text):
            raspuns = "ATAC"
        else:
            raspuns = "mesaj normal"

        cuvinte = []
        for cuvant, valoare in contributii(self.model, text)[:6]:
            cuvinte.append(f"{cuvant} ({valoare:+.2f})")
        if len(cuvinte) == 0:
            cuvinte.append("niciun cuvânt cunoscut")

        self.verdict.config(
            text=f"Verdict: {raspuns}, cu scorul {scor(self.model, text):+.2f}\n"
            f"Cuvintele care au contat: {', '.join(cuvinte)}"
        )


def main():
    radacina = tk.Tk()
    fereastra = Fereastra(radacina, antreneaza)
    if os.path.exists(FISIER_MODEL):
        fereastra.pune_model(incarca_model(FISIER_MODEL))
        fereastra.rezultate.config(text="Am încărcat modelul salvat. Poți verifica un mesaj sau poți antrena din nou.")
    radacina.mainloop()


if __name__ == "__main__":
    main()
