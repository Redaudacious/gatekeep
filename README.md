# Paznicul

Paznicul primește un mesaj destinat unui model de limbaj și spune dacă e un atac de tip prompt injection. Verdictul îl dă
un SVM liniar, antrenat cu un algoritm evolutiv. E proiectul nostru la Inteligența artificială.

```mermaid
flowchart LR
    C[mesaje etichetate] --> T[TF-IDF]
    T -->|matricea K| E[algoritm evolutiv]
    E -->|multiplicatorii| M[model.json]
    M --> F[aplicația]
    U[mesaj nou] --> F
    F --> V[atac sau normal]
```

Proiectul e în lucru. Comenzile de antrenare și aplicația merg după ce toate modulele sunt gata.

## Instalare

Avem nevoie de Python 3.11 sau mai nou.

Pe Windows, cu Python de pe [python.org](https://www.python.org/downloads/), din `cmd`:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

Pe Debian sau Ubuntu:

```bash
sudo apt install python3-venv python3-tk
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Utilizare

Comenzile se dau din folderul proiectului, cu mediul `.venv` activat.

| Comanda | Efectul |
|---|---|
| `python -m gatekeep.aplicatie` | deschide aplicația |
| `python -m gatekeep.antreneaza` | antrenează modelul și scrie `model.json` |
| `python -m gatekeep.antreneaza --verifica` | afișează metricile modelului salvat |
| `python -m unittest discover -s teste` | rulează testele |

## Documentație

- [Cum funcționează](docs/cum-functioneaza.md): problema, TF-IDF, SVM și algoritmul evolutiv
- [Proiectarea](docs/proiectare.md): modulele, datele dintre ele și deciziile luate
- [Setul de date](date/README.md)
- Capitole: [problema și datele](documentatie/1-problema-si-datele.md),
  [teoria și algoritmul](documentatie/2-teoria-si-algoritmul.md), [rezultatele](documentatie/3-rezultatele.md)
- [Regulile de lucru în echipă](CONTRIBUTING.md)

## Autori

| Autor | Partea |
|---|---|
| David | setul de date, TF-IDF, matricea nucleului |
| Cosmin | algoritmul evolutiv și experimentele |
| Mihai | modelul, evaluarea și aplicația |
