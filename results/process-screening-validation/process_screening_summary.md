# 5.1.1 Process-Screening Simulation Results

5.1.1 Process-Screening Simulation Summary

- Checkpoint: `/home/rajiv/programming/tseda_pub_dev/results/process-screening-validation/process_screening_raw.csv`
- Rows: 25500
- Analysis scope: full series
- Structure: 12810/25500
- Persistence: 5165/25500
- Noise: 7525/25500
- Unidentified: 0/25500
- Diffuse-noise falsely routed to structure: 932/9500
- Declared application mix: `{"noise": 0.15, "persistence": 0.25, "structure": 0.6}`
- structure_power: mean 94.3% [bootstrap 95% 93.9%, 94.7%]
- structure_precision: mean 91.9% [bootstrap 95% 91.5%, 92.3%]
- Generated: 2026-12-17T04:33:16+00:00

## Confusion matrix

| true_class | noise | persistence | structure | unidentified | total |
| --- | --- | --- | --- | --- | --- |
| noise | 6751 | 1817 | 932 | 0 | 9500 |
| persistence | 757 | 2681 | 562 | 0 | 4000 |
| structure | 17 | 667 | 11316 | 0 | 12000 |

## Precision and recall by route class

| class | precision | recall | f1 | tp | fp | fn |
| --- | --- | --- | --- | --- | --- | --- |
| noise | 89.7% | 71.1% | 79.3% | 6751 | 774 | 2749 |
| persistence | 51.9% | 67.0% | 58.5% | 2681 | 2484 | 1319 |
| structure | 88.3% | 94.3% | 91.2% | 11316 | 1494 | 684 |

## Stage 1 and Stage 2 rates

| true_class | N | n | stage1_successes | stage1_rate | stage1_95_ci | stage2_successes | stage2_forwarded | stage2_rate | stage2_95_ci |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| structure | 60 | 2400 | 2387 | 99.5% | [99.1%, 99.7%] | 2152 | 2152 | 100.0% | [99.8%, 100.0%] |
| structure | 150 | 2400 | 2396 | 99.8% | [99.6%, 99.9%] | 2194 | 2194 | 100.0% | [99.8%, 100.0%] |
| structure | 400 | 2400 | 2400 | 100.0% | [99.8%, 100.0%] | 2309 | 2309 | 100.0% | [99.8%, 100.0%] |
| structure | 1000 | 2400 | 2400 | 100.0% | [99.8%, 100.0%] | 2321 | 2321 | 100.0% | [99.8%, 100.0%] |
| structure | 2000 | 2400 | 2400 | 100.0% | [99.8%, 100.0%] | 2340 | 2340 | 100.0% | [99.8%, 100.0%] |
| persistence | 60 | 800 | 644 | 80.5% | [77.6%, 83.1%] | 386 | 386 | 100.0% | [99.0%, 100.0%] |
| persistence | 150 | 800 | 643 | 80.4% | [77.5%, 83.0%] | 541 | 541 | 100.0% | [99.3%, 100.0%] |
| persistence | 400 | 800 | 653 | 81.6% | [78.8%, 84.2%] | 576 | 576 | 100.0% | [99.3%, 100.0%] |
| persistence | 1000 | 800 | 651 | 81.4% | [78.5%, 83.9%] | 582 | 582 | 100.0% | [99.3%, 100.0%] |
| persistence | 2000 | 800 | 652 | 81.5% | [78.7%, 84.0%] | 596 | 596 | 100.0% | [99.4%, 100.0%] |
| noise | 60 | 1900 | 1216 | 64.0% | [61.8%, 66.1%] | n/a | n/a | n/a | n/a |
| noise | 150 | 1900 | 1350 | 71.1% | [69.0%, 73.0%] | n/a | n/a | n/a | n/a |
| noise | 400 | 1900 | 1376 | 72.4% | [70.4%, 74.4%] | n/a | n/a | n/a | n/a |
| noise | 1000 | 1900 | 1400 | 73.7% | [71.7%, 75.6%] | n/a | n/a | n/a | n/a |
| noise | 2000 | 1900 | 1409 | 74.2% | [72.1%, 76.1%] | n/a | n/a | n/a | n/a |

## Route counts by signal subtype and sample length

| subtype | runs | noise | persistence | structure | unidentified |
| --- | --- | --- | --- | --- | --- |
| ar1 (N=60, p=0.3) | 100 | 88 | 0 | 12 | 0 |
| ar1 (N=60, p=0.5) | 100 | 43 | 13 | 44 | 0 |
| ar1 (N=60, p=0.6) | 100 | 24 | 34 | 42 | 0 |
| ar1 (N=60, p=0.8) | 100 | 1 | 65 | 34 | 0 |
| ar1 (N=60, p=0.9) | 100 | 0 | 66 | 34 | 0 |
| ar1 (N=60, p=0.9) | 100 | 0 | 71 | 29 | 0 |
| ar1 (N=150, p=0.3) | 100 | 98 | 0 | 2 | 0 |
| ar1 (N=150, p=0.5) | 100 | 45 | 14 | 41 | 0 |
| ar1 (N=150, p=0.6) | 100 | 14 | 63 | 23 | 0 |
| ar1 (N=150, p=0.8) | 100 | 0 | 92 | 8 | 0 |
| ar1 (N=150, p=0.9) | 100 | 0 | 89 | 11 | 0 |
| ar1 (N=150, p=0.9) | 100 | 0 | 94 | 6 | 0 |
| ar1 (N=400, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| ar1 (N=400, p=0.5) | 100 | 44 | 12 | 44 | 0 |
| ar1 (N=400, p=0.6) | 100 | 3 | 76 | 21 | 0 |
| ar1 (N=400, p=0.8) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=400, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=400, p=0.9) | 100 | 0 | 96 | 4 | 0 |
| ar1 (N=1000, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| ar1 (N=1000, p=0.5) | 100 | 49 | 1 | 50 | 0 |
| ar1 (N=1000, p=0.6) | 100 | 0 | 93 | 7 | 0 |
| ar1 (N=1000, p=0.8) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=1000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=1000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=2000, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| ar1 (N=2000, p=0.5) | 100 | 48 | 1 | 51 | 0 |
| ar1 (N=2000, p=0.6) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=2000, p=0.8) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=2000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| ar1 (N=2000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=60, p=-0.6) | 100 | 65 | 0 | 35 | 0 |
| finite_memory_ar1 (N=60, p=-0.3) | 100 | 90 | 0 | 10 | 0 |
| finite_memory_ar1 (N=60, p=0.1) | 100 | 93 | 0 | 7 | 0 |
| finite_memory_ar1 (N=60, p=0.2) | 100 | 86 | 0 | 14 | 0 |
| finite_memory_ar1 (N=60, p=0.3) | 100 | 82 | 0 | 18 | 0 |
| finite_memory_ar1 (N=60, p=0.5) | 100 | 48 | 16 | 36 | 0 |
| finite_memory_ar1 (N=60, p=0.6) | 100 | 26 | 26 | 48 | 0 |
| finite_memory_ar1 (N=60, p=0.8) | 100 | 3 | 62 | 35 | 0 |
| finite_memory_ar1 (N=60, p=0.9) | 100 | 0 | 68 | 32 | 0 |
| finite_memory_ar1 (N=60, p=0.9) | 100 | 0 | 69 | 31 | 0 |
| finite_memory_ar1 (N=150, p=-0.6) | 100 | 90 | 0 | 10 | 0 |
| finite_memory_ar1 (N=150, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=150, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=150, p=0.2) | 100 | 98 | 0 | 2 | 0 |
| finite_memory_ar1 (N=150, p=0.3) | 100 | 98 | 0 | 2 | 0 |
| finite_memory_ar1 (N=150, p=0.5) | 100 | 40 | 15 | 45 | 0 |
| finite_memory_ar1 (N=150, p=0.6) | 100 | 6 | 65 | 29 | 0 |
| finite_memory_ar1 (N=150, p=0.8) | 100 | 0 | 95 | 5 | 0 |
| finite_memory_ar1 (N=150, p=0.9) | 100 | 0 | 90 | 10 | 0 |
| finite_memory_ar1 (N=150, p=0.9) | 100 | 0 | 95 | 5 | 0 |
| finite_memory_ar1 (N=400, p=-0.6) | 100 | 93 | 0 | 7 | 0 |
| finite_memory_ar1 (N=400, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.2) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.5) | 100 | 37 | 9 | 54 | 0 |
| finite_memory_ar1 (N=400, p=0.6) | 100 | 1 | 76 | 23 | 0 |
| finite_memory_ar1 (N=400, p=0.8) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.9) | 100 | 0 | 98 | 2 | 0 |
| finite_memory_ar1 (N=400, p=0.9) | 100 | 0 | 96 | 4 | 0 |
| finite_memory_ar1 (N=1000, p=-0.6) | 100 | 97 | 0 | 3 | 0 |
| finite_memory_ar1 (N=1000, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=1000, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=1000, p=0.2) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=1000, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=1000, p=0.5) | 100 | 48 | 0 | 52 | 0 |
| finite_memory_ar1 (N=1000, p=0.6) | 100 | 0 | 94 | 6 | 0 |
| finite_memory_ar1 (N=1000, p=0.8) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=1000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=1000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=-0.6) | 100 | 97 | 0 | 3 | 0 |
| finite_memory_ar1 (N=2000, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=0.2) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=0.5) | 100 | 49 | 0 | 51 | 0 |
| finite_memory_ar1 (N=2000, p=0.6) | 100 | 0 | 98 | 2 | 0 |
| finite_memory_ar1 (N=2000, p=0.8) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ar1 (N=2000, p=0.9) | 100 | 0 | 100 | 0 | 0 |
| finite_memory_ma1 (N=60, p=-0.6) | 100 | 82 | 0 | 18 | 0 |
| finite_memory_ma1 (N=60, p=-0.3) | 100 | 92 | 0 | 8 | 0 |
| finite_memory_ma1 (N=60, p=0.1) | 100 | 91 | 0 | 9 | 0 |
| finite_memory_ma1 (N=60, p=0.2) | 100 | 93 | 0 | 7 | 0 |
| finite_memory_ma1 (N=60, p=0.3) | 100 | 88 | 0 | 12 | 0 |
| finite_memory_ma1 (N=60, p=0.5) | 100 | 75 | 3 | 22 | 0 |
| finite_memory_ma1 (N=60, p=0.6) | 100 | 62 | 4 | 34 | 0 |
| finite_memory_ma1 (N=60, p=0.8) | 100 | 45 | 13 | 42 | 0 |
| finite_memory_ma1 (N=150, p=-0.6) | 100 | 96 | 0 | 4 | 0 |
| finite_memory_ma1 (N=150, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=150, p=0.1) | 100 | 99 | 0 | 1 | 0 |
| finite_memory_ma1 (N=150, p=0.2) | 100 | 98 | 0 | 2 | 0 |
| finite_memory_ma1 (N=150, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=150, p=0.5) | 100 | 94 | 0 | 6 | 0 |
| finite_memory_ma1 (N=150, p=0.6) | 100 | 79 | 3 | 18 | 0 |
| finite_memory_ma1 (N=150, p=0.8) | 100 | 53 | 18 | 29 | 0 |
| finite_memory_ma1 (N=400, p=-0.6) | 100 | 95 | 0 | 5 | 0 |
| finite_memory_ma1 (N=400, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=400, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=400, p=0.2) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=400, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=400, p=0.5) | 100 | 95 | 0 | 5 | 0 |
| finite_memory_ma1 (N=400, p=0.6) | 100 | 90 | 0 | 10 | 0 |
| finite_memory_ma1 (N=400, p=0.8) | 100 | 65 | 4 | 31 | 0 |
| finite_memory_ma1 (N=1000, p=-0.6) | 100 | 98 | 0 | 2 | 0 |
| finite_memory_ma1 (N=1000, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=1000, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=1000, p=0.2) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=1000, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=1000, p=0.5) | 100 | 98 | 0 | 2 | 0 |
| finite_memory_ma1 (N=1000, p=0.6) | 100 | 91 | 0 | 9 | 0 |
| finite_memory_ma1 (N=1000, p=0.8) | 100 | 68 | 0 | 32 | 0 |
| finite_memory_ma1 (N=2000, p=-0.6) | 100 | 97 | 0 | 3 | 0 |
| finite_memory_ma1 (N=2000, p=-0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=2000, p=0.1) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=2000, p=0.2) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=2000, p=0.3) | 100 | 100 | 0 | 0 | 0 |
| finite_memory_ma1 (N=2000, p=0.5) | 100 | 97 | 0 | 3 | 0 |
| finite_memory_ma1 (N=2000, p=0.6) | 100 | 97 | 0 | 3 | 0 |
| finite_memory_ma1 (N=2000, p=0.8) | 100 | 72 | 0 | 28 | 0 |
| random_walk (N=60) | 100 | 0 | 62 | 38 | 0 |
| random_walk (N=150) | 100 | 0 | 96 | 4 | 0 |
| random_walk (N=400) | 100 | 0 | 97 | 3 | 0 |
| random_walk (N=1000) | 100 | 0 | 98 | 2 | 0 |
| random_walk (N=2000) | 100 | 0 | 99 | 1 | 0 |
| random_walk_drift (N=60) | 100 | 0 | 75 | 25 | 0 |
| random_walk_drift (N=150) | 100 | 0 | 93 | 7 | 0 |
| random_walk_drift (N=400) | 100 | 0 | 95 | 5 | 0 |
| random_walk_drift (N=1000) | 100 | 0 | 90 | 10 | 0 |
| random_walk_drift (N=2000) | 100 | 0 | 96 | 4 | 0 |
| seasonality_ar1 (N=60, p=0.3) | 100 | 7 | 0 | 93 | 0 |
| seasonality_ar1 (N=60, p=0.3) | 100 | 0 | 1 | 99 | 0 |
| seasonality_ar1 (N=60, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=60, p=0.8) | 100 | 0 | 14 | 86 | 0 |
| seasonality_ar1 (N=60, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=60, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=150, p=0.3) | 100 | 4 | 0 | 96 | 0 |
| seasonality_ar1 (N=150, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=150, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=150, p=0.8) | 100 | 0 | 30 | 70 | 0 |
| seasonality_ar1 (N=150, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=150, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=400, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=400, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=400, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=2000, p=0.8) | 100 | 0 | 10 | 90 | 0 |
| seasonality_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| seasonality_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=60, p=0.3) | 100 | 0 | 15 | 85 | 0 |
| trend_ar1 (N=60, p=0.3) | 100 | 0 | 5 | 95 | 0 |
| trend_ar1 (N=60, p=0.3) | 100 | 0 | 13 | 87 | 0 |
| trend_ar1 (N=60, p=0.8) | 100 | 0 | 45 | 55 | 0 |
| trend_ar1 (N=60, p=0.8) | 100 | 0 | 54 | 46 | 0 |
| trend_ar1 (N=60, p=0.8) | 100 | 0 | 58 | 42 | 0 |
| trend_ar1 (N=150, p=0.3) | 100 | 0 | 14 | 86 | 0 |
| trend_ar1 (N=150, p=0.3) | 100 | 0 | 6 | 94 | 0 |
| trend_ar1 (N=150, p=0.3) | 100 | 0 | 10 | 90 | 0 |
| trend_ar1 (N=150, p=0.8) | 100 | 0 | 45 | 55 | 0 |
| trend_ar1 (N=150, p=0.8) | 100 | 0 | 25 | 75 | 0 |
| trend_ar1 (N=150, p=0.8) | 100 | 0 | 12 | 88 | 0 |
| trend_ar1 (N=400, p=0.3) | 100 | 0 | 11 | 89 | 0 |
| trend_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=400, p=0.3) | 100 | 0 | 9 | 91 | 0 |
| trend_ar1 (N=400, p=0.8) | 100 | 0 | 26 | 74 | 0 |
| trend_ar1 (N=400, p=0.8) | 100 | 0 | 9 | 91 | 0 |
| trend_ar1 (N=400, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=1000, p=0.3) | 100 | 0 | 4 | 96 | 0 |
| trend_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=1000, p=0.3) | 100 | 0 | 4 | 96 | 0 |
| trend_ar1 (N=1000, p=0.8) | 100 | 0 | 10 | 90 | 0 |
| trend_ar1 (N=1000, p=0.8) | 100 | 0 | 9 | 91 | 0 |
| trend_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=2000, p=0.3) | 100 | 0 | 2 | 98 | 0 |
| trend_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_only (N=60, SNR=2.0) | 100 | 0 | 3 | 97 | 0 |
| trend_only (N=60, SNR=5.0) | 100 | 0 | 3 | 97 | 0 |
| trend_only (N=60, SNR=10.0) | 100 | 0 | 4 | 96 | 0 |
| trend_only (N=150, SNR=2.0) | 100 | 0 | 5 | 95 | 0 |
| trend_only (N=150, SNR=5.0) | 100 | 0 | 2 | 98 | 0 |
| trend_only (N=150, SNR=10.0) | 100 | 0 | 13 | 87 | 0 |
| trend_only (N=400, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_only (N=400, SNR=5.0) | 100 | 0 | 8 | 92 | 0 |
| trend_only (N=400, SNR=10.0) | 100 | 0 | 27 | 73 | 0 |
| trend_only (N=1000, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_only (N=1000, SNR=5.0) | 100 | 0 | 7 | 93 | 0 |
| trend_only (N=1000, SNR=10.0) | 100 | 0 | 45 | 55 | 0 |
| trend_only (N=2000, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_only (N=2000, SNR=5.0) | 100 | 0 | 0 | 100 | 0 |
| trend_only (N=2000, SNR=10.0) | 100 | 0 | 10 | 90 | 0 |
| trend_seasonality (N=60, SNR=2.0) | 100 | 3 | 0 | 97 | 0 |
| trend_seasonality (N=60, SNR=5.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=60, SNR=10.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=150, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=150, SNR=5.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=150, SNR=10.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=400, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=400, SNR=5.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=400, SNR=10.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=1000, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=1000, SNR=5.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=1000, SNR=10.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=2000, SNR=2.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=2000, SNR=5.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality (N=2000, SNR=10.0) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=60, p=0.3) | 100 | 3 | 1 | 96 | 0 |
| trend_seasonality_ar1 (N=60, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=60, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=60, p=0.8) | 100 | 0 | 18 | 82 | 0 |
| trend_seasonality_ar1 (N=60, p=0.8) | 100 | 0 | 1 | 99 | 0 |
| trend_seasonality_ar1 (N=60, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=150, p=0.3) | 100 | 0 | 1 | 99 | 0 |
| trend_seasonality_ar1 (N=150, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=150, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=150, p=0.8) | 100 | 0 | 38 | 62 | 0 |
| trend_seasonality_ar1 (N=150, p=0.8) | 100 | 0 | 1 | 99 | 0 |
| trend_seasonality_ar1 (N=150, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=400, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=400, p=0.8) | 100 | 0 | 1 | 99 | 0 |
| trend_seasonality_ar1 (N=400, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=400, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=1000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=1000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=2000, p=0.3) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=2000, p=0.8) | 100 | 0 | 38 | 62 | 0 |
| trend_seasonality_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| trend_seasonality_ar1 (N=2000, p=0.8) | 100 | 0 | 0 | 100 | 0 |
| white_noise (N=60) | 100 | 95 | 0 | 5 | 0 |
| white_noise (N=150) | 100 | 99 | 0 | 1 | 0 |
| white_noise (N=400) | 100 | 100 | 0 | 0 | 0 |
| white_noise (N=1000) | 100 | 100 | 0 | 0 | 0 |
| white_noise (N=2000) | 100 | 100 | 0 | 0 | 0 |

## Diffuse-noise detection detail

| subtype | noise_parameter | noise | persistence | structure |
| --- | --- | --- | --- | --- |
| finite_memory_ar1 | -0.600 | 442 | 0 | 58 |
| finite_memory_ar1 | -0.300 | 490 | 0 | 10 |
| finite_memory_ar1 | 0.100 | 493 | 0 | 7 |
| finite_memory_ar1 | 0.200 | 484 | 0 | 16 |
| finite_memory_ar1 | 0.300 | 480 | 0 | 20 |
| finite_memory_ar1 | 0.500 | 222 | 40 | 238 |
| finite_memory_ar1 | 0.600 | 33 | 359 | 108 |
| finite_memory_ar1 | 0.800 | 3 | 457 | 40 |
| finite_memory_ar1 | 0.900 | 0 | 456 | 44 |
| finite_memory_ar1 | 0.950 | 0 | 460 | 40 |
| finite_memory_ma1 | -0.600 | 468 | 0 | 32 |
| finite_memory_ma1 | -0.300 | 492 | 0 | 8 |
| finite_memory_ma1 | 0.100 | 490 | 0 | 10 |
| finite_memory_ma1 | 0.200 | 491 | 0 | 9 |
| finite_memory_ma1 | 0.300 | 488 | 0 | 12 |
| finite_memory_ma1 | 0.500 | 459 | 3 | 38 |
| finite_memory_ma1 | 0.600 | 419 | 7 | 74 |
| finite_memory_ma1 | 0.800 | 303 | 35 | 162 |
| white_noise | n/a | 494 | 0 | 6 |
