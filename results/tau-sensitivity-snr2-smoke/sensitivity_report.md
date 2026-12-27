# Window-refinement tau sensitivity

The paired series use the trend-plus-period-7 DGP with additive Gaussian noise and SNR=2.

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean noise components | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|---:|
| looser_large | 0.15 | 81.34 | 18.66 | 3.00 | 2.732 | 0.0% |
| default | 0.10 | 81.34 | 18.66 | 3.00 | 2.732 | 0.0% |
| stricter_small | 0.05 | 99.18 | 0.82 | 1.00 | 2.440 | 100.0% |
| stricter_smallest | 0.03 | 99.18 | 0.82 | 1.00 | 2.440 | 100.0% |

## Fresh-seed confirmation

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|
| default | 0.10 | 80.65 | 19.35 | 2.622 | 0.0% |
| stricter_smallest | 0.03 | 88.39 | 11.61 | 2.401 | 100.0% |

## Scope

N=200, SNR=2, 1 paired replications per threshold.

## Runtime and environment

- Runtime: 1.3 seconds
- Python: 3.13.14
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
