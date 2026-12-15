# RQ3 · What remains

**To what extent does instability persist across configurations and model families?**

Section 4.3 distinguishes the similarity of tree structures, the variation in final recommendation quality and agreement on common test inputs.

- [Figures 1 and 7](../docs/figures/results/trees.txt) show example trees for COC1000 under initial and refined settings.
- [Figure 8](../docs/figures/results/figure-08.png) shows little change in depth-weighted Jaccard similarity across the 20 trees per setting.
- [Figure 10](../docs/figures/results/figure-10.png) shows that datasets with similar recommendation SDs can have very different prediction agreement.
- [Figure 11](../docs/figures/results/figure-11.png) compares EZR, HDBSCAN, CURE and KMeans. The three alternatives did not consistently improve stability.

## Reproduce Figure 10

Run from the repository root after installing [requirements](../requirements.txt).

```sh
python3 RQ3/aggregate_refined.py
python3 RQ3/taam_vs_std.py
```

The first command joins the [recommendation](../RQ2/results/) and [agreement](../RQ2/results-agreement/) files by dataset name. The [joined CSV](results/refined_agreement_std.csv) has one row per dataset. The second command writes the same points sorted by SD and a scatter plot in [taam-vs-std](results/taam-vs-std/). Each point uses the refined configuration, TAAM at 0.35 on the horizontal axis and recommendation SD on the vertical axis. No models are refitted.

The current package includes the paper figures for the structural and clustering comparisons. Only the Figure 10 analysis has a runnable RQ3 pipeline here.
