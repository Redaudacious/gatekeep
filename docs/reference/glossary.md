# Glossary of the Romanian names

The team wrote the code for a course in Romanian, so the names in the code and the text that the program prints are in
Romanian. This page translates them. The Romanian name of the project is "Paznicul", which means "the guard".

## Folders and modules

| Name | Meaning |
|---|---|
| `date/` | data. The word is not related to calendar dates. |
| `teste/` | tests |
| `documentatie/` | documentation: the report in Romanian that the team gave to the university |
| `date.py` | data: reads the CSV files |
| `evolutiv.py` | evolutionary: the evolutionary algorithm |
| `evaluare.py` | evaluation: the metrics |
| `antreneaza.py` | train |
| `experimente.py` | experiments |
| `aplicatie.py` | application: the desktop app |
| `masoara.py` | measure |

## Functions and classes

| Name | Meaning | Where |
|---|---|---|
| `incarca` | load | `date.py` |
| `curata` | clean | `tfidf.py` |
| `Vectorizator` | vectorizer | `tfidf.py` |
| `invata` | learn: the "fit" step | `tfidf.py` |
| `transforma` | transform | `tfidf.py` |
| `nucleu` | kernel | `tfidf.py` |
| `Parametri` | parameters | `evolutiv.py` |
| `puncte_2d` | 2D points: test data | `evolutiv.py` |
| `ajusteaza` | adjust: the repair step for the constraints | `evolutiv.py` |
| `selecteaza` | select | `evolutiv.py` |
| `incruciseaza` | cross: the crossover | `evolutiv.py` |
| `muta_prin_resetare` | mutate by reset | `evolutiv.py` |
| `muta_gaussian` | mutate with Gaussian noise | `evolutiv.py` |
| `rezolva` | solve | `evolutiv.py` |
| `calculeaza_model` | calculate the model | `model.py` |
| `scor` | score | `model.py` |
| `e_atac` | is an attack | `model.py` |
| `contributii` | contributions: what each word adds to the score | `model.py` |
| `salveaza_model`, `incarca_model` | save the model, load the model | `model.py` |
| `metrici` | metrics | `evaluare.py` |
| `compara` | compare | `evaluare.py` |
| `antreneaza` | train | `antreneaza.py` |
| `evalueaza` | evaluate | `antreneaza.py` |
| `verifica` | check | `antreneaza.py`, `aplicatie.py` |
| `arata` | show | `antreneaza.py` |
| `scrie_exemple` | write the examples | `antreneaza.py` |
| `Fereastra` | window | `aplicatie.py` |
| `porneste` | start | `aplicatie.py` |
| `deseneaza` | draw | `aplicatie.py`, `experimente.py` |
| `pe_feluri` | by kind | `masoara.py` |
| `raspuns` | answer | `__main__.py` |

## Variables, fields and keys

| Name | Meaning |
|---|---|
| `alfa` | alpha: the multipliers α |
| `texte` | texts: the messages |
| `cuvant`, `cuvinte` | word, words |
| `vocabular` | vocabulary |
| `populatie` | population |
| `generatii` | generations |
| `incrucisare` | crossover probability |
| `mutatie` | mutation probability |
| `fel_mutatie` | mutation type: `"resetare"` (reset) or `"gaussiana"` (Gaussian) |
| `samanta` | seed |
| `parinte`, `copil` | parent, child |
| `istoric` | history: the best fitness of each generation |
| `la_generatie` | at each generation: the progress callback |
| `cale` | path |
| `acuratete`, `precizie` | accuracy, precision |
| `versiune`, `antrenat` | version, trained on: keys of `model.json` |
| `margine` | margin: the tolerance for α near 0 or C |

## Text that the program prints

| Romanian | English |
|---|---|
| `Verdict: ATAC, cu scorul +1.41` | Verdict: ATTACK, with the score +1.41 |
| `mesaj normal` | normal message |
| `Cuvintele care au contat` | the words that counted |
| `niciun cuvânt cunoscut` | no known word |
| `Folosire` | usage |
| `antrenare`, `test` | training, test |
| `acuratețe`, `precizie` | accuracy, precision |
| `găsite`, `scăpate` | attacks found, attacks missed |
| `alarme false` | false alarms |
| `normale corecte` | normal messages that are correct |
| `numite atac: 94 din 100` | called an attack: 94 of 100 |
| `timpul: 9.6 secunde` | the time: 9.6 seconds |
| `din soluția exactă` | of the exact solution |
| `spre atac`, `spre normal` | towards attack, towards normal |

## Labels in the desktop app

| Romanian | English |
|---|---|
| `Populația`, `Generațiile` | population, generations |
| `Încrucișarea (0–1)` | crossover probability |
| `Mutația pe genă (0–1)` | mutation probability for each gene |
| `Sămânța` | seed |
| `Felul mutației` | mutation type |
| `Antrenează` | Train |
| `Mesajul de verificat` | the message to check |
| `Verifică` | Check |
| `Fitness-ul celui mai bun individ` | the fitness of the best individual |
| `Generația` | generation |
