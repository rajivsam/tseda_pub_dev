# 5.0.0 Process-Screening Simulation Results

Runs per cell: 10.

## Confusion matrix

| true_class | persistence | structure |
| --- | --- | --- |
| noise | 0 | 30 |
| persistence | 80 | 10 |
| structure | 7 | 263 |

## Power and false-route rates

| metric | successes | denominator | estimate | wilson_lower | wilson_upper |
| --- | --- | --- | --- | --- | --- |
| structure_stage1_retention | 270 | 270 | 1.000 | 0.986 | 1.000 |
| structure_stage2_conditional_power | 263 | 270 | 0.974 | 0.947 | 0.987 |
| structure_end_to_end_power | 263 | 270 | 0.974 | 0.947 | 0.987 |
| persistence_stage1_retention | 90 | 90 | 1.000 | 0.959 | 1.000 |
| persistence_stage2_conditional_power | 80 | 90 | 0.889 | 0.807 | 0.939 |
| persistence_end_to_end_power | 80 | 90 | 0.889 | 0.807 | 0.939 |
| noise_detection | 0 | 30 | 0.000 | 0.000 | 0.114 |
| noise_to_structure | 30 | 30 | 1.000 | 0.886 | 1.000 |
| noise_to_persistence | 0 | 30 | 0.000 | 0.000 | 0.114 |
| noise_to_noise | 0 | 30 | 0.000 | 0.000 | 0.114 |
| persistence_to_structure | 10 | 90 | 0.111 | 0.061 | 0.193 |
| persistence_to_persistence | 80 | 90 | 0.889 | 0.807 | 0.939 |
| persistence_to_noise | 0 | 90 | 0.000 | 0.000 | 0.041 |
| structure_to_structure | 263 | 270 | 0.974 | 0.947 | 0.987 |
| structure_to_persistence | 7 | 270 | 0.026 | 0.013 | 0.053 |
| structure_to_noise | 0 | 270 | 0.000 | 0.000 | 0.014 |
| subtype_ar1_structure | 4 | 30 | 0.133 | 0.053 | 0.297 |
| subtype_random_walk_structure | 1 | 30 | 0.033 | 0.006 | 0.167 |
| subtype_random_walk_drift_structure | 5 | 30 | 0.167 | 0.073 | 0.336 |
| subtype_trend_only_structure | 84 | 90 | 0.933 | 0.862 | 0.969 |
| subtype_trend_seasonality_structure | 90 | 90 | 1.000 | 0.959 | 1.000 |
| subtype_variance_shift_structure | 89 | 90 | 0.989 | 0.940 | 0.998 |
| subtype_white_noise_structure | 30 | 30 | 1.000 | 0.886 | 1.000 |

Confidence intervals use the Wilson 95% interval. The 10-run/cell iteration is exploratory, not calibrated.
