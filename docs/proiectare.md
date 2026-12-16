# Proiectarea

Documentul arată modulele programului, datele care trec între ele și motivele alegerilor. Explicația simplă a algoritmilor
e în [proiectul pe înțeles](pe-inteles.md).

Semnăturile funcțiilor sunt deja în `gatekeep/`. Codul din spatele lor se scrie după issue-uri. Când codul cere altceva
decât scrie aici, echipa hotărăște împreună și schimbă documentul.

## Imaginea de ansamblu

Programul are două drumuri. **Antrenarea** învață din mesaje și scrie `model.json`. **Verificarea** citește modelul și dă
verdictul pentru un mesaj nou.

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

`antreneaza.py` nu apare în diagramă, fiindcă el cheamă pe rând celelalte module. Vectorul `y` ajunge și la `model.py`, și
la `evaluare.py`.

## Modulele

| Modulul | Autorul | Responsabilitatea | Ce nu face |
|---|---|---|---|
| `date.py` | David | citește mesajele și etichetele dintr-un CSV | nu curăță textul |
| `tfidf.py` | David | face din text vectori și calculează matricea K | nu știe ce e un atac |
| `evolutiv.py` | Cosmin | caută multiplicatorii α | nu vede textele, numai K și y |
| `model.py` | Mihai | calculează granița, dă verdictul, scrie și citește modelul | nu antrenează |
| `evaluare.py` | Mihai | calculează metricile și soluția exactă din scikit-learn | nu schimbă modelul |
| `antreneaza.py` | Mihai | leagă modulele, de la CSV la `model.json` | nu are formule proprii |
| `aplicatie.py` | Mihai | arată parametrii, graficul, cifrele și verdictul | nu calculează scorul |

Fiecare modul are un singur autor. Astfel, doi colegi nu schimbă același fișier în același timp.

### Cine pe cine cheamă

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

O săgeată înseamnă „folosește”. Săgețile nu fac niciun cerc, deci fiecare modul se poate testa fără cele de deasupra lui.
`aplicatie.py` și `antreneaza.py` mai iau din `evolutiv.py` clasa `Parametri`.

## Datele care trec între module

La antrenare sunt n = 546 de mesaje și m = 500 de cuvinte în vocabular.

| Numele | Forma | Cine îl face | Cine îl folosește | Regula |
|---|---|---|---|---|
| `texte` | listă de n mesaje | `incarca` | `Vectorizator` | ordinea din CSV se păstrează |
| `y` | n numere | `incarca` | `rezolva`, `din_alfa`, `metrici`, `compara` | +1 e atac, −1 e mesaj normal |
| `X` | n × m | `transforma` | `nucleu`, `din_alfa`, `compara` | fiecare rând are lungimea 1 sau e plin de zerouri |
| `K` | n × n | `nucleu` | `rezolva` | simetrică |
| `alfa` | n numere | `rezolva` | `din_alfa` | 0 ≤ αᵢ ≤ C și Σ αᵢyᵢ = 0 |
| `istoric` | generații + 1 numere | `rezolva` | `antreneaza.py`, fereastra | nu scade niciodată |

Poziția i înseamnă același mesaj în `texte`, `y`, `X`, `K` și `alfa`. Dacă un modul schimbă ordinea, rezultatul e greșit
fără nicio eroare.

## Funcțiile contractului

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
| `Model.din_alfa(alfa, X, y, vectorizator)` | modelul |
| `Model.scor(text)` și `Model.e_atac(text)` | un număr și un verdict |
| `Model.salveaza(cale)` și `Model.incarca(cale)` | scrie și citește `model.json` |
| `metrici(y, prezis)` | matricea de confuzie, acuratețea, precizia și recall-ul |
| `compara(X, y, C)` | metricile și fitness-ul soluției exacte |
| `antreneaza(parametri, la_generatie)` | modelul, istoricul, metricile și timpul |

Testele din `teste/` verifică deja partea lui David și partea lui Cosmin. Testele celorlalte module vin odată cu codul lor.

## Antrenarea, pas cu pas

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
    A->>M: din_alfa(alfa, X, y, vectorizator)
    M-->>A: modelul
    A-->>F: modelul, istoricul și metricile
```

1. `antreneaza.py` citește mesajele și calculează X și K o singură dată.
2. `rezolva` caută multiplicatorii și anunță fiecare generație prin funcția `la_generatie`.
3. `din_alfa` calculează w și b din multiplicatori.
4. `evaluare.py` calculează metricile pe antrenare și pe test.
5. Comanda `python -m gatekeep.antreneaza` salvează modelul. Fereastra îl folosește numai cât e deschisă.

`la_generatie` e o funcție primită ca parametru. De aceea `evolutiv.py` nu știe nimic despre fereastră și merge la fel din
linia de comandă, din teste și din aplicație.

### Fereastra nu îngheață

Antrenarea rulează în alt fir de execuție, adică în paralel cu fereastra. Tkinter nu e făcut să fie schimbat din alt fir. De
aceea firul antrenării pune fiecare generație într-o coadă. Fereastra citește coada la 50 de milisecunde și desenează
graficul.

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

Ajustarea stă după mutație și înaintea fitness-ului. Astfel, algoritmul compară numai soluții care respectă
constrângerile.

## Verificarea unui mesaj

1. `curata` împarte mesajul în cuvinte.
2. `transforma` face vectorul x, cu vocabularul și idf-ul din model.
3. `scor` calculează `w · x + b`.
4. `e_atac` răspunde „atac” la un scor de cel puțin 0.

Un mesaj fără niciun cuvânt din vocabular e normal, orice valoare ar avea b. Fără regula asta, pragul singur ar hotărî
despre un mesaj pe care modelul nu îl cunoaște deloc.

Algoritmul evolutiv și cele 546 de mesaje nu mai sunt necesare aici. Verificarea are nevoie numai de `model.json`.

## Formatele fișierelor

**`date/antrenare.csv` și `date/test.csv`** au coloanele `text` și `label`, în UTF-8. Eticheta 1 înseamnă atac, iar 0 înseamnă
mesaj normal.

**`model.json`** are câmpurile de mai jos. Exemplul e scurtat la două cuvinte, cu numere inventate:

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

Listele `vocabular`, `idf` și `w` au aceeași lungime și aceeași ordine. Fișierul e JSON, deci îl poate citi orice program,
în orice limbaj.

## Când ceva nu merge

| Situația | Ce face programul |
|---|---|
| `model.json` are altă versiune sau liste de lungimi diferite | `incarca` refuză fișierul, cu motivul |
| toți multiplicatorii sunt 0 | `din_alfa` se oprește, fiindcă nu există vectori suport |
| o clasă are suma multiplicatorilor 0 | `ajusteaza` pune 0 peste tot |
| modelul nu prezice niciun atac | `metrici` dă precizia 0, fără împărțire la zero |
| un parametru din fereastră e greșit | antrenarea nu pornește, iar fereastra spune ce câmp sau ce limită e de corectat |
| antrenarea se oprește cu o eroare | fereastra arată eroarea și rămâne deschisă |

## Alegerile și motivele lor

| Alegerea | Motivul | Ce pierdem |
|---|---|---|
| nucleul liniar | din w se vede ponderea fiecărui cuvânt, deci verdictul se poate explica | o graniță curbă |
| vocabular de 500 de cuvinte | modelul rămâne mic | cuvintele rare |
| K calculată o singură dată | fitness-ul o folosește la fiecare individ, iar ea nu se schimbă | memorie pentru 546 × 546 de numere |
| ajustare, nu penalizare în fitness | fiecare individ e o soluție validă | un pas în plus pentru fiecare copil |
| o sămânță fixă | aceeași rulare dă aceleași cifre, deci rezultatele se pot verifica | o rulare nu arată cât variază rezultatul, de aceea experimentele au trei semințe |
| scikit-learn numai la comparație | algoritmul evaluat e scris de echipă | nimic |

Ajustarea e făcută de echipă. Ea nu e procedura din secțiunea V.C a articolului din cerințe, fiindcă n-am avut textul lui.

## Cum lucrăm fără să ne așteptăm

Fiecare parte pornește cu un înlocuitor, până vine partea adevărată:

- David nu depinde de nimeni.
- Cosmin folosește `puncte_2d` în locul mesajelor.
- Mihai folosește în teste un vectorizator mic și o antrenare falsă.

La issue-ul „Mihai 4”, părțile se leagă și înlocuitorii rămân numai în teste.

## Întrebări pentru fiecare

Fiecare își citește partea și o corectează printr-un pull request, dacă vede altfel.

- **David:** ce se schimbă în celelalte module, dacă vocabularul are 1.000 de cuvinte?
- **Cosmin:** de ce `rezolva` primește K, nu mesajele?
- **Mihai:** de ce `model.json` ține și `idf`, nu numai w și b?
