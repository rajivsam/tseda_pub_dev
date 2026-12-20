# 5.1.0 Process-Screening Simulation Results

5.1.0 Process-Screening Simulation Summary

- Checkpoint: `/home/rajiv/programming/tseda_pub_dev/results/process-screening-5.1.0-diffuse-noise-runs200/process_screening_raw.csv`
- Rows: 11400
- Structure: 5651/11400
- Persistence: 1656/11400
- Noise: 4093/11400
- Unidentified: 0/11400
- Diffuse-noise falsely routed to structure: 139/4200
- Generated: 2026-12-16T02:46:36+00:00

## Confusion matrix

| true_class | noise | persistence | structure | unidentified | total |
| --- | --- | --- | --- | --- | --- |
| noise | 4061 | 0 | 139 | 0 | 4200 |
| persistence | 4 | 1539 | 257 | 0 | 1800 |
| structure | 28 | 117 | 5255 | 0 | 5400 |

## Precision and recall by route class

| class | precision | recall | f1 | tp | fp | fn |
| --- | --- | --- | --- | --- | --- | --- |
| noise | 99.2% | 96.7% | 97.9% | 4061 | 32 | 139 |
| persistence | 92.9% | 85.5% | 89.1% | 1539 | 117 | 261 |
| structure | 93.0% | 97.3% | 95.1% | 5255 | 396 | 145 |

## Stage 1 and Stage 2 rates

| true_class | N | n | stage1_successes | stage1_rate | stage1_95_ci | stage2_successes | stage2_forwarded | stage2_rate | stage2_95_ci |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| structure | 60 | 1800 | 1780 | 98.9% | [98.3%, 99.3%] | 1753 | 1753 | 100.0% | [99.8%, 100.0%] |
| structure | 150 | 1800 | 1792 | 99.6% | [99.1%, 99.8%] | 1766 | 1766 | 100.0% | [99.8%, 100.0%] |
| structure | 400 | 1800 | 1800 | 100.0% | [99.8%, 100.0%] | 1736 | 1736 | 100.0% | [99.8%, 100.0%] |
| persistence | 60 | 600 | 596 | 99.3% | [98.3%, 99.7%] | 391 | 391 | 100.0% | [99.0%, 100.0%] |
| persistence | 150 | 600 | 600 | 100.0% | [99.4%, 100.0%] | 563 | 563 | 100.0% | [99.3%, 100.0%] |
| persistence | 400 | 600 | 600 | 100.0% | [99.4%, 100.0%] | 585 | 585 | 100.0% | [99.3%, 100.0%] |
| noise | 60 | 1400 | 1272 | 90.9% | [89.2%, 92.3%] | n/a | n/a | n/a | n/a |
| noise | 150 | 1400 | 1389 | 99.2% | [98.6%, 99.6%] | n/a | n/a | n/a | n/a |
| noise | 400 | 1400 | 1400 | 100.0% | [99.7%, 100.0%] | n/a | n/a | n/a | n/a |

## Route counts by signal subtype and sample length

| subtype | runs | noise | persistence | structure | unidentified |
| --- | --- | --- | --- | --- | --- |
| ar1 (N=60) | 200 | 4 | 105 | 91 | 0 |
| ar1 (N=150) | 200 | 0 | 182 | 18 | 0 |
| ar1 (N=400) | 200 | 0 | 200 | 0 | 0 |
| finite_memory_ar1 (N=60, p=0.1) | 200 | 184 | 0 | 16 | 0 |
| finite_memory_ar1 (N=60, p=0.2) | 200 | 177 | 0 | 23 | 0 |
| finite_memory_ar1 (N=60, p=0.3) | 200 | 172 | 0 | 28 | 0 |
| finite_memory_ar1 (N=150, p=0.1) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ar1 (N=150, p=0.2) | 200 | 199 | 0 | 1 | 0 |
| finite_memory_ar1 (N=150, p=0.3) | 200 | 196 | 0 | 4 | 0 |
| finite_memory_ar1 (N=400, p=0.1) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.2) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ar1 (N=400, p=0.3) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ma1 (N=60, p=0.1) | 200 | 189 | 0 | 11 | 0 |
| finite_memory_ma1 (N=60, p=0.2) | 200 | 184 | 0 | 16 | 0 |
| finite_memory_ma1 (N=60, p=0.3) | 200 | 180 | 0 | 20 | 0 |
| finite_memory_ma1 (N=150, p=0.1) | 200 | 197 | 0 | 3 | 0 |
| finite_memory_ma1 (N=150, p=0.2) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ma1 (N=150, p=0.3) | 200 | 197 | 0 | 3 | 0 |
| finite_memory_ma1 (N=400, p=0.1) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ma1 (N=400, p=0.2) | 200 | 200 | 0 | 0 | 0 |
| finite_memory_ma1 (N=400, p=0.3) | 200 | 200 | 0 | 0 | 0 |
| random_walk (N=60) | 200 | 0 | 150 | 50 | 0 |
| random_walk (N=150) | 200 | 0 | 192 | 8 | 0 |
| random_walk (N=400) | 200 | 0 | 194 | 6 | 0 |
| random_walk_drift (N=60) | 200 | 0 | 136 | 64 | 0 |
| random_walk_drift (N=150) | 200 | 0 | 189 | 11 | 0 |
| random_walk_drift (N=400) | 200 | 0 | 191 | 9 | 0 |
| trend_only (N=60, SNR=2.0) | 200 | 0 | 11 | 189 | 0 |
| trend_only (N=60, SNR=5.0) | 200 | 0 | 5 | 195 | 0 |
| trend_only (N=60, SNR=10.0) | 200 | 0 | 10 | 190 | 0 |
| trend_only (N=150, SNR=2.0) | 200 | 0 | 5 | 195 | 0 |
| trend_only (N=150, SNR=5.0) | 200 | 0 | 4 | 196 | 0 |
| trend_only (N=150, SNR=10.0) | 200 | 0 | 17 | 183 | 0 |
| trend_only (N=400, SNR=2.0) | 200 | 0 | 3 | 197 | 0 |
| trend_only (N=400, SNR=5.0) | 200 | 0 | 13 | 187 | 0 |
| trend_only (N=400, SNR=10.0) | 200 | 0 | 48 | 152 | 0 |
| trend_seasonality (N=60, SNR=2.0) | 200 | 6 | 0 | 194 | 0 |
| trend_seasonality (N=60, SNR=5.0) | 200 | 0 | 0 | 200 | 0 |
| trend_seasonality (N=60, SNR=10.0) | 200 | 0 | 0 | 200 | 0 |
| trend_seasonality (N=150, SNR=2.0) | 200 | 2 | 0 | 198 | 0 |
| trend_seasonality (N=150, SNR=5.0) | 200 | 0 | 0 | 200 | 0 |
| trend_seasonality (N=150, SNR=10.0) | 200 | 0 | 0 | 200 | 0 |
| trend_seasonality (N=400, SNR=2.0) | 200 | 0 | 0 | 200 | 0 |
| trend_seasonality (N=400, SNR=5.0) | 200 | 0 | 0 | 200 | 0 |
| trend_seasonality (N=400, SNR=10.0) | 200 | 0 | 0 | 200 | 0 |
| variance_shift (N=60, SNR=2.0) | 200 | 14 | 0 | 186 | 0 |
| variance_shift (N=60, SNR=5.0) | 200 | 0 | 1 | 199 | 0 |
| variance_shift (N=60, SNR=10.0) | 200 | 0 | 0 | 200 | 0 |
| variance_shift (N=150, SNR=2.0) | 200 | 6 | 0 | 194 | 0 |
| variance_shift (N=150, SNR=5.0) | 200 | 0 | 0 | 200 | 0 |
| variance_shift (N=150, SNR=10.0) | 200 | 0 | 0 | 200 | 0 |
| variance_shift (N=400, SNR=2.0) | 200 | 0 | 0 | 200 | 0 |
| variance_shift (N=400, SNR=5.0) | 200 | 0 | 0 | 200 | 0 |
| variance_shift (N=400, SNR=10.0) | 200 | 0 | 0 | 200 | 0 |
| white_noise (N=60) | 200 | 186 | 0 | 14 | 0 |
| white_noise (N=150) | 200 | 200 | 0 | 0 | 0 |
| white_noise (N=400) | 200 | 200 | 0 | 0 | 0 |

## Diffuse-noise detection detail

| subtype | noise_parameter | noise | structure |
| --- | --- | --- | --- |
| finite_memory_ar1 | 0.100 | 584 | 16 |
| finite_memory_ar1 | 0.200 | 576 | 24 |
| finite_memory_ar1 | 0.300 | 568 | 32 |
| finite_memory_ma1 | 0.100 | 586 | 14 |
| finite_memory_ma1 | 0.200 | 584 | 16 |
| finite_memory_ma1 | 0.300 | 577 | 23 |
| white_noise | n/a | 586 | 14 |
