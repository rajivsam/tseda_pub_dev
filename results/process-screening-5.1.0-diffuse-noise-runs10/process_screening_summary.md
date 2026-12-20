# 5.1.0 Process-Screening Simulation Results

Runs per cell: 200.

## Confusion matrix

| true_class | noise | persistence | structure |
| --- | --- | --- | --- |
| noise | 3742 | 0 | 98 |
| persistence | 4 | 1620 | 266 |
| structure | 28 | 122 | 5520 |

## Power and false-route rates

| metric | successes | denominator | estimate | wilson_lower | wilson_upper |
| --- | --- | --- | --- | --- | --- |
| structure_stage1_retention | 5642 | 5670 | 0.995 | 0.993 | 0.997 |
| structure_stage2_conditional_power | 5520 | 5642 | 0.978 | 0.974 | 0.982 |
| structure_end_to_end_power | 5520 | 5670 | 0.974 | 0.969 | 0.977 |
| persistence_stage1_retention | 1886 | 1890 | 0.998 | 0.995 | 0.999 |
| persistence_stage2_conditional_power | 1620 | 1886 | 0.859 | 0.843 | 0.874 |
| persistence_end_to_end_power | 1620 | 1890 | 0.857 | 0.841 | 0.872 |
| noise_detection | 3742 | 3840 | 0.974 | 0.969 | 0.979 |
| noise_to_structure | 98 | 3840 | 0.026 | 0.021 | 0.031 |
| noise_to_persistence | 0 | 3840 | 0.000 | 0.000 | 0.001 |
| noise_to_noise | 3742 | 3840 | 0.974 | 0.969 | 0.979 |
| persistence_to_structure | 266 | 1890 | 0.141 | 0.126 | 0.157 |
| persistence_to_persistence | 1620 | 1890 | 0.857 | 0.841 | 0.872 |
| persistence_to_noise | 4 | 1890 | 0.002 | 0.001 | 0.005 |
| structure_to_structure | 5520 | 5670 | 0.974 | 0.969 | 0.977 |
| structure_to_persistence | 122 | 5670 | 0.022 | 0.018 | 0.026 |
| structure_to_noise | 28 | 5670 | 0.005 | 0.003 | 0.007 |
| subtype_ar1_structure | 113 | 630 | 0.179 | 0.151 | 0.211 |
| subtype_finite_memory_ar1_structure | 40 | 1520 | 0.026 | 0.019 | 0.036 |
| subtype_finite_memory_ma1_structure | 58 | 1890 | 0.031 | 0.024 | 0.039 |
| subtype_random_walk_structure | 68 | 630 | 0.108 | 0.086 | 0.135 |
| subtype_random_walk_drift_structure | 85 | 630 | 0.135 | 0.110 | 0.164 |
| subtype_trend_only_structure | 1769 | 1890 | 0.936 | 0.924 | 0.946 |
| subtype_trend_seasonality_structure | 1882 | 1890 | 0.996 | 0.992 | 0.998 |
| subtype_variance_shift_structure | 1869 | 1890 | 0.989 | 0.983 | 0.993 |
| subtype_white_noise_structure | 0 | 430 | 0.000 | 0.000 | 0.009 |

Confidence intervals use the Wilson 95% interval. The 10-run/cell iteration is exploratory, not calibrated.
