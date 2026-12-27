# Window-refinement tau sensitivity

The paired series use the trend-plus-period-7 DGP with additive Gaussian noise and SNR=3.

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean noise components | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|---:|
| looser_large | 0.15 | 85.37 | 14.63 | 3.00 | 2.598 | 0.0% |
| default | 0.10 | 85.37 | 14.63 | 3.00 | 2.598 | 0.0% |
| stricter_small | 0.05 | 99.39 | 0.61 | 1.00 | 2.452 | 100.0% |
| stricter_smallest | 0.03 | 99.39 | 0.61 | 1.00 | 2.452 | 100.0% |

## Fresh-seed confirmation

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|
| default | 0.10 | 84.73 | 15.27 | 2.486 | 100.0% |
| stricter_smallest | 0.03 | 91.27 | 8.73 | 2.401 | 100.0% |

## Scope

N=200, SNR=3, 1 paired replications per threshold.

## Runtime and environment

- Runtime: 1.2 seconds
- Python: 3.13.14
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
