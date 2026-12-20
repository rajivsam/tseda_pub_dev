# Synthetic Data Study Results

Replications per cell: 1.

## Null false-positive control

| subtype | sample_length | method | false_positive_trend_rate | false_positive_seasonality_rate |
| --- | --- | --- | --- | --- |
| ar1 | 60 | tseda_without_persistence_screen | 0.0% | 0.0% |

## Component recovery and residual diagnostics

| subtype | sample_length | snr | method | trend_rmse_mean | seasonality_rmse_mean | durbin_watson_mean | dw_converged_rate | verified_period_rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| short_terminal_regime | 60 | 5.000 | tseda_without_persistence_screen | n/a | n/a | n/a | n/a | 0.0% |
| trend_seasonality | 60 | 5.000 | tseda_without_persistence_screen | 0.120 | 0.298 | 2.448 | 100.0% | 100.0% |
| variance_shift | 60 | 5.000 | tseda_without_persistence_screen | n/a | 0.415 | 2.243 | 100.0% | 100.0% |

## Variance-shift detection

| sample_length | snr | method | change_point_hit_rate | change_point_location_error_mean | detected_change_point_count_mean |
| --- | --- | --- | --- | --- | --- |
| 60 | 5.000 | tseda_without_persistence_screen | 1.000 | 0.000 | 2.000 |
