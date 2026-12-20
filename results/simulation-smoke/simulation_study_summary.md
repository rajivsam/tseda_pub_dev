# Synthetic Data Study Results

Replications per cell: 1.

## Null false-positive control

| subtype | sample_length | method | false_positive_trend_rate | false_positive_seasonality_rate | decision_stop_rate | decision_qualify_rate | decision_proceed_rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ar1 | 60 | tseda | 0.0% | 0.0% | 1.000 | 0.000 | 0.000 |
| random_walk | 60 | tseda | 0.0% | 0.0% | 1.000 | 0.000 | 0.000 |
| random_walk_drift | 60 | tseda | 0.0% | 0.0% | 1.000 | 0.000 | 0.000 |

## Component recovery and residual diagnostics

| subtype | sample_length | snr | method | trend_rmse_mean | seasonality_rmse_mean | durbin_watson_mean | dw_converged_rate | verified_period_rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| short_terminal_regime | 60 | 5.000 | tseda | 0.428 | 0.865 | n/a | n/a | 0.0% |
| trend_only | 60 | 5.000 | tseda | 0.961 | n/a | 2.540 | 0.0% | 100.0% |
| trend_seasonality | 60 | 5.000 | tseda | 0.076 | 0.204 | 3.002 | 0.0% | 100.0% |
| variance_shift | 60 | 5.000 | tseda | 0.147 | 0.258 | 2.420 | 100.0% | 100.0% |

## Variance-shift detection

| sample_length | snr | method | change_point_hit_rate | change_point_location_error_mean | detected_change_point_count_mean |
| --- | --- | --- | --- | --- | --- |
| 60 | 5.000 | tseda | 1.000 | 0.000 | 1.000 |
