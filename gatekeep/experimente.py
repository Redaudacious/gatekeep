"""Experimentele cu parametrii algoritmului evolutiv. Partea lui Cosmin."""

import csv
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from gatekeep.date import ANTRENARE, TEST, incarca
from gatekeep.evolutiv import Parametri, rezolva
from gatekeep.model import calculeaza_model, e_atac
from gatekeep.tfidf import Vectorizator, nucleu

CALE_CSV = "documentatie/experimente.csv"
CALE_GRAFIC = "documentatie/fitness.png"
SEMINTE = [0, 1, 2]
CONFIGURATII = [
    ("din curs", 100, "resetare"),
    ("mai lungă", 1000, "resetare"),
    ("gaussiană", 1000, "gaussiana"),
]


def acuratete(model, texte, y):
    """Întoarce fracția mesajelor cu verdictul corect."""
    prezis = np.array([1.0 if e_atac(model, text) else -1.0 for text in texte])
    return float(np.mean(prezis == y))


def ruleaza(nume, parametri, X, y, K, vectorizator, texte_antrenare, texte_test, y_test):
    """Rulează o configurație cu o sămânță și întoarce rândul din CSV și istoricul."""
    pornit = time.perf_counter()
    alfa, istoric = rezolva(K, y, parametri)
    durata = time.perf_counter() - pornit

    model = calculeaza_model(alfa, X, y, vectorizator, parametri.C)
    rand = {
        "configuratie": nume,
        "generatii": parametri.generatii,
        "fel_mutatie": parametri.fel_mutatie,
        "mutatie": parametri.mutatie,
        "samanta": parametri.samanta,
        "fitness_final": istoric[-1],
        "acuratete_antrenare": acuratete(model, texte_antrenare, y),
        "acuratete_test": acuratete(model, texte_test, y_test),
        "timp_secunde": durata,
    }
    return rand, istoric


def scrie_csv(randuri, cale):
    """Scrie toate rândurile în CSV, rescriind fișierul."""
    with open(cale, "w", encoding="utf-8", newline="") as fisier:
        scriitor = csv.DictWriter(fisier, fieldnames=list(randuri[0].keys()))
        scriitor.writeheader()
        scriitor.writerows(randuri)


def deseneaza(istorice, cale):
    """Desenează fitness-ul mediu al celor trei semințe pentru fiecare configurație."""
    fig, ax = plt.subplots()
    for i, (nume, liste) in enumerate(istorice.items()):
        generatii = np.arange(len(liste[0]))
        medie = np.mean(liste, axis=0)
        # prima linie stă deasupra și e mai groasă: „din curs” are aceleași prime 100 de generații ca „mai lungă”,
        # iar altfel linia „mai lungă” ar acoperi-o
        ax.plot(generatii, medie, label=nume, zorder=len(istorice) - i, linewidth=2.5 if i == 0 else 1.5)
    ax.set_xlabel("Generația")
    ax.set_ylabel("Fitness")
    ax.set_title("Fitness-ul mediu pe generații")
    ax.legend()
    fig.savefig(cale, dpi=150, bbox_inches="tight")
    plt.close(fig)


def afiseaza_rezumat(randuri):
    """Tipărește fitness-ul mediu final și configurația cea mai bună."""
    print("Rezumatul experimentelor:")
    medii = {}
    for nume, _, _ in CONFIGURATII:
        randuri_nume = [rand for rand in randuri if rand["configuratie"] == nume]
        valori = [rand["fitness_final"] for rand in randuri_nume]
        medie = float(np.mean(valori))
        medii[nume] = medie
        detalii = ", ".join(
            f"sămânța {rand['samanta']}: {rand['fitness_final']}" for rand in randuri_nume
        )
        print(f"{nume}: fitness mediu final {medie} ({detalii})")

    cel_mai_bun = max(medii, key=medii.get)
    print(f"Cel mai bun fitness mediu final: {cel_mai_bun}, {medii[cel_mai_bun]}")
    for rand in randuri:
        if rand["configuratie"] == cel_mai_bun:
            print(f"  sămânța {rand['samanta']}: {rand['fitness_final']}")


def principal():
    texte_antrenare, y = incarca(ANTRENARE)
    texte_test, y_test = incarca(TEST)

    vectorizator = Vectorizator(500)
    vectorizator.invata(texte_antrenare)
    X = vectorizator.transforma(texte_antrenare)
    X_test = vectorizator.transforma(texte_test)
    K = nucleu(X)

    randuri = []
    istorice = {}
    for nume, generatii, fel_mutatie in CONFIGURATII:
        istorice[nume] = []
        for samanta in SEMINTE:
            parametri = Parametri(
                generatii=generatii,
                fel_mutatie=fel_mutatie,
                mutatie=0.1,
                samanta=samanta,
            )
            rand, istoric = ruleaza(
                nume, parametri, X, y, K, vectorizator, texte_antrenare, texte_test, y_test
            )
            randuri.append(rand)
            istorice[nume].append(istoric)

    scrie_csv(randuri, CALE_CSV)
    deseneaza(istorice, CALE_GRAFIC)
    afiseaza_rezumat(randuri)


if __name__ == "__main__":
    principal()
