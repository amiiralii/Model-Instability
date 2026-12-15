# Software configuration and cloud systems

[Table 1](../../README.md) · SE · 35 datasets used in RQ1–RQ3.

| Dataset | Rows | Predictors | Objectives |
|---|---:|---:|---:|
| [Apache_AllMeasurements](Apache_AllMeasurements.csv) | 192 | 9 | 1 |
| [HSMGP_num](HSMGP_num.csv) | 3456 | 14 | 1 |
| [SQL_AllMeasurements](SQL_AllMeasurements.csv) | 4653 | 38 | 1 |
| [SS-A](SS-A.csv) | 1343 | 3 | 2 |
| [SS-B](SS-B.csv) | 206 | 3 | 2 |
| [SS-C](SS-C.csv) | 1512 | 3 | 2 |
| [SS-D](SS-D.csv) | 196 | 3 | 2 |
| [SS-E](SS-E.csv) | 756 | 3 | 2 |
| [SS-F](SS-F.csv) | 196 | 3 | 2 |
| [SS-G](SS-G.csv) | 196 | 3 | 2 |
| [SS-H](SS-H.csv) | 259 | 4 | 2 |
| [SS-I](SS-I.csv) | 1080 | 5 | 2 |
| [SS-J](SS-J.csv) | 3840 | 6 | 2 |
| [SS-K](SS-K.csv) | 2880 | 6 | 2 |
| [SS-L](SS-L.csv) | 1023 | 11 | 2 |
| [SS-M](SS-M.csv) | 864 | 17 | 3 |
| [SS-N](SS-N.csv) | 53662 | 17 | 2 |
| [SS-O](SS-O.csv) | 972 | 11 | 2 |
| [SS-P](SS-P.csv) | 1023 | 11 | 2 |
| [SS-Q](SS-Q.csv) | 2736 | 13 | 3 |
| [SS-R](SS-R.csv) | 3008 | 14 | 2 |
| [SS-S](SS-S.csv) | 3840 | 6 | 2 |
| [SS-T](SS-T.csv) | 5184 | 12 | 2 |
| [SS-U](SS-U.csv) | 4608 | 21 | 2 |
| [SS-V](SS-V.csv) | 6840 | 16 | 2 |
| [SS-W](SS-W.csv) | 65536 | 16 | 2 |
| [SS-X](SS-X.csv) | 86058 | 11 | 2 |
| [X264_AllMeasurements](X264_AllMeasurements.csv) | 1152 | 16 | 1 |
| [rs-6d-c3_obj1](rs-6d-c3_obj1.csv) | 3840 | 6 | 1 |
| [rs-6d-c3_obj2](rs-6d-c3_obj2.csv) | 3840 | 6 | 1 |
| [sol-6d-c2-obj1](sol-6d-c2-obj1.csv) | 2866 | 6 | 1 |
| [wc+rs-3d-c4-obj1](wc+rs-3d-c4-obj1.csv) | 196 | 3 | 1 |
| [wc+sol-3d-c4-obj1](wc+sol-3d-c4-obj1.csv) | 196 | 3 | 1 |
| [wc+wc-3d-c4-obj1](wc+wc-3d-c4-obj1.csv) | 196 | 3 | 1 |
| [wc-6d-c1-obj1](wc-6d-c1-obj1.csv) | 2880 | 6 | 1 |

## Source notes

### SS-Models

All of the models with this nomenclature come from the software configuration literature. The data here was collected via running software configured in different ways (selected at random) then collecting various performance statistics (runtimes, query times, usage, etc.). The goal of these datasets is to find the software configuration that best reduces the overall software goals of each specific project.


### Apache | HSMGP | SQL | X264

These datasets are similar to the SS-Models, the only difference is that instead of being related to random non-descript software configurations they are linked to specific pieces of software. Specifically Apache configurations, HSMGP configurations, SQL configurations and configurations to the X264 encoding software.

### RS | SOL | WC

These datasets are also SS-Datasets.
