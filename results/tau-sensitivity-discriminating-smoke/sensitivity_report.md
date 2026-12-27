# Window-refinement tau sensitivity

The paired series use the trend-plus-period-7 DGP with additive Gaussian noise and SNR=1.

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean noise components | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|---:|
| looser_large | 0.15 | nan | nan | 0.00 | nan | 0.0% |
| default | 0.10 | 98.77 | 1.23 | 1.00 | 2.406 | 100.0% |
| stricter_small | 0.05 | 98.77 | 1.23 | 1.00 | 2.406 | 100.0% |
| stricter_smallest | 0.03 | 59.06 | 40.94 | 17.00 | 2.287 | 100.0% |

## Fresh-seed confirmation

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|
| default | 0.10 | 72.48 | 27.52 | 2.791 | 0.0% |
| stricter_smallest | 0.03 | 10.89 | 89.11 | 1.437 | 0.0% |

## Scope

N=200, SNR=1, 1 paired replications per threshold.

## Runtime and environment

- Runtime: 1.7 seconds
- Python: 3.13.14
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
