# Can We Trust One Run? Measuring and Managing Instability in SE Optimization

Amirali Rayegan, Lunxiao Li, and Tim Menzies · North Carolina State University

This repository accompanies the study of EZR, an active-learning optimizer, on 127 MOOT datasets. We compare 20 runs per dataset and configuration. A recommendation can have similar quality across runs even when the trees use different features or disagree on individual predictions.

## Results and research questions

| Paper | Question | Main finding |
|---|---|---|
| [RQ1 · The problem](RQ1/README.md) | Do repeated runs give the same recommendations? | On 52 of 127 datasets (41%), the SD of recommendation quality reached at least half the full dataset's SD. |
| [RQ2 · Drivers and cost](RQ2/README.md) | Which configuration choices affect performance stability, and does a more stable setting worsen recommendation quality? | Mean recommendation SD fell by 21%. SD fell on 87 datasets. The refined setting ranked first or tied for first on 119 datasets (93.7%). |
| [RQ3 · What remains](RQ3/README.md) | To what extent does instability persist across configurations and model families? | Tree similarity changed little. Even with refinement, only 23.2% of held-out cases met the prediction agreement threshold. Three clustering methods offered no consistent advantage. |

The [dataset index](data/README.md) covers 106 software engineering tasks and 21 other tasks (Table 1). [Experiment settings](RQ2/README.md) correspond to Tables 3 and 4. The [figure index](docs/README.md) links the manuscript figures to the available evidence.

## Check the saved results

Run these commands from the repository root with Python 3.12. The numerical summaries use only the standard library. Matplotlib is needed for the scatter plot.

```sh
python3 tools/aggregate_results.py
python3 RQ2/aggregate_agreement.py
python3 RQ3/aggregate_refined.py
python3 tools/summary.py
```

## Run the experiments

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 RQ1/main.py data/optimize/misc/auto93.csv
python3 RQ2/main.py data/optimize/misc/auto93.csv
python3 RQ3/taam_vs_std.py
```

The first two experiment commands print one dataset's results. The plot command reads saved results. To replace the per-dataset files and summaries for a full experiment, use the corresponding batch command.

```sh
bash runners/run.sh RQ1
bash runners/run.sh RQ2
bash runners/run.sh agreement
```

The four individual factor experiments have [separate scripts and coverage notes](RQ2/factors/README.md). The shared implementation lives in [tools/ezr.py](tools/ezr.py) and [tools/stats.py](tools/stats.py). See [LICENSE](LICENSE) for terms.
