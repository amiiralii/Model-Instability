# RQ1 · The problem

**Do repeated runs give the same recommendations?** Section 4.1 and [Figure 4](../docs/figures/results/figure-04.png) examine variation in the quality of the final recommendation.

[main.py](main.py) shuffles each dataset with seeds 0 through 19. Each run uses one half for acquisition and the other as a candidate pool. The initial configuration requests 20 labels, uses Xploit, sets minimum leaf size to 2 and uses entropy for categorical splits. It evaluates the ten highest-ranked candidates and records the best observed win score.

For each dataset, divide the sample SD of the 20 scores by the SD of win scores over the full dataset. The thresholds are descriptive.

| SD ratio | Below | At or above |
|---|---:|---:|
| 0.35 | 52 | 75 |
| 0.50 | 75 | 52 |

[Individual files](results/) contain the 20 scores, their summary statistics and the dataset SD. The [combined CSV](results/aggregates/aggregated.csv) preserves each score list in one field. The stored median column selects the upper middle sorted score. The implementation scales win scores by the dataset mean distance minus its minimum and truncates to integers.

Run from the repository root with `python3 RQ1/main.py data/optimize/misc/auto93.csv`. Use `bash runners/run.sh RQ1` to replace the full baseline results. The initial run series paired with the refined configuration is stored separately under [RQ2](../RQ2/README.md).
