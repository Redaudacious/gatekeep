"""Metricile și comparația cu scikit-learn. Partea lui Mihai."""

import numpy as np
from sklearn.svm import SVC


def metrici(y, prezis):
    """Compară etichetele adevărate (y) cu cele prezise. 1 înseamnă atac, -1 înseamnă mesaj normal."""
    tp = 0  # atacuri găsite
    fp = 0  # alarme false
    fn = 0  # atacuri scăpate
    tn = 0  # mesaje normale recunoscute
    for i in range(len(y)):
        if y[i] == 1 and prezis[i] == 1:
            tp += 1
        elif y[i] == -1 and prezis[i] == 1:
            fp += 1
        elif y[i] == 1 and prezis[i] == -1:
            fn += 1
        else:
            tn += 1

    acuratete = (tp + tn) / len(y)
    precizie = 0
    if tp + fp > 0:
        precizie = tp / (tp + fp)
    recall = 0
    if tp + fn > 0:
        recall = tp / (tp + fn)

    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "acuratete": acuratete,
        "precizie": precizie,
        "recall": recall,
    }


def compara(X, y, C):
    """Antrenează SVM-ul din scikit-learn pe aceleași date. Întoarce metricile lui și valoarea optimă a lui W."""
    svm = SVC(kernel="linear", C=C)
    svm.fit(X, y)
    rezultat = metrici(y, svm.predict(X))

    # dual_coef_ conține alfa[i] * y[i]. y[i] este 1 sau -1, deci modulul este chiar alfa[i].
    suma_alfa = np.sum(np.abs(svm.dual_coef_))
    w = svm.coef_[0]
    rezultat["fitness"] = float(suma_alfa - np.dot(w, w) / 2)
    return rezultat
