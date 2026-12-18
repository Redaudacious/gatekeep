# Modules, data and file formats

This page describes the modules of the program and the data that they exchange. It is the English version of
[`docs/proiectare.md`](../proiectare.md), without the decisions. The decisions are on the page
[Design decisions](../explanation/design-decisions.md). The theory is in the [explanation pages](../README.md).

## The general structure

In training, the program starts from the labelled messages and writes `model.json`. To check a message, it reads the
saved model and classifies the new message.

```mermaid
flowchart LR
    CSV[(antrenare.csv)] --> D[date.py]
    D -->|messages| T[tfidf.py]
    D -->|y| E[evolutiv.py]
    T -->|K| E
    T -->|X, vocabulary, idf| M[model.py]
    E -->|alfa| M
    M --> J[(model.json)]
    M --> V[evaluare.py]
    J --> A[aplicatie.py]
    U[typed message] --> A
    A --> R[attack or normal]
```

`antreneaza.py` is not in the diagram because it only calls the other modules. The vector `y` is also used by
`model.py` and by `evaluare.py`.

## The modules

| Module | Author | Role |
|---|---|---|
| `date.py` | David | reads the messages and the labels from CSV |
| `tfidf.py` | David | cleans the text, calculates the TF-IDF vectors and the matrix K |
| `evolutiv.py` | Cosmin | searches for the multipliers α, from K and y only |
| `experimente.py` | Cosmin | runs the configurations and draws the fitness plot |
| `model.py` | Mihai | calculates w and b, classifies a message, saves and loads the model |
| `evaluare.py` | Mihai | calculates the metrics and compares them with the scikit-learn solution |
| `antreneaza.py` | Mihai | does the full training, from CSV to `model.json` |
| `aplicatie.py` | Mihai | the desktop app |
| `__main__.py` | Mihai | the terminal command for one message |
| `masoara.py` | Mihai | measures the saved model on CSV files |

### The dependencies

```mermaid
flowchart TD
    AP[aplicatie.py] --> AN[antreneaza.py]
    AP --> M[model.py]
    MA[masoara.py] --> AN
    MN[__main__.py] --> M
    AN --> D[date.py]
    AN --> T[tfidf.py]
    AN --> E[evolutiv.py]
    AN --> M
    AN --> V[evaluare.py]
    M --> T
```

An arrow means "uses". There are no circular dependencies, so the modules at the bottom can be tested separately.
`aplicatie.py` uses only the class `Parametri` from `evolutiv.py`.

## The data that the modules exchange

n = 290 is the number of training messages, and m = 500 is the size of the vocabulary.

| Name | Size | Made by | Used by | Properties |
|---|---|---|---|---|
| `texte` | list of n messages | `incarca` | `Vectorizator` | keeps the order of the CSV file |
| `y` | n numbers | `incarca` | `rezolva`, `calculeaza_model`, `metrici`, `compara` | +1 is an attack, −1 is a normal message |
| `X` | n × m | `transforma` | `nucleu`, `calculeaza_model`, `compara` | each row has the length 1 or is full of zeros |
| `K` | n × n | `nucleu` | `rezolva` | symmetric |
| `alfa` | n numbers | `rezolva` | `calculeaza_model` | 0 ≤ αᵢ ≤ C and Σ αᵢyᵢ = 0 |
| `istoric` | generations + 1 numbers | `rezolva` | `antreneaza.py`, the app | never decreases |

The index i refers to the same message in `texte`, `y`, `X`, `K` and `alfa`. Thus no module changes the order of the
messages.

## The main functions

| Function | Result |
|---|---|
| `incarca(cale)` | `(texte, y)` |
| `curata(text)` | the list of words, in lower case |
| `Vectorizator.invata(texte)` | fills `vocabular` and `idf` |
| `Vectorizator.transforma(texte)` | `X` |
| `nucleu(X)` | `K` |
| `fitness(alfa, K, y)` | the value of the dual function W(α) |
| `ajusteaza(alfa, y, C)` | a new vector that obeys the constraints |
| `rezolva(K, y, parametri, la_generatie)` | `(alfa, istoric)` |
| `calculeaza_model(alfa, X, y, vectorizator, C)` | the model, as a dictionary |
| `scor(model, text)` and `e_atac(model, text)` | a number and a verdict |
| `contributii(model, text)` | pairs (word, what it added to the score) |
| `salveaza_model(model, cale)` and `incarca_model(cale)` | write and read `model.json` |
| `metrici(y, prezis)` | the confusion matrix, the accuracy, the precision and the recall |
| `compara(X, y, C)` | the metrics and the fitness of the exact solution |
| `antreneaza(parametri, la_generatie)` | the model, the history, the metrics and the time |
| `evalueaza(model, cale)` | the metrics of a model on a CSV file |

## Training

```mermaid
sequenceDiagram
    participant F as aplicatie.py
    participant A as antreneaza.py
    participant T as date.py and tfidf.py
    participant E as evolutiv.py
    participant M as model.py
    F->>A: antreneaza(parametri, la_generatie)
    A->>T: read the messages, learn the vocabulary
    T-->>A: y, X, K
    A->>E: rezolva(K, y, parametri, la_generatie)
    loop each generation
        E-->>F: la_generatie(number, fitness)
    end
    E-->>A: alfa, istoric
    A->>M: calculeaza_model(alfa, X, y, vectorizator, C)
    M-->>A: the model
    A-->>F: the model, the history and the metrics
```

The matrix K is calculated one time, before the evolutionary algorithm. The command `python -m gatekeep.antreneaza`
saves the model in `model.json`. A model that is trained in the app is used only until the app closes.

`rezolva` receives the function `la_generatie` and calls it after each generation. Thus it can report progress and does
not depend on the desktop app.

In the app, `la_generatie` adds the new value to the plot and calls `update()` from Tkinter. Thus the window stays
responsive during training. The plot is drawn again every 5 generations, because drawing takes time.

## One generation of the algorithm

```mermaid
flowchart LR
    P[population] --> S[tournament selection, size 2]
    S --> I[arithmetic crossover]
    I --> U[mutation]
    U --> J[repair]
    J --> F[fitness]
    F --> N[new population]
    P -->|elitism, the best individual| N
```

| Parameter | Field of `Parametri` | Default value |
|---|---|---|
| population | `populatie` | 50 individuals |
| generations | `generatii` | 100 |
| crossover probability, for each pair | `incrucisare` | 0.9 |
| mutation probability, for each gene | `mutatie` | 0.1 |
| mutation type | `fel_mutatie` | `"resetare"` (reset) or `"gaussiana"` (Gaussian) |
| C | `C` | 1 |
| seed | `samanta` | 0 |

The repair step comes after mutation and before the fitness calculation. Thus the algorithm compares only solutions
that obey the constraints.

## How a message is checked

1. `curata` splits the message into words.
2. `transforma` calculates the vector x, with the vocabulary and the idf values of the model.
3. `scor` calculates `w · x + b`.
4. `e_atac` returns true for a score of 0 or more.

A message with no vocabulary word has a zero vector, and its score would be b. The model has no information about the
message, so the program classifies it as normal.

## File formats

**`date/antrenare.csv` and `date/test.csv`** have the columns `text` and `label`, in UTF-8. Label 1 means attack, and 0
means normal message.

**`date/generat.csv` and `date/generat-ro.csv`** have one more column, `kind`. The [dataset reference](dataset.md)
gives its values.

**`model.json`** has the structure below. The example has only two words, and the values are illustrative:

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

`versiune` is the format version and `antrenat` is the training date. The lists `vocabular`, `idf` and `w` have the
same length and the same order.

## Error handling

| Situation | Behaviour |
|---|---|
| `model.json` has a different version, or lists of different lengths | `incarca_model` refuses the file and gives the reason |
| all the multipliers are 0 | `calculeaza_model` stops, because there are no support vectors |
| one class has the multiplier sum 0 | `ajusteaza` sets 0 everywhere |
| the model predicts no attack | `metrici` gives the precision 0, with no division by zero |
| a parameter in the app is not valid | training does not start, and a message shows the problem |
| training stops with an error | the app shows the error and stays open |
| the window closes during training | `porneste` stops with no message, because there is no window to write to |
