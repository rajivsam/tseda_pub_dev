# Persistence cutoff sensitivity

Predeclared rule: AR(1) false structure must be at or below 5%; among qualifying settings, select the setting with the highest mixed-signal structure rate.

| Setting | AR(1) routed to structure | Mixed signal routed to structure | Meets rule? |
|---|---:|---:|---|
| stricter | 2/200 (1.0%) | 200/200 (100.0%) | yes |
| default | 2/200 (1.0%) | 200/200 (100.0%) | yes |
| looser | 2/200 (1.0%) | 200/200 (100.0%) | yes |

## Confirmation on fresh seeds

| Setting | AR(1) routed to structure | Mixed signal routed to structure |
|---|---:|---:|
| default | 0/200 | 200/200 |
| stricter | 0/200 | 200/200 |

## Scope

N=300, SNR=5 for the mixed signal, 200-series paired comparison per DGP.

## Runtime and environment

- Runtime: 127.4 seconds
- Python: 3.13.9
- Platform: Linux-7.0.0-48-generic-x86_64-with-glibc2.43
