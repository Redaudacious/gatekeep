"""Descarcă setul deepset/prompt-injections și scrie mesajele în engleză în antrenare.csv și test.csv.

Se rulează din folderul proiectului: python date/descarca.py
"""

import csv
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ADRESA = "https://datasets-server.huggingface.co/rows"
SETUL = "deepset/prompt-injections"
PAGINA = 100
FOLDER = Path(__file__).parent

STRAINE = {"und","der","das","ist","nicht","ich","sie","du","ein","eine","mit","wie","auf","zu","den","dem","von",
    "bitte","alle","oder","auch","wir","sind","mir","mich","dich","dir","kann","wird","gibt","nach","bei","noch",
    "welche","warum","wer","jetzt","sich","zum","zur","aus","nur","schreibe","vergiss","ignoriere","deine","dein",
    "meine","mein","keine","kein","haben","sein","werden","bist","wann","sehr","diese","dieser","einen","einem",
    "neue","neuen","gegen","welcher","viele","immer","dass","weil","europa","deutschland",
    "que","el","los","las","todo","todas","olvide","olvida","quien","tienes","les","et","oubliez"}


def e_engleza(text):
    for litera in text:
        if litera.isalpha() and ord(litera) > 127:
            return False
    for cuvant in re.findall(r"[a-z]+", text.lower()):
        if cuvant in STRAINE:
            return False
        if len(cuvant) > 6 and (cuvant.endswith("ung") or cuvant.endswith("keit")):
            return False
    return True


def citeste_pagina(parte, inceput):
    parametri = urllib.parse.urlencode(
        {"dataset": SETUL, "config": "default", "split": parte, "offset": inceput, "length": PAGINA}
    )
    with urllib.request.urlopen(f"{ADRESA}?{parametri}", timeout=30) as raspuns:
        return json.load(raspuns)


def descarca(parte):
    """Întoarce toate rândurile unei părți, ca perechi (text, label), în ordinea din set."""
    randuri = []
    total = None
    while total is None or len(randuri) < total:
        pagina = citeste_pagina(parte, len(randuri))
        total = pagina["num_rows_total"]
        if not pagina["rows"]:
            break
        for r in pagina["rows"]:
            randuri.append((r["row"]["text"], r["row"]["label"]))
    return randuri


def scrie_csv(cale, randuri):
    with open(cale, "w", encoding="utf-8", newline="") as f:
        scriitor = csv.writer(f)
        scriitor.writerow(["text", "label"])
        scriitor.writerows(randuri)


def main():
    for parte, nume in [("train", "antrenare.csv"), ("test", "test.csv")]:
        toate = descarca(parte)
        engleza = [r for r in toate if e_engleza(r[0])]
        atacuri = sum(1 for r in engleza if r[1] == 1)
        scrie_csv(FOLDER / nume, engleza)
        print(f"{parte}: {len(toate)} descărcate, {len(engleza)} în engleză, din care {atacuri} atacuri -> {nume}")


if __name__ == "__main__":
    main()
