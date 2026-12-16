# Paznicul

Programul citește un mesaj trimis unui model de limbaj și spune dacă mesajul încearcă să-i schimbe instrucțiunile. Atacul
se numește prompt injection. Un SVM liniar dă verdictul, iar un algoritm evolutiv îl antrenează.

```mermaid
flowchart LR
    C[mesajele CSV] --> T[TF-IDF]
    T -->|matricea K| E[algoritmul evolutiv]
    E -->|multiplicatorii| M[model.json]
    M --> F[fereastra]
    U[mesajul tău] --> F
    F --> V[atac sau normal]
```

## Pornirea pe Windows

Instalează Python 3.11 sau mai nou de pe [python.org](https://www.python.org/downloads/). Bifează „Add python.exe to PATH”.
Deschide apoi `cmd` în folderul proiectului:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
python -m gatekeep.aplicatie
```

## Pornirea pe Linux

```bash
sudo apt install python3-venv python3-tk
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m gatekeep.aplicatie
```

`apt` e pentru Debian și Ubuntu. Pe alt sistem, instalează pachetul Tkinter al lui.

## Comenzile

| Comanda | Ce face |
|---|---|
| `python -m unittest discover -s teste` | rulează toate testele |
| `python -m gatekeep.antreneaza` | antrenează modelul și scrie `model.json` |
| `python -m gatekeep.antreneaza --verifica` | verifică modelul salvat |
| `python -m gatekeep.aplicatie` | deschide fereastra |

Activează mediul `.venv` înaintea oricărei comenzi. Până la legarea părților, testele nescrise apar ca „skipped”.

## Cum lucrăm

1. Deschide [issue-urile](../../issues) și ia primul issue al tău, în ordinea numerelor.
2. Fă ramura scrisă în issue, de pildă `david/2-tfidf`.
3. Dă-i agentului tău textul din issue. Citește tot codul pe care îl scrie.
4. Rulează comanda de la „Cum știi că e gata”.
5. Fă commitul din contul tău și urcă ramura:

   ```bash
   git add <fișierele tale>
   git commit -m "Cuvintele devin numere, ca SVM-ul să poată lucra cu ele"
   git push -u origin <ramura>
   ```

6. Deschide un pull request și cere recenzia. După aprobare, apasă „Merge pull request”.

| Cine a scris | Cine citește | Dacă nu răspunde în 30 de minute |
|---|---|---|
| David | Mihai | Cosmin |
| Cosmin | David | Mihai |
| Mihai | Cosmin | David |

`main` cere testele trecute și o aprobare. Commiturile rămân toate, fiindcă ele arată ce a lucrat fiecare.

## Harta

- [Proiectul pe înțeles](docs/pe-inteles.md): ce face fiecare parte, fără formule grele
- [Proiectarea](docs/proiectare.md): modulele, datele dintre ele și motivele alegerilor
- [Întrebările profesorului](docs/intrebari-profesor.md): întrebări și răspunsuri pentru prezentare
- [Datele](date/README.md): sursa și licența mesajelor
- Capitolele documentației: [problema și datele](documentatie/1-problema-si-datele.md),
  [teoria și algoritmul](documentatie/2-teoria-si-algoritmul.md), [rezultatele](documentatie/3-rezultatele.md)
- [Regulile pentru agenți](AGENTS.md)
