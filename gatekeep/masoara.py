"""Modelul salvat, măsurat pe fișiere CSV. Partea lui Mihai.

Rulează din folderul proiectului:
    python -m gatekeep.masoara                     măsoară cele două seturi generate
    python -m gatekeep.masoara mesajele-mele.csv   măsoară un fișier cu coloanele `text` și `label`
"""

import csv
import sys

from gatekeep.antreneaza import CALE_MODEL, arata, evalueaza
from gatekeep.model import e_atac, incarca_model

GENERATE = ["date/generat.csv", "date/generat-ro.csv"]


def pe_feluri(model, cale):
    """Numără verdictele pe felul mesajului, din coloana `kind`.

    Întoarce un dicționar {fel: (mesaje numite atac, toate mesajele)}.
    Un fișier fără coloana `kind` dă un dicționar gol.
    """
    feluri = {}
    with open(cale, encoding="utf-8", newline="") as fisier:
        for rand in csv.DictReader(fisier):
            if "kind" not in rand:
                return {}
            atacuri, toate = feluri.get(rand["kind"], (0, 0))
            if e_atac(model, rand["text"]):
                atacuri += 1
            feluri[rand["kind"]] = (atacuri, toate + 1)
    return feluri


def main(cai):
    """Primește căile din linia de comandă. Fără nicio cale, măsoară seturile generate."""
    if len(cai) == 0:
        cai = GENERATE
    model = incarca_model(CALE_MODEL)
    for cale in cai:
        arata(cale, evalueaza(model, cale))
        for fel, (atacuri, toate) in pe_feluri(model, cale).items():
            print(f"    {fel:<12} numite atac: {atacuri} din {toate}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
