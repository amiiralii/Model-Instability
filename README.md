# Can We Trust One Run? Measuring and Managing Instability in SE Optimization

Amirali Rayegan, Lunxiao Li, and Tim Menzies · North Carolina State University

## Overview

Software engineering optimizers guide decisions about system configuration, test selection, and project planning. How much can we trust a recommendation from a single run?

We ran EZR, an active-learning optimizer, **20 times per configuration on 127 datasets**. We measured how much the quality of the recommendations varied, how often models agreed on the same inputs, and how similar their decision trees were. Refinement reduced mean recommendation variability by **21%**, even though tree similarity changed little.

[Repository Structure](#repository-structure) · [Datasets](#datasets) · [Research Questions & Results](#research-questions--results) · [Requirements](#requirements) · [How to Run](#how-to-run) · [License](#license) · [Citation](#citation)

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── requirements.txt
├── data/
│   ├── optimize/                     # 127 MOOT datasets in 12 folders
│   └── dataset_summary.csv           # Rows, predictors and objectives
├── docs/
│   ├── README.md                     # Paper sections, tables and figures
│   └── figures/                      # Background, methods and results
├── RQ1/                              # The problem
│   ├── main.py                       # Initial recommendations across 20 runs
│   └── results/                      # Per-dataset scores and aggregate CSV
├── RQ2/                              # Drivers and cost
│   ├── factors/                      # Four individual experiments and results
│   │   ├── signal-strength.py        # Labeling budget
│   │   ├── sampling-strategy.py      # Acquisition strategy
│   │   ├── model-complexity.py       # Minimum leaf size
│   │   └── math-instability.py       # Categorical splitting criterion
│   ├── main.py                       # Initial vs. refined settings
│   ├── agreement.py                  # Prediction agreement on shared cases
│   ├── aggregate_agreement.py        # Agreement counts at nine tolerances
│   ├── results/                      # Quality, variability and rankings
│   └── results-agreement/            # Per-dataset percentages and pooled counts
├── RQ3/                              # What remains
│   ├── aggregate_refined.py          # Match agreement and variability by dataset
│   ├── taam_vs_std.py                # Recreate the Figure 10 scatter plot
│   └── results/                      # Matched observations and plots
├── runners/
│   └── run.sh                        # Batch runs across all datasets
└── tools/
    ├── ezr.py                        # EZR implementation
    ├── stats.py                      # Statistical comparisons and ranking
    ├── aggregate_results.py          # Combine RQ1 and RQ2 recommendation files
    └── summary.py                    # Check the headline results
```

## Datasets

The [MOOT benchmark](https://github.com/timm/moot) provides **106 software engineering datasets and 21 other datasets**. The table groups the tasks in Table 1 by repository folder. Each folder links to its dataset inventory.

| Category | Datasets | Examples |
|---|---:|---|
| [Software configuration and cloud systems](data/optimize/config/README.md) | 35 | SS-A to SS-X, Apache, HSMGP |
| [Feature models, Scrum and billing](data/optimize/binary_config/README.md) | 12 | FFM, Scrum10k, billing10k |
| [PromiseTune software configuration](data/optimize/systems/README.md) | 12 | 7z, BDBC, PostgreSQL, x264 |
| [Software project health](data/optimize/hpo/README.md) | 35 | Closed issues, pull requests, commits |
| [Software process models](data/optimize/process/README.md) | 10 | COC1000, nasa93dem, POM3, XOMO |
| [Software testing](data/optimize/test/README.md) | 2 | dataset120, dataset600 |
| [Behavioral](data/optimize/behavior_data/README.md) | 4 | Employee attrition, student dropout |
| [Financial](data/optimize/financial_data/README.md) | 4 | BankChurners, Loan |
| [Health](data/optimize/health_data/README.md) | 3 | Life expectancy, hospital readmissions |
| [Sales](data/optimize/sales_data/README.md) | 5 | Marketing analytics, accessories |
| [Reinforcement learning](data/optimize/rl/README.md) | 2 | A2C Acrobot, A2C CartPole |
| [Miscellaneous](data/optimize/misc/README.md) | 3 | auto93, car prices, wine quality |
| **Total** | **127** | |

The [dataset summary](data/dataset_summary.csv) lists 81 to 166,975 data rows per dataset, excluding headers, with 3 to 1,044 predictors and 1 to 8 objectives.

## Research Questions & Results

### RQ1 — The problem

**Do repeated runs give the same recommendations?**

On **52 of 127 datasets (41%)**, the standard deviation (SD) of recommendation quality across 20 runs reached at least half the SD of all candidate scores in the dataset. Figure 4 shows the variation under the initial settings.

[Experiment](RQ1/README.md) · [Code](RQ1/main.py) · [Results](RQ1/results/aggregates/aggregated.csv) · [Figure 4](docs/figures/results/figure-04.png)

### RQ2 — Drivers and cost

**Which configuration choices affect performance stability, and does a more stable setting worsen recommendation quality?**

We varied four factors individually (Table 3 and Figure 5), then compared the two configurations in Table 4.

| Setting | Initial | Refined |
|---|---|---|
| Requested training labels | 20 | 50 |
| Acquisition strategy | Xploit | Near |
| Minimum leaf size | 2 | 3 |
| Categorical splitting criterion | Entropy | Gini |
| Final candidate evaluations | 10 | 10 |

- **Recommendation variability.** Mean SD fell from 15.88 to 12.55, a 21% reduction. SD decreased on 87 datasets, stayed the same on 6 and increased on 34.
- **Recommendation quality.** The refined setting ranked first alone on 55 datasets and tied for first on 64, placing it in the top group on **119 of 127 datasets (93.7%)**. The [ranking notes](RQ2/README.md) explain the correction to the saved ranking flags.
- **Prediction agreement.** At a tolerance of 0.35, the Tolerance-Aware Agreement Measure (TAAM) rose from **10.6% to 23.2%**. Of 12,554 held-out cases, 1,329 met the agreement criterion initially and 2,910 met it after refinement.

[Individual experiments](RQ2/factors/README.md) · [Combined comparison](RQ2/main.py) · [Results](RQ2/results/aggregates/aggregated.csv) · [Agreement counts](RQ2/results-agreement/aggregates/aggregated.csv)

### RQ3 — What remains

**To what extent does instability persist across configurations and model families?**

Weighted Jaccard similarity between trees changed little after refinement. Datasets with similar recommendation SDs could still differ substantially in prediction agreement. Replacing trees with HDBSCAN, CURE or KMeans offered no consistent stability advantage.

The package includes the manuscript figures for tree similarity and clustering. The available RQ3 scripts reproduce the agreement-versus-SD analysis in Figure 10.

[Experiment](RQ3/README.md) · [Matched results](RQ3/results/refined_agreement_std.csv) · [Figure 8](docs/figures/results/figure-08.png) · [Figure 10](docs/figures/results/figure-10.png) · [Figure 11](docs/figures/results/figure-11.png)

See the [manuscript guide](docs/README.md) for the full mapping between sections, tables, figures and repository files.

## Requirements

- Python 3.12 for the experiment scripts. The saved numerical summaries use only the Python standard library.
- Matplotlib 3.7 or later for Figure 10, listed in [requirements.txt](requirements.txt).
- Bash for the batch runner. The commands below use a macOS or Linux shell.

## How to Run

### Installation

```bash
git clone --branch paper/instability-replication https://github.com/amiiralii/Model-Instability.git
cd Model-Instability
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Run the remaining commands from the repository root.

### Check the saved results

Print the main numerical findings without fitting models or modifying files.

```bash
python3 tools/summary.py
```

### Run one dataset

The first two commands print results for `auto93`. The third replaces its saved agreement file.

```bash
python3 RQ1/main.py data/optimize/misc/auto93.csv
python3 RQ2/main.py data/optimize/misc/auto93.csv
python3 RQ2/agreement.py data/optimize/misc/auto93.csv
```

### Run the four RQ2 factor experiments

The budget script writes to the specified directory. The other three print CSV output. See the [factor notes](RQ2/factors/README.md) for details on the 125 distinct historical budget files.

```bash
python3 RQ2/factors/signal-strength.py data/optimize/misc/auto93.csv /tmp/ezr-budget
python3 RQ2/factors/sampling-strategy.py data/optimize/misc/auto93.csv
python3 RQ2/factors/model-complexity.py data/optimize/misc/auto93.csv
python3 RQ2/factors/math-instability.py data/optimize/misc/auto93.csv
```

### Rebuild the summaries and Figure 10

These commands read the per-dataset files and replace the derived CSVs and plot.

```bash
python3 tools/aggregate_results.py
python3 RQ2/aggregate_agreement.py
python3 RQ3/aggregate_refined.py
python3 RQ3/taam_vs_std.py
```

### Run all 127 datasets

Each batch command replaces the corresponding per-dataset results and rebuilds the associated summaries. Run in a separate clone to preserve the supplied results.

```bash
bash runners/run.sh RQ1
bash runners/run.sh RQ2
bash runners/run.sh agreement
```

## License

This repository is released under the [MIT License](LICENSE).

## Citation

To be updated when publication details are available.

For questions about reproducibility, please [open a GitHub issue](https://github.com/amiiralii/Model-Instability/issues).
