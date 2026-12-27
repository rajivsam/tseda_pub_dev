# Window-refinement tau sensitivity

The paired series use the trend-plus-period-7 DGP with additive AR(1) phi=0.5 errors and SNR=5.

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean noise components | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|---:|
| looser_large | 0.15 | 93.03 | 6.97 | 3.00 | 1.910 | 100.0% |
| default | 0.10 | 93.03 | 6.97 | 3.00 | 1.910 | 100.0% |
| stricter_small | 0.05 | 93.03 | 6.97 | 3.00 | 1.910 | 100.0% |
| stricter_smallest | 0.03 | 93.03 | 6.97 | 3.00 | 1.910 | 100.0% |

## Fresh-seed confirmation

| Setting | tau | Mean explained variance (%) | Mean noise variance (%) | Mean DW | DW in range |
|---|---:|---:|---:|---:|---:|
| default | 0.10 | 92.91 | 7.09 | 1.986 | 100.0% |
| stricter_smallest | 0.03 | 92.91 | 7.09 | 1.986 | 100.0% |

## Scope

N=200, SNR=5, 1 paired replications per threshold.

## Runtime and environment

- Runtime: 0.8 seconds
- Python: 3.13.14
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
