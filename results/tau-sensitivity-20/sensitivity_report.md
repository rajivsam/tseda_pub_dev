# Window-refinement tau sensitivity

The paired series use the trend-plus-period-7 DGP with additive Gaussian noise and SNR=1.5.

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean noise components | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|---:|
| looser_large | 0.15 | 79.18 | 20.82 | 2.70 | 2.769 | 5.0% |
| default | 0.10 | 80.48 | 19.52 | 2.70 | 2.700 | 10.0% |
| stricter_small | 0.05 | 84.71 | 15.29 | 5.05 | 2.503 | 50.0% |
| stricter_smallest | 0.03 | 75.69 | 24.31 | 11.15 | 2.397 | 75.0% |

## Fresh-seed confirmation

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|
| default | 0.10 | 80.07 | 19.93 | 2.781 | 0.0% |
| stricter_smallest | 0.03 | 72.75 | 27.25 | 2.473 | 40.0% |

## Scope

N=200, SNR=1.5, 20 paired replications per threshold.

## Runtime and environment

- Runtime: 26.3 seconds
- Python: 3.13.14
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
