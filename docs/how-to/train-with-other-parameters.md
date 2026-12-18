# How to train with other parameters

Use this guide to train a model with a different population, number of generations, mutation or C. The
[module reference](../reference/modules.md) lists the parameters and their default values.

## In the desktop app

1. Start the app: `python -m gatekeep.aplicatie`.
2. Change the values on the left. The [glossary](../reference/glossary.md) translates the labels.
3. Push `Antrenează` (Train).

The app uses the new model until it closes. It does not write `model.json`.

## From Python

Use this method to keep the model in a file.

```python
from gatekeep.antreneaza import antreneaza
from gatekeep.evolutiv import Parametri
from gatekeep.model import salveaza_model

r = antreneaza(Parametri(generatii=300, fel_mutatie="gaussiana", samanta=1))
print("fitness", round(r["istoric"][-1], 2))
print("training accuracy", round(r["antrenare"]["acuratete"], 3))
print("test accuracy", round(r["test"]["acuratete"], 3))
salveaza_model(r["model"], "my-model.json")
```

```text
fitness 60.83
training accuracy 0.979
test accuracy 0.873
```

Run the script from the root folder of the repository.

## To replace the model of the repository

Do not save your model directly as `model.json`. The test `teste/test_legarea.py` compares `model.json` with the scores
in `teste/exemple.json`, and it would fail.

1. Change the line `FINALI = Parametri(...)` in `gatekeep/antreneaza.py`.
2. Run `python -m gatekeep.antreneaza`. The command writes `model.json` and `teste/exemple.json` together.
3. Run `python -m unittest discover -s teste`.
