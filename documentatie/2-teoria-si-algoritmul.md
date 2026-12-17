# Teoria și algoritmul evolutiv

Autor: Cosmin

## 1. Clasificatorul SVM

Paznicul desparte mesajele în două clase: atac, cu eticheta +1, și mesaj normal, cu eticheta −1. Clasificatorul este un
SVM (Support Vector Machine). În capitolul 1, fiecare mesaj devine un vector TF-IDF (Term Frequency–Inverse Document
Frequency).

Granița dintre cele două clase este un hiperplan. Ecuația lui este `w · x + b = 0`, unde w este vectorul normal și b este
pragul. Vectorul x este mesajul de clasificat.

Marginea este distanța de la graniță până la cel mai apropiat mesaj din fiecare clasă. Dorim o margine cât mai mare. O
graniță care stă departe de ambele clase are mai mult loc de eroare pe mesaje noi.

Vectorii suport (support vector) sunt mesajele care stau pe margine sau în interiorul marginii. În forma duală, ei sunt
exact mesajele cu multiplicatorul αᵢ > 0. Numai ei decid granița. Un mesaj cu αᵢ = 0 nu influențează granița.

Parametrul C spune cât de mult sunt permise greșelile. Un C mic dă o margine mai lată și acceptă câteva greșeli. Un C mare
pedepsește orice greșeală.

## 2. Problema duală

Problema duală (dual problem) cere maximizarea funcției:

```text
W(α) = Σ αᵢ − ½ Σᵢ Σⱼ αᵢ αⱼ yᵢ yⱼ K[i][j]
```

- `αᵢ` este multiplicatorul mesajului i. El arată cât de mult contează mesajul i pentru graniță.
- `yᵢ` este eticheta mesajului i: +1 pentru atac și −1 pentru mesaj normal.
- `K[i][j]` este produsul scalar dintre mesajele i și j, adică asemănarea lor. Matricea K se calculează o dată din X, cum
  arată capitolul 1.

Primul termen, Σ αᵢ, crește când multiplicatorii cresc. Al doilea termen scade W când doi multiplicatori mari apar la
mesaje asemănătoare din aceeași clasă. Pentru mesaje asemănătoare din clase diferite, yᵢ yⱼ = −1. Atunci termenul are
semn schimbat și crește W.

Problema duală are două constrângeri:

- `0 ≤ αᵢ ≤ C`: fiecare multiplicator este nenegativ și limitat de C. Fără limita de sus, W ar crește la nesfârșit. C este
  penalizarea greșelilor.
- `Σ αᵢ yᵢ = 0`: suma multiplicatorilor clasei +1 este egală cu suma multiplicatorilor clasei −1. Așa cele două clase se
  echilibrează, iar w și b rămân corecte. Fără ea, W tot ar crește nemărginit.

Forma duală este potrivită pentru noi fiindcă depinde numai de K și de etichete. Ea nu depinde de vectorii individuali.
Căutarea prin algoritm evolutiv trebuie să oprească soluțiile care ies din interval și cele care nu respectă suma.

## 3. Algoritmul evolutiv

Un cromozom este vectorul α, cu 290 de valori reale. El are câte un multiplicator pentru fiecare mesaj de antrenare. Un
cromozom este un individ. Populația are 50 de indivizi. Populația de la început se naște aleatoriu, iar fiecare individ are
aceeași lungime. Fitness-ul unui individ este W(α). Cu cât valoarea este mai mare, cu atât individul este mai bun.

La fiecare generație, algoritmul face cinci pași:

1. Selecția prin competiție (tournament selection) ia la întâmplare doi indivizi diferiți. Părintele este cel cu fitness-ul
   mai mare. Cel mai slab individ are șanse mai mici să se reproducă.
2. Încrucișarea (crossover) aritmetică are probabilitatea 0,9. Din doi părinți se face un copil după formula
   `copil = a · părinte1 + (1 − a) · părinte2`. Coeficientul `a` este un singur număr uniform între 0 și 1, pentru tot
   cromozomul.
3. Mutația (mutation) are probabilitatea 0,1 pe fiecare genă. La resetare, gena primește o valoare uniformă în [0, C]. La
   mutația gaussiană, genei i se adaugă un zgomot normal cu deviația `0,1 · C`.
4. Ajustarea taie copilul la [0, C] și echilibrează clasele. Copilul respectă astfel constrângerile SVM.
5. Elitismul (elitism) trece cel mai bun individ din generația anterioară neschimbat în generația următoare. De aceea,
   fitness-ul cel mai bun nu scade niciodată.

Oprirea se face după numărul de generații ales. Analogia mea este o reproducere cu selecție naturală. Cei mai buni indivizi
se reproduc, urmașii amestecă trăsăturile părinților și primesc schimbări mici la întâmplare. Cel mai bun rămâne în
generația următoare.

Parametrii de pornire din clasa `Parametri` sunt în tabelul de mai jos.

| Parametrul | Valoarea de pornire |
|---|---|
| populația | 50 |
| generațiile | 100 |
| probabilitatea încrucișării | 0,9 |
| probabilitatea mutației | 0,1 |
| felul mutației | resetare |
| C | 1 |
| sămânța | 0 |

## 4. Ajustarea constrângerilor

Ajustarea noastră are exemplul cu patru valori: `α = (0,5, 2, 0,2, −1)`, `y = (+1, +1, −1, −1)` și `C = 1`. Ea lucrează
în patru pași.

1. Tăiem fiecare α la intervalul [0, C]. Vectorul devine (0,5, 1, 0,2, 0). Valoarea 2 devine 1, iar valoarea −1 devine 0.
2. Calculăm suma multiplicatorilor pentru fiecare clasă. Clasa +1 are 0,5 + 1 = 1,5, iar clasa −1 are 0,2 + 0 = 0,2.
3. Sumele nu sunt egale. Clasa cu suma mai mare se înmulțește cu raportul dintre suma mică și suma mare, adică 0,2 / 1,5.
   Rezultatul este (0,5 · 0,2/1,5, 1 · 0,2/1,5, 0,2, 0), adică (0,0667, 0,1333, 0,2, 0).
4. Rezultatul are toate valorile între 0 și C și suma Σ αᵢ yᵢ = 0. Dacă o clasă are suma 0, nu se poate echilibra. Atunci
   funcția întoarce toate valorile 0.

Ajustarea este făcută de echipă. Ea nu urmează secțiunea V.C a articolului din cerințe, fiindcă echipa nu a avut acces la
textul articolului. Ajustarea satisface numai constrângerile problemei duale. Ea nu garantează că este cea mai bună cale.
Exemplul arată cum o valoare prea mare sau negativă ajunge în interval.

**Funcția `ajusteaza`** din `gatekeep/evolutiv.py`:

```python
def ajusteaza(alfa: np.ndarray, y: np.ndarray, C: float) -> np.ndarray:
    """Întoarce un vector nou, cu 0 <= alfa <= C și suma alfa * y egală cu 0."""
    a = np.clip(np.asarray(alfa, dtype=float), 0.0, C)
    suma_plus = float(np.sum(a[y > 0]))
    suma_minus = float(np.sum(a[y < 0]))
    if suma_plus == 0 or suma_minus == 0:
        return np.zeros_like(a)
    if suma_plus > suma_minus:
        a[y > 0] *= suma_minus / suma_plus
    else:
        a[y < 0] *= suma_plus / suma_minus
    return a
```

`np.clip` taie toate valorile la intervalul [0, C]. Apoi codul adună separat multiplicatorii clasei +1 și ai clasei −1.
Dacă una dintre sume este 0, nu se poate echilibra, deci funcția întoarce un vector de zerouri. În celelalte cazuri, codul
micșorează proporțional clasa cu suma mai mare. Funcția nu schimbă vectorul primit, fiindcă `np.clip` face un vector nou.

## 5. Bucla din `rezolva`

**Bucla principală** din funcția `rezolva`:

```python
    for numar in range(1, parametri.generatii + 1):
        alfa_bun, valoare_buna = cel_mai_bun(populatie, valori)
        noua = [alfa_bun.copy()]  # elitism: cel mai bun individ trece neschimbat
        valori_noi = [valoare_buna]

        while len(noua) < parametri.populatie:
            parinte1 = selecteaza(populatie, valori, rng)
            parinte2 = selecteaza(populatie, valori, rng)
            if rng.random() < parametri.incrucisare:
                copil = incruciseaza(parinte1, parinte2, rng)
            else:
                copil = parinte1
            if parametri.fel_mutatie == "gaussiana":
                copil = muta_gaussian(copil, parametri.C, parametri.mutatie, rng)
            else:
                copil = muta_prin_resetare(copil, parametri.C, parametri.mutatie, rng)
            copil = ajusteaza(copil, y, parametri.C)
            noua.append(copil)
            valori_noi.append(fitness(copil, K, y))

        populatie, valori = noua, valori_noi
        alfa_bun, valoare_buna = cel_mai_bun(populatie, valori)
        istoric.append(valoare_buna)
        if la_generatie is not None:
            la_generatie(numar, valoare_buna)
```

La începutul fiecărei generații, codul găsește cel mai bun individ cu `cel_mai_bun`. El copiază acest individ în lista
`noua`. Aici apare elitismul. Lista `valori` păstrează fitness-ul fiecărui individ din populația curentă. Lista `valori_noi`
păstrează fitness-ul fiecărui copil. Apoi `while` umple populația nouă până la 50 de indivizi.

Fiecare copil primește doi părinți prin `selecteaza`. Cu probabilitatea din `Parametri`, copilul se face prin `incruciseaza`.
Altfel, copilul rămâne primul părinte. Urmează mutația: `muta_gaussian` la felul „gaussiana”, iar `muta_prin_resetare` în
celelalte cazuri.

Codul apelează `ajusteaza` înainte de `fitness`. Astfel, fiecare copil respectă constrângerile când este evaluat. După ce
lista este plină, populația veche este înlocuită. Codul păstrează cel mai bun fitness în `istoric` și anunță generația prin
`la_generatie`.

## 6. Experimentele

Am rulat trei configurații, fiecare cu trei semințe. Tabelul are toate cele 9 rulări din `documentatie/experimente.csv`.
Tabelul are cifrele exacte din fișier, fără rotunjire.

| Configurația | Generații | Felul mutației | Mutația | Sămânța | Fitness final | Acuratețea pe antrenare | Acuratețea pe test | Timpul (s) |
|---|---|---|---|---|---|---|---|---|
| din curs | 100 | resetare | 0.1 | 0 | 47.24643249120641 | 0.9758620689655172 | 0.8888888888888888 | 0.22029015900079685 |
| din curs | 100 | resetare | 0.1 | 1 | 46.29143874597594 | 0.9689655172413794 | 0.873015873015873 | 0.17814387700127554 |
| din curs | 100 | resetare | 0.1 | 2 | 45.68900769234023 | 0.9655172413793104 | 0.873015873015873 | 0.1767965250000998 |
| mai lungă | 1000 | resetare | 0.1 | 0 | 50.139084622400226 | 0.9655172413793104 | 0.8571428571428571 | 1.7554417479987023 |
| mai lungă | 1000 | resetare | 0.1 | 1 | 50.722050558316646 | 0.9655172413793104 | 0.8571428571428571 | 1.7619298529989464 |
| mai lungă | 1000 | resetare | 0.1 | 2 | 49.555592488228136 | 0.9586206896551724 | 0.8571428571428571 | 1.7552739330003533 |
| gaussiană | 1000 | gaussiana | 0.1 | 0 | 67.25405896918105 | 0.9793103448275862 | 0.8888888888888888 | 1.804086238000309 |
| gaussiană | 1000 | gaussiana | 0.1 | 1 | 67.7300130197043 | 0.9827586206896551 | 0.8571428571428571 | 1.8295075579990225 |
| gaussiană | 1000 | gaussiana | 0.1 | 2 | 67.41333418651152 | 0.9827586206896551 | 0.8888888888888888 | 1.8545578729990666 |

![Fitness-ul mediu pe generații](fitness.png)

Pe cele trei configurații, fitness-ul mediu final este 46.40895964317419 pentru „din curs”, 50.138909222981674 pentru „mai
lungă” și 67.46580205846563 pentru „gaussiană”. Timpii sunt 0,18–0,22 s pentru „din curs”, 1,75–1,76 s pentru „mai lungă”
și 1,80–1,85 s pentru „gaussiană”. Aproape zece ori mai mult timp aduce aici un câștig mic de fitness.

Pe grafic, fiecare linie este media celor trei semințe. Axa orizontală este generația, iar axa verticală este fitness-ul
mediu. Toate cele trei linii cresc repede la început, iar apoi câștigul scade. Linia „din curs” se oprește la generația
100. Linia „mai lungă” urcă puțin peste ea. Linia „gaussiană” urcă mult mai sus.

Aici, mutația gaussiană a dat cel mai bun fitness. Ea schimbă genele puțin în jurul valorii curente. Mai multe generații cu
resetare ajută, dar mult mai puțin. Mihai a luat parametrii configurației gaussiane pentru modelul final, cum arată
`documentatie/antrenarea.txt`.

Rezultatele principale sunt pe mesajele de antrenare, iar cele de test sunt în plus. Acuratețea pe antrenare este între
95,86% și 98,28%. Acuratețea pe test este între 85,71% și 88,89% și variază puțin, fiindcă setul de test e mic. Acuratețea pe antrenare nu crește strict cu fitness-ul între toate configurațiile. De exemplu, „mai lungă” are fitness mai
mare decât „din curs”, dar acuratețea pe antrenare nu este mai mare. Astfel, fitness-ul mare nu garantează singur o acuratețe
mai mare.

## Bibliografie

1. Cursul 4 de Inteligența artificială, despre algoritmi evolutivi.
2. Cursul 12 de Inteligența artificială, despre SVM.
