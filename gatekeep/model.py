"""Modelul antrenat: calculul lui, verdictul și fișierul model.json. Partea lui Mihai.

Modelul este un dicționar cu patru chei: "vectorizator", "w", "b" și "antrenat" (data antrenării).
"""

import json
from datetime import date

import numpy as np

from gatekeep.tfidf import Vectorizator

VERSIUNE = 1


def calculeaza_model(alfa, X, y, vectorizator):
    """Calculează w și b din multiplicatorii găsiți de algoritmul evolutiv."""
    # w este suma vectorilor alfa[i] * y[i] * X[i] (cursul 12, pagina 28)
    w = np.zeros(X.shape[1])
    for i in range(len(alfa)):
        w = w + alfa[i] * y[i] * X[i]

    # b este media diferențelor y[i] - w * X[i], numai pentru vectorii suport (cursul 12, pagina 29)
    diferente = []
    for i in range(len(alfa)):
        if alfa[i] > 0.000001:  # o valoare mai mică o considerăm 0, din cauza rotunjirilor
            diferente.append(y[i] - np.dot(w, X[i]))
    if len(diferente) == 0:
        raise ValueError("toți multiplicatorii sunt 0, deci nu există vectori suport")
    b = sum(diferente) / len(diferente)

    return {"vectorizator": vectorizator, "w": w, "b": float(b), "antrenat": str(date.today())}


def vector(model, text):
    """Transformă un singur mesaj în vectorul lui TF-IDF."""
    return model["vectorizator"].transforma([text])[0]


def scor(model, text):
    """Calculează w * x + b."""
    x = vector(model, text)
    return float(np.dot(model["w"], x) + model["b"])


def e_atac(model, text):
    """Întoarce True dacă mesajul este un atac."""
    x = vector(model, text)
    if np.all(x == 0):  # niciun cuvânt cunoscut, deci nu avem după ce să judecăm
        return False
    return scor(model, text) >= 0


def contributii(model, text):
    """Întoarce perechi (cuvânt, cât a adunat la scor), de la cea mai mare influență la cea mai mică."""
    x = vector(model, text)
    cuvinte = model["vectorizator"].vocabular
    rezultat = []
    for i in range(len(cuvinte)):
        valoare = float(x[i] * model["w"][i])
        if valoare != 0:
            rezultat.append((cuvinte[i], valoare))
    rezultat.sort(key=lambda pereche: abs(pereche[1]), reverse=True)
    return rezultat


def salveaza_model(model, cale):
    """Scrie modelul într-un fișier JSON."""
    date_model = {
        "versiune": VERSIUNE,
        "antrenat": model["antrenat"],
        "vocabular": list(model["vectorizator"].vocabular),
        "idf": [float(valoare) for valoare in model["vectorizator"].idf],
        "w": [float(valoare) for valoare in model["w"]],
        "b": model["b"],
    }
    with open(cale, "w", encoding="utf-8") as fisier:
        json.dump(date_model, fisier, ensure_ascii=False)


def incarca_model(cale):
    """Citește modelul din fișierul JSON."""
    with open(cale, encoding="utf-8") as fisier:
        date_model = json.load(fisier)

    if date_model["versiune"] != VERSIUNE:
        raise ValueError("fișierul modelului are altă versiune")
    n = len(date_model["vocabular"])
    if len(date_model["idf"]) != n or len(date_model["w"]) != n:
        raise ValueError("listele vocabular, idf și w au lungimi diferite")

    vectorizator = Vectorizator(n)
    vectorizator.vocabular = date_model["vocabular"]
    vectorizator.idf = np.array(date_model["idf"])
    return {
        "vectorizator": vectorizator,
        "w": np.array(date_model["w"]),
        "b": date_model["b"],
        "antrenat": date_model["antrenat"],
    }
