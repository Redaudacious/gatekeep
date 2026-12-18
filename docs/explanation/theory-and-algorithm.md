# The theory and the evolutionary algorithm

Author: Cosmin. This page is the English version of
[`documentatie/2-teoria-si-algoritmul.md`](../../documentatie/2-teoria-si-algoritmul.md).

## 1. The SVM classifier

Gatekeep separates the messages into two classes: attack, with the label +1, and normal message, with the label −1.
The classifier is a support vector machine (SVM). On the page [The problem and the data](problem-and-data.md), each
message becomes a TF-IDF vector (term frequency–inverse document frequency).

The boundary between the two classes is a hyperplane. Its equation is `w · x + b = 0`, where w is the normal vector and
b is the bias. The vector x is the message to classify.

The margin is the distance from the boundary to the nearest message of each class. We want the margin to be as large as
possible. A boundary that is far from the two classes has more room for error on new messages.

The support vectors are the messages that are on the margin or inside it. In the dual form, they are exactly the
messages with the multiplier αᵢ > 0. Only they decide the boundary. A message with αᵢ = 0 has no effect on the
boundary.

The parameter C sets how much the errors are permitted. A small C gives a wider margin and accepts some errors. A large
C penalizes each error.

## 2. The dual problem

The dual problem asks for the maximum of this function:

```text
W(α) = Σ αᵢ − ½ Σᵢ Σⱼ αᵢ αⱼ yᵢ yⱼ K[i][j]
```

- `αᵢ` is the multiplier of the message i. It shows how much the message i counts for the boundary.
- `yᵢ` is the label of the message i: +1 for an attack and −1 for a normal message.
- `K[i][j]` is the dot product of the messages i and j, which is their similarity. The matrix K is calculated one time
  from X, as [The problem and the data](problem-and-data.md) shows.

The first term, Σ αᵢ, increases when the multipliers increase. The second term decreases W when two large multipliers
belong to similar messages of the same class. For similar messages of different classes, yᵢ yⱼ = −1. Then the term has
the opposite sign and increases W.

The dual problem has two constraints:

- `0 ≤ αᵢ ≤ C`: each multiplier is not negative and has the upper limit C. C is the penalty for errors. When a
  hyperplane cannot separate the classes, W would increase without limit if the upper limit did not exist.
- `Σ αᵢ yᵢ = 0`: the sum of the multipliers of the class +1 is equal to the sum of the multipliers of the class −1. The
  constraint comes from the derivative of the Lagrangian with respect to b, which must be 0. Without it, α would no
  longer correspond to a hyperplane with the bias b.

The dual form is a good fit for us because it depends only on K and on the labels. It does not depend on the
individual vectors. The search with an evolutionary algorithm must stop the solutions that go out of the interval and
those that do not obey the sum.

## 3. The evolutionary algorithm

A chromosome is the vector α, with 290 real values. It has one multiplier for each training message. A chromosome is an
individual. The population has 50 individuals. The first population is random, and each individual has the same length.
The fitness of an individual is W(α). A larger value means a better individual.

In each generation, the algorithm does five steps:

1. Tournament selection takes two different individuals at random. The parent is the one with the larger fitness. The
   weakest individual has a smaller chance to reproduce.
2. Arithmetic crossover has the probability 0.9. Two parents make one child with the formula
   `child = a · parent1 + (1 − a) · parent2`. The coefficient `a` is one uniform number between 0 and 1, for the full
   chromosome.
3. Mutation has the probability 0.1 for each gene. With reset mutation, the gene gets a uniform value in [0, C]. With
   Gaussian mutation, the gene gets normal noise with the standard deviation `0.1 · C`.
4. The repair step clips the child to [0, C] and balances the classes. Thus the child obeys the SVM constraints.
5. Elitism moves the best individual of the previous generation, unchanged, into the next generation. Thus the best
   fitness never decreases.

The search stops after the selected number of generations. My analogy is reproduction with natural selection. The best
individuals reproduce. The children mix the traits of the parents and get small random changes. The best individual
stays in the next generation.

The table shows the default parameters of the class `Parametri`.

| Parameter | Default value |
|---|---|
| population | 50 |
| generations | 100 |
| crossover probability | 0.9 |
| mutation probability | 0.1 |
| mutation type | reset |
| C | 1 |
| seed | 0 |

## 4. The repair of the constraints

Our repair step has an example with four values: `α = (0.5, 2, 0.2, −1)`, `y = (+1, +1, −1, −1)` and `C = 1`. It works
in four steps.

1. We clip each α to the interval [0, C]. The vector becomes (0.5, 1, 0.2, 0). The value 2 becomes 1, and the value −1
   becomes 0.
2. We calculate the sum of the multipliers for each class. The class +1 has 0.5 + 1 = 1.5, and the class −1 has
   0.2 + 0 = 0.2.
3. The sums are not equal. The class with the larger sum is multiplied by the ratio of the small sum to the large sum,
   which is 0.2 / 1.5. The result is (0.5 · 0.2/1.5, 1 · 0.2/1.5, 0.2, 0), which is (0.0667, 0.1333, 0.2, 0).
4. The result has all the values between 0 and C, and the sum Σ αᵢ yᵢ = 0. If a class has the sum 0, the classes cannot
   be balanced. Then the function returns 0 for all the values.

The team made this repair step. It does not follow section V.C of the article from the project requirements, because
the team did not have access to the text of the article. The repair step satisfies only the constraints of the dual
problem. It does not guarantee that it is the best method. The example shows how a value that is too large or negative
comes back into the interval.

**The function `ajusteaza`** from `gatekeep/evolutiv.py`:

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

`np.clip` clips all the values to the interval [0, C]. Then the code adds the multipliers of the class +1 and those of
the class −1 separately. If one of the sums is 0, the classes cannot be balanced, so the function returns a vector of
zeros. In the other cases, the code decreases the class with the larger sum in proportion. The function does not change
the vector that it receives, because `np.clip` makes a new vector.

## 5. The loop in `rezolva`

**The main loop** of the function `rezolva`:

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

At the start of each generation, the code finds the best individual with `cel_mai_bun`. It copies this individual into
the list `noua`. This is where elitism occurs. The list `valori` keeps the fitness of each individual of the current
population. The list `valori_noi` keeps the fitness of each child. Then the `while` loop fills the new population up to
50 individuals.

Each child gets two parents from `selecteaza`. With the probability from `Parametri`, `incruciseaza` makes the child.
If not, the child stays the first parent. Mutation is next: `muta_gaussian` for the type "gaussiana", and
`muta_prin_resetare` in the other cases.

The code calls `ajusteaza` before `fitness`. Thus each child obeys the constraints when it is evaluated. When the list
is full, the new population replaces the old one. The code keeps the best fitness in `istoric` and reports the
generation through `la_generatie`.

## 6. The experiments

I ran three configurations, each with three seeds. The table has all the 9 runs from
[`documentatie/experimente.csv`](../../documentatie/experimente.csv), rounded to two decimals.

| Configuration | Generations | Mutation type | Mutation | Seed | Final fitness | Training accuracy | Test accuracy | Time (s) |
|---|---|---|---|---|---|---|---|---|
| from the course (`din curs`) | 100 | reset | 0.1 | 0 | 47.25 | 97.59% | 88.89% | 0.22 |
| from the course | 100 | reset | 0.1 | 1 | 46.29 | 96.90% | 87.30% | 0.18 |
| from the course | 100 | reset | 0.1 | 2 | 45.69 | 96.55% | 87.30% | 0.18 |
| longer (`mai lungă`) | 1000 | reset | 0.1 | 0 | 50.14 | 96.55% | 85.71% | 1.76 |
| longer | 1000 | reset | 0.1 | 1 | 50.72 | 96.55% | 85.71% | 1.76 |
| longer | 1000 | reset | 0.1 | 2 | 49.56 | 95.86% | 85.71% | 1.76 |
| Gaussian (`gaussiană`) | 1000 | Gaussian | 0.1 | 0 | 67.25 | 97.93% | 88.89% | 1.80 |
| Gaussian | 1000 | Gaussian | 0.1 | 1 | 67.73 | 98.28% | 85.71% | 1.83 |
| Gaussian | 1000 | Gaussian | 0.1 | 2 | 67.41 | 98.28% | 88.89% | 1.85 |

![The mean fitness for each generation. The legend uses the Romanian names of the configurations.](../../documentatie/fitness.png)

The mean final fitness is 46.41 for "from the course", 50.14 for "longer" and 67.47 for "Gaussian". The times are
0.18–0.22 s for "from the course", 1.75–1.76 s for "longer" and 1.80–1.85 s for "Gaussian". With reset mutation, almost
ten times more time gives a small increase in fitness, from 46.41 to 50.14. With Gaussian mutation, the same time gives
67.47.

On the plot, each line is the mean of the three seeds. The horizontal axis is the generation, and the vertical axis is
the mean fitness. All three lines increase quickly at the start, and then the gain decreases. The line "from the
course" is thicker and is on top. It uses the same seeds and the same mutation as "longer". Thus the first 100
generations of the two are identical. "Longer" continues the line "from the course" up to generation 1000 and goes
slightly higher. The line "Gaussian" goes much higher.

Here, Gaussian mutation gave the best fitness. It changes the genes by a small quantity around their current value.
More generations with reset mutation help, but much less. Mihai used the parameters of the Gaussian configuration for
the final model, as [`documentatie/antrenarea.txt`](../../documentatie/antrenarea.txt) shows.

The main results are on the training messages. The test results are additional. The training accuracy is between
95.86% and 98.28%. The test accuracy is between 85.71% and 88.89%, and it changes little because the test set is small.
The training accuracy does not increase strictly with the fitness across all the configurations. For example, "longer"
has a larger fitness than "from the course", but its training accuracy is not larger. Thus a large fitness alone does
not guarantee a larger accuracy.

## References

1. Lecture 4 of the Artificial Intelligence course, about evolutionary algorithms.
2. Lecture 12 of the Artificial Intelligence course, about SVMs.
