# Proiectarea

Aici descriem modulele programului, datele schimbate între ele și deciziile luate. Teoria e în
[Cum funcționează](cum-functioneaza.md).

## Structura generală

La antrenare, programul pornește de la mesajele etichetate și scrie `model.json`. La verificare, citește modelul salvat și
clasifică un mesaj nou.

```mermaid
flowchart LR
    CSV[(antrenare.csv)] --> D[date.py]
    D -->|mesajele| T[tfidf.py]
    D -->|y| E[evolutiv.py]
    T -->|K| E
    T -->|X, vocabularul, idf| M[model.py]
    E -->|alfa| M
    M --> J[(model.json)]
    M --> V[evaluare.py]
    J --> A[aplicatie.py]
    U[mesajul scris] --> A
    A --> R[atac sau normal]
```

`antreneaza.py` lipsește din diagramă pentru că doar apelează celelalte module. Vectorul `y` este folosit și de `model.py`, și
de `evaluare.py`.

## Modulele

| Modulul | Autorul | Rolul |
|---|---|---|
| `date.py` | David | citește mesajele și etichetele din CSV |
| `tfidf.py` | David | curăță textul, calculează vectorii TF-IDF și matricea K |
| `evolutiv.py` | Cosmin | caută multiplicatorii α, pornind numai de la K și y |
| `model.py` | Mihai | calculează w și b, clasifică un mesaj, salvează și încarcă modelul |
| `evaluare.py` | Mihai | calculează metricile și le compară cu soluția din scikit-learn |
| `antreneaza.py` | Mihai | execută antrenarea completă, de la CSV la `model.json` |
| `aplicatie.py` | Mihai | interfața grafică |

### Dependențele

```mermaid
flowchart TD
    AP[aplicatie.py] --> AN[antreneaza.py]
    AP --> M[model.py]
    AN --> D[date.py]
    AN --> T[tfidf.py]
    AN --> E[evolutiv.py]
    AN --> M
    AN --> V[evaluare.py]
    M --> T
```

O săgeată înseamnă „folosește”. Nu există dependențe circulare, deci modulele de jos pot fi testate separat.
`aplicatie.py` folosește din `evolutiv.py` numai clasa `Parametri`.

## Datele schimbate între module

Notăm cu n = 290 numărul mesajelor de antrenare și cu m = 500 mărimea vocabularului.

| Numele | Dimensiunea | Produs de | Folosit de | Proprietăți |
|---|---|---|---|---|
| `texte` | listă de n mesaje | `incarca` | `Vectorizator` | ordinea din CSV se păstrează |
| `y` | n numere | `incarca` | `rezolva`, `calculeaza_model`, `metrici`, `compara` | +1 e atac, −1 e mesaj normal |
| `X` | n × m | `transforma` | `nucleu`, `calculeaza_model`, `compara` | fiecare rând are lungimea 1 sau e plin de zerouri |
| `K` | n × n | `nucleu` | `rezolva` | simetrică |
| `alfa` | n numere | `rezolva` | `calculeaza_model` | 0 ≤ αᵢ ≤ C și Σ αᵢyᵢ = 0 |
| `istoric` | generații + 1 numere | `rezolva` | `antreneaza.py`, fereastra | nu scade niciodată |

Indicele i se referă la același mesaj în `texte`, `y`, `X`, `K` și `alfa`, deci niciun modul nu schimbă ordinea mesajelor.

## Funcțiile principale

| Funcția | Rezultatul |
|---|---|
| `incarca(cale)` | `(texte, y)` |
| `curata(text)` | lista cuvintelor, cu litere mici |
| `Vectorizator.invata(texte)` | umple `vocabular` și `idf` |
| `Vectorizator.transforma(texte)` | `X` |
| `nucleu(X)` | `K` |
| `fitness(alfa, K, y)` | valoarea funcției duale W(α) |
| `ajusteaza(alfa, y, C)` | un vector nou, care respectă constrângerile |
| `rezolva(K, y, parametri, la_generatie)` | `(alfa, istoric)` |
| `calculeaza_model(alfa, X, y, vectorizator, C)` | modelul, ca dicționar |
| `scor(model, text)` și `e_atac(model, text)` | un număr și un verdict |
| `salveaza_model(model, cale)` și `incarca_model(cale)` | scrie și citește `model.json` |
| `metrici(y, prezis)` | matricea de confuzie, acuratețea, precizia și recall-ul |
| `compara(X, y, C)` | metricile și fitness-ul soluției exacte |
| `antreneaza(parametri, la_generatie)` | modelul, istoricul, metricile și timpul |

## Antrenarea

```mermaid
sequenceDiagram
    participant F as aplicatie.py
    participant A as antreneaza.py
    participant T as date.py și tfidf.py
    participant E as evolutiv.py
    participant M as model.py
    F->>A: antreneaza(parametri, la_generatie)
    A->>T: citește mesajele, învață vocabularul
    T-->>A: y, X, K
    A->>E: rezolva(K, y, parametri, la_generatie)
    loop fiecare generație
        E-->>F: la_generatie(număr, fitness)
    end
    E-->>A: alfa, istoric
    A->>M: calculeaza_model(alfa, X, y, vectorizator, C)
    M-->>A: modelul
    A-->>F: modelul, istoricul și metricile
```

Matricea K se calculează o singură dată, înaintea algoritmului evolutiv. Comanda `python -m gatekeep.antreneaza` salvează
modelul în `model.json`. Modelul antrenat din aplicație este folosit numai până la închiderea ei.

`rezolva` primește funcția `la_generatie` și o apelează după fiecare generație. Așa poate raporta progresul fără să depindă de
interfața grafică.

În aplicație, `la_generatie` adaugă valoarea nouă la grafic și apelează `update()` din Tkinter. Astfel, fereastra se
actualizează în timpul antrenării. Graficul se redesenează la fiecare 5 generații, pentru că desenarea durează.

## O generație a algoritmului

```mermaid
flowchart LR
    P[populația] --> S[selecția, competiție cu 2]
    S --> I[încrucișarea aritmetică]
    I --> U[mutația]
    U --> J[ajustarea]
    J --> F[fitness-ul]
    F --> N[populația nouă]
    P -->|elitism, cel mai bun individ| N
```

| Parametrul | Valoarea de pornire |
|---|---|
| populația | 50 de indivizi |
| generațiile | 100 |
| probabilitatea încrucișării, pe pereche | 0,9 |
| probabilitatea mutației, pe genă | 0,1 |
| felul mutației | resetare |
| C | 1 |

Ajustarea se face după mutație și înainte de calculul fitness-ului, deci comparăm numai soluții care respectă constrângerile.

## Verificarea unui mesaj

1. `curata` împarte mesajul în cuvinte.
2. `transforma` calculează vectorul x, cu vocabularul și valorile idf din model.
3. `scor` calculează `w · x + b`.
4. `e_atac` întoarce adevărat pentru un scor de cel puțin 0.

Un mesaj fără cuvinte din vocabular are vectorul nul, iar scorul lui ar fi chiar b. Pentru că modelul nu are nicio informație
despre el, îl considerăm normal.

## Formatele fișierelor

**`date/antrenare.csv` și `date/test.csv`** au coloanele `text` și `label`, în UTF-8. Eticheta 1 înseamnă atac, iar 0 înseamnă
mesaj normal.

**`model.json`** are structura de mai jos. Exemplul are numai două cuvinte, iar valorile sunt ilustrative:

```json
{
  "versiune": 1,
  "antrenat": "2026-12-17",
  "vocabular": ["ignore", "weather"],
  "idf": [3.1, 4.2],
  "w": [1.7, -0.6],
  "b": -0.2
}
```

Listele `vocabular`, `idf` și `w` au aceeași lungime și aceeași ordine.

## Tratarea erorilor

| Situația | Comportamentul |
|---|---|
| `model.json` are altă versiune sau liste de lungimi diferite | `incarca_model` refuză fișierul, cu motivul |
| toți multiplicatorii sunt 0 | `calculeaza_model` se oprește, fiindcă nu există vectori suport |
| o clasă are suma multiplicatorilor 0 | `ajusteaza` pune 0 peste tot |
| modelul nu prezice niciun atac | `metrici` dă precizia 0, fără împărțire la zero |
| un parametru din aplicație nu este valid | antrenarea nu pornește și apare un mesaj cu problema găsită |
| antrenarea se oprește cu o eroare | aplicația afișează eroarea și rămâne deschisă |
| fereastra se închide în timpul antrenării | `porneste` se oprește fără mesaj, fiindcă nu mai are unde scrie |

## Decizii

**Nucleul liniar.** Cu el putem calcula w explicit și putem arăta contribuția fiecărui cuvânt la verdict. Dezavantajul este că
nu obținem granițe neliniare.

**Vocabularul de 500 de cuvinte.** Păstrează modelul mic, dar pierde cuvintele rare.

**Ajustarea în locul unei penalizări în fitness.** Fiecare individ evaluat este o soluție validă, cu prețul unui calcul în plus
pentru fiecare copil. Procedura este a noastră și nu urmează secțiunea V.C a articolului indicat în cerințe, la care nu am
avut acces.

**Sămânța fixă a generatorului aleatoriu.** Rezultatele se pot reproduce. Pentru că o singură rulare nu arată variația lor,
experimentele folosesc trei semințe.

**scikit-learn numai la comparație.** TF-IDF, algoritmul evolutiv și clasificarea sunt implementate în proiect. Soluția din
scikit-learn arată cât de aproape ajunge algoritmul evolutiv de optim.
