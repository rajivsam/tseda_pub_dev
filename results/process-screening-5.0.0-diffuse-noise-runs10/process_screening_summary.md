# 5.0.0 Process-Screening Simulation Results

Runs per cell: 10.

## Confusion matrix

| true_class | persistence | structure |
| --- | --- | --- |
| noise | 0 | 210 |
| persistence | 81 | 9 |
| structure | 5 | 265 |

## Power and false-route rates

| metric | successes | denominator | estimate | wilson_lower | wilson_upper |
| --- | --- | --- | --- | --- | --- |
| structure_stage1_retention | 270 | 270 | 1.000 | 0.986 | 1.000 |
| structure_stage2_conditional_power | 265 | 270 | 0.981 | 0.957 | 0.992 |
| structure_end_to_end_power | 265 | 270 | 0.981 | 0.957 | 0.992 |
| persistence_stage1_retention | 90 | 90 | 1.000 | 0.959 | 1.000 |
| persistence_stage2_conditional_power | 81 | 90 | 0.900 | 0.821 | 0.946 |
| persistence_end_to_end_power | 81 | 90 | 0.900 | 0.821 | 0.946 |
| noise_detection | 0 | 210 | 0.000 | 0.000 | 0.018 |
| noise_to_structure | 210 | 210 | 1.000 | 0.982 | 1.000 |
| noise_to_persistence | 0 | 210 | 0.000 | 0.000 | 0.018 |
| noise_to_noise | 0 | 210 | 0.000 | 0.000 | 0.018 |
| persistence_to_structure | 9 | 90 | 0.100 | 0.054 | 0.179 |
| persistence_to_persistence | 81 | 90 | 0.900 | 0.821 | 0.946 |
| persistence_to_noise | 0 | 90 | 0.000 | 0.000 | 0.041 |
| structure_to_structure | 265 | 270 | 0.981 | 0.957 | 0.992 |
| structure_to_persistence | 5 | 270 | 0.019 | 0.008 | 0.043 |
| structure_to_noise | 0 | 270 | 0.000 | 0.000 | 0.014 |
| subtype_ar1_structure | 4 | 30 | 0.133 | 0.053 | 0.297 |
| subtype_finite_memory_ar1_structure | 90 | 90 | 1.000 | 0.959 | 1.000 |
| subtype_finite_memory_ma1_structure | 90 | 90 | 1.000 | 0.959 | 1.000 |
| subtype_random_walk_structure | 4 | 30 | 0.133 | 0.053 | 0.297 |
| subtype_random_walk_drift_structure | 1 | 30 | 0.033 | 0.006 | 0.167 |
| subtype_trend_only_structure | 85 | 90 | 0.944 | 0.876 | 0.976 |
| subtype_trend_seasonality_structure | 90 | 90 | 1.000 | 0.959 | 1.000 |
| subtype_variance_shift_structure | 90 | 90 | 1.000 | 0.959 | 1.000 |
| subtype_white_noise_structure | 30 | 30 | 1.000 | 0.886 | 1.000 |

Confidence intervals use the Wilson 95% interval. The 10-run/cell iteration is exploratory, not calibrated.
