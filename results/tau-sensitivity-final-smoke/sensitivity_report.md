# Window-refinement tau sensitivity

The paired series use the trend-plus-period-7 DGP with additive Gaussian noise and SNR=1.5.

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean noise components | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|---:|
| looser_large | 0.15 | 78.12 | 21.88 | 3.00 | 2.806 | 0.0% |
| default | 0.10 | 78.12 | 21.88 | 3.00 | 2.806 | 0.0% |
| stricter_small | 0.05 | 99.01 | 0.99 | 1.00 | 2.429 | 100.0% |
| stricter_smallest | 0.03 | 66.30 | 33.70 | 17.00 | 2.238 | 100.0% |

## Fresh-seed confirmation

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|
| default | 0.10 | 77.39 | 22.61 | 2.701 | 0.0% |
| stricter_smallest | 0.03 | 86.10 | 13.90 | 2.401 | 100.0% |

## Scope

N=200, SNR=1.5, 1 paired replications per threshold.

## Runtime and environment

- Runtime: 1.3 seconds
- Python: 3.13.14
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
