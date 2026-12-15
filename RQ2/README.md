# RQ2 · Drivers and cost

**Which configuration choices affect performance stability, and does a more stable setting worsen recommendation quality?**

Section 4.2 first varies [one factor at a time](factors/README.md) (Table 3 and Figure 5), then compares the two complete configurations below (Table 4 and Figure 6).

| Setting | Initial | Refined |
|---|---|---|
| Requested training labels | 20 | 50 |
| Acquisition | Xploit | Near |
| Minimum leaf size | 2 | 3 |
| Categorical split criterion | Entropy | Gini |
| Final candidate evaluations | 10 | 10 |

Numeric splits use SD in both settings. The nominal totals are 30 and 60 labels. Small training pools may limit acquisition. The combined comparison changes all four settings together.

## Recommendation quality and variability

[main.py](main.py) uses the same split for both settings within each of 20 seeds. [Results by dataset](results/aggregates/aggregated.csv) give the upper middle win score, sample SD and top-group membership for each setting.

| Change in recommendation SD | Datasets | Share |
|---|---:|---:|
| Lower | 87 | 68.5% |
| Equal at saved precision | 6 | 4.7% |
| Higher | 34 | 26.8% |

Across 127 datasets, mean SD fell from 15.88 to 12.55. The relative decrease is 20.96%, computed as one minus the refined mean divided by the initial mean. Among the 87 improvements, the mean of individual percentage decreases was 36.1%.

The refined configuration ranked first alone on 55 datasets and shared first place on 64, for 119 of 127 (93.7%). The initial configuration ranked first alone on eight. The [ranking code](../tools/stats.py) orders treatments by mean win score with higher scores preferred. For these two treatments, it separates means more than 0.01 apart if either the KS distance exceeds its cutoff (nominal alpha 0.05) or absolute Cliff's delta exceeds 0.195.

**Ranking provenance.** The original saved flags used the lower-is-better ordering from commit `3ff4f20`. Commit `33bf970` corrected the code to use `reverse=True`. For exactly two treatments, reversing the order exchanges the sole winner and preserves every tie because the separation tests are symmetric. We applied that correction to the stored flags. The medians and SDs are unchanged. This is a correction to derived rankings, not a fresh run of all models.

## Prediction agreement

[agreement.py](agreement.py) reserves a fixed set of up to 100 cases per dataset, shared by both settings and excluded from training. Each of 20 models predicts the same cases on a common distance-to-heaven scale. A case agrees when its prediction SD is strictly below alpha times the dataset SD. The tolerance-aware agreement measure (TAAM) is the fraction of agreeing cases, expressed as a percentage.

[Figure 9](../docs/figures/results/figure-09.png) pools **12,554 cases**. At alpha 0.35, agreement rose from 1,329 (10.6%) to 2,910 (23.2%). At 1.00 it rose from 11,167 (89.0%) to 12,125 (96.6%). [All nine thresholds](results-agreement/aggregates/aggregated.csv) favor refinement. Individual files store percentages and the aggregate stores counts.

Run `python3 RQ2/main.py data/optimize/misc/auto93.csv` to print recommendations or `python3 RQ2/agreement.py data/optimize/misc/auto93.csv` to replace that dataset's TAAM file. See the [batch commands](../README.md) for full runs.
