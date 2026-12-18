# Design decisions

This page gives the reason for each main decision. It is the English version of the section "Decizii" of
[`docs/proiectare.md`](../proiectare.md). The modules and the data are in the [module reference](../reference/modules.md).

**The linear kernel.** With it, we can calculate w explicitly and show how much each word adds to the verdict. The
disadvantage is that we do not get non-linear boundaries.

**The 500-word vocabulary.** It keeps the model small, but it loses the rare words.

**A repair step in place of a penalty in the fitness.** Each individual that is evaluated is a valid solution. The cost
is one more calculation for each child. The procedure is ours. It does not follow section V.C of the article from the
project requirements, because we did not have access to the article.

**A fixed seed for the random generator.** The results can be reproduced. One run does not show how much the results
change, so the experiments use three seeds.

**scikit-learn only for the comparison.** TF-IDF, the evolutionary algorithm and the classification are written in the
project. The scikit-learn solution shows how near the evolutionary algorithm gets to the optimum.

**Romanian names in the code.** The team wrote and presented the code in Romanian, for a course in Romanian. The names
stay as they were presented. The [glossary](../reference/glossary.md) translates them.
