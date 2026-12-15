# RQ2 · Individual factor experiments

These are the four experiments in Table 3 and [Figure 5](../../docs/figures/results/figure-05.png). The combined comparison uses [Table 4 settings](../README.md).

| Factor | Treatments | Saved dataset files |
|---|---|---|
| [Labeling budget](signal-strength.py) | 10, 20, 50, 100, 200 | [125](signal-strength/) |
| [Acquisition strategy](sampling-strategy.py) | Near, random, Xploit, Bore, Adapt, Xplor | [127](sampling-strategy/) |
| [Minimum leaf size](model-complexity.py) | 1, 3, 5, 7, 9 | [127](model-complexity/) |
| [Categorical split criterion](math-instability.py) | Gini, entropy | [127](math-instability/) |

The saved splitting scores favor Gini on 15 of 19 categorical-only datasets. The two treatments tie on all 38 numeric-only datasets.

Run from the repository root. The budget script writes a file in the specified directory. The other scripts print CSV to standard output.

```sh
python3 RQ2/factors/signal-strength.py data/optimize/misc/auto93.csv /tmp/ezr-budget
python3 RQ2/factors/sampling-strategy.py data/optimize/misc/auto93.csv
python3 RQ2/factors/model-complexity.py data/optimize/misc/auto93.csv
python3 RQ2/factors/math-instability.py data/optimize/misc/auto93.csv
```

## Reading the saved experiments

Each directory includes per-dataset records and an `aggregates/` directory. Performance uses error against the best holdout candidate, with lower error preferred. These scripts use KS confidence 0.90, a Cliff's delta cutoff of 0.28 and a mean gap of 0.35 times the pooled SD. The combined comparison uses different settings.

The historical `best_stability` fields count case-level selections. The budget script ranks negated predicted scores, while the other three rank individual prediction SDs and allocate 100 slots even for shorter test sets. These counts differ from the separate threshold agreement field. Use the [fixed-holdout study](../agreement.py) for the paper's pooled TAAM counts.

The original budget export ended filenames at the first period. Several feature-model names collided, leaving 125 distinct saved files. The script now preserves decimal points for future runs. The original files remain as collected.
