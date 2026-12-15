# Scrum, feature models and billing10k

[Table 1](../../README.md) · SE · 12 datasets used in RQ1–RQ3.

| Dataset | Rows | Predictors | Objectives |
|---|---:|---:|---:|
| [FFM-1000-200-0.50-SAT-1](FFM-1000-200-0.50-SAT-1.csv) | 10000 | 1044 | 3 |
| [FFM-125-25-0.50-SAT-1](FFM-125-25-0.50-SAT-1.csv) | 10000 | 128 | 3 |
| [FFM-250-50-0.50-SAT-1](FFM-250-50-0.50-SAT-1.csv) | 10000 | 256 | 3 |
| [FFM-500-100-0.50-SAT-1](FFM-500-100-0.50-SAT-1.csv) | 10000 | 510 | 3 |
| [FM-500-100-0.25-SAT-1](FM-500-100-0.25-SAT-1.csv) | 10000 | 517 | 3 |
| [FM-500-100-0.50-SAT-1](FM-500-100-0.50-SAT-1.csv) | 10000 | 513 | 3 |
| [FM-500-100-0.75-SAT-1](FM-500-100-0.75-SAT-1.csv) | 10000 | 511 | 3 |
| [FM-500-100-1.00-SAT-1](FM-500-100-1.00-SAT-1.csv) | 10000 | 511 | 3 |
| [Scrum100k](Scrum100k.csv) | 100000 | 124 | 3 |
| [Scrum10k](Scrum10k.csv) | 10000 | 124 | 3 |
| [Scrum1k](Scrum1k.csv) | 1000 | 124 | 3 |
| [billing10k](billing10k.csv) | 10000 | 88 | 3 |

## Source notes

All of these models were obtained or generated with the same 3 goals:

* Reduce Costs
* Reduce Number of Defects
* Increase the number of sucessfully previously implemented features/measures

These models have been obtained from [iSNEAK](https://arxiv.org/abs/2310.19125)

### Billing

Billing is a dataset of 10 thousand possible configurations from a software product line describing a billing software. All of the 10 thousand configurations listed here are valid according to the original model's cross-tree constraints.



### Scrum (1k | 10k | 100k )

These three datasets are respectively 1000, 10000 and 100000 possible configurations of the scrum feature model. All of the configurations are valid according to the original model's cross-tree constraints.

### FFM | FM

These models are generated Feature Models through a tool obtained from the [SPLOT](https://www.splot-research.org/) research website.

The numbers in the names of the dataset represent respectively
* Number of variables
* Number of constraints
* Clause/Constraint ratio
