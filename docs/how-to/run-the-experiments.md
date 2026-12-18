# How to run the experiments

Use this guide to run the experiments of the evolutionary algorithm again, or to add a configuration. The results of
the team are on the page [The theory and the evolutionary algorithm](../explanation/theory-and-algorithm.md).

## Run the experiments

```bash
python -m gatekeep.experimente
```

The command runs 3 configurations with 3 seeds each, which is 9 runs. In the results of the team, the 9 searches took about
11 seconds in total. The command prints the mean final fitness of each configuration and the best configuration.

The command writes two files again:

- `documentatie/experimente.csv`, with one row for each run
- `documentatie/fitness.png`, with the mean fitness for each generation

The seeds are fixed, so the fitness and the accuracy columns are the same on each run. Only the column `timp_secunde`
(time in seconds) changes. To get the files of the repository back, run `git restore documentatie/`.

## Add a configuration

1. Open `gatekeep/experimente.py`.
2. Add a row to the list `CONFIGURATII`. Each row has a name, the number of generations and the mutation type:

   ```python
   CONFIGURATII = [
       ("din curs", 100, "resetare"),
       ("mai lungă", 1000, "resetare"),
       ("gaussiană", 1000, "gaussiana"),
       ("gaussiană lungă", 3000, "gaussiana"),
   ]
   ```

3. Run the command again. The plot gets one more line.

The mutation type is `"resetare"` (reset) or `"gaussiana"` (Gaussian). To change the seeds, change the list `SEMINTE`.
