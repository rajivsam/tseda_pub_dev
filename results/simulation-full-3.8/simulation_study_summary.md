# Synthetic Data Study Results

Replications per cell: 200.

## Null false-positive control

| subtype | sample_length | method | false_positive_trend_rate | false_positive_seasonality_rate | decision_stop_rate | decision_qualify_rate | decision_proceed_rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ar1 | 60 | tseda | 2.5% | 5.5% | 0.880 | 0.000 | 0.120 |
| ar1 | 150 | tseda | 4.0% | 6.5% | 0.910 | 0.000 | 0.090 |
| ar1 | 400 | tseda | 2.5% | 6.0% | 0.940 | 0.000 | 0.060 |
| random_walk | 60 | tseda | 0.5% | 1.5% | 0.985 | 0.000 | 0.015 |
| random_walk | 150 | tseda | 0.5% | 0.5% | 0.990 | 0.000 | 0.010 |
| random_walk | 400 | tseda | 1.0% | 0.0% | 0.985 | 0.000 | 0.015 |
| random_walk_drift | 60 | tseda | 2.0% | 3.0% | 0.955 | 0.000 | 0.045 |
| random_walk_drift | 150 | tseda | 0.0% | 0.5% | 0.995 | 0.000 | 0.005 |
| random_walk_drift | 400 | tseda | 0.0% | 0.0% | 1.000 | 0.000 | 0.000 |

## Component recovery and residual diagnostics

| subtype | sample_length | snr | method | trend_rmse_mean | seasonality_rmse_mean | durbin_watson_mean | dw_converged_rate | verified_period_rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| short_terminal_regime | 60 | 2.000 | tseda | 0.360 | 0.684 | 2.223 | 43.9% | 24.5% |
| short_terminal_regime | 60 | 5.000 | tseda | 0.366 | 0.702 | 2.990 | 26.7% | 30.0% |
| short_terminal_regime | 60 | 10.000 | tseda | 0.378 | 0.748 | 3.304 | 23.9% | 23.0% |
| short_terminal_regime | 150 | 2.000 | tseda | 0.364 | 0.706 | 2.799 | 25.0% | 9.5% |
| short_terminal_regime | 150 | 5.000 | tseda | 0.403 | 0.786 | 3.019 | 47.1% | 8.5% |
| short_terminal_regime | 150 | 10.000 | tseda | 0.415 | 0.813 | 3.286 | 28.6% | 7.0% |
| short_terminal_regime | 400 | 2.000 | tseda | 0.363 | 0.714 | 3.219 | 25.0% | 6.0% |
| short_terminal_regime | 400 | 5.000 | tseda | 0.394 | 0.775 | 3.467 | 22.2% | 9.0% |
| short_terminal_regime | 400 | 10.000 | tseda | 0.400 | 0.780 | 3.261 | 32.1% | 14.0% |
| trend_only | 60 | 2.000 | tseda | 0.796 | n/a | 2.496 | 50.0% | 7.0% |
| trend_only | 60 | 5.000 | tseda | 0.901 | n/a | 2.462 | 44.4% | 9.0% |
| trend_only | 60 | 10.000 | tseda | 0.928 | n/a | 2.516 | 33.3% | 4.5% |
| trend_only | 150 | 2.000 | tseda | 0.805 | n/a | 2.239 | 100.0% | 5.5% |
| trend_only | 150 | 5.000 | tseda | 0.870 | n/a | 2.291 | 85.7% | 7.0% |
| trend_only | 150 | 10.000 | tseda | 0.919 | n/a | 2.370 | 70.0% | 5.0% |
| trend_only | 400 | 2.000 | tseda | 0.816 | n/a | 2.323 | 100.0% | 1.0% |
| trend_only | 400 | 5.000 | tseda | 0.908 | n/a | 2.001 | 100.0% | 0.5% |
| trend_only | 400 | 10.000 | tseda | 0.939 | n/a | 2.162 | 100.0% | 1.5% |
| trend_seasonality | 60 | 2.000 | tseda | 0.178 | 0.309 | 2.698 | 37.5% | 100.0% |
| trend_seasonality | 60 | 5.000 | tseda | 0.122 | 0.225 | 2.831 | 20.0% | 100.0% |
| trend_seasonality | 60 | 10.000 | tseda | 0.084 | 0.165 | 2.868 | 15.5% | 100.0% |
| trend_seasonality | 150 | 2.000 | tseda | 0.183 | 0.314 | 2.822 | 25.5% | 100.0% |
| trend_seasonality | 150 | 5.000 | tseda | 0.121 | 0.228 | 2.881 | 19.0% | 100.0% |
| trend_seasonality | 150 | 10.000 | tseda | 0.091 | 0.167 | 2.879 | 19.0% | 100.0% |
| trend_seasonality | 400 | 2.000 | tseda | 0.177 | 0.321 | 2.882 | 18.5% | 100.0% |
| trend_seasonality | 400 | 5.000 | tseda | 0.125 | 0.223 | 2.893 | 19.5% | 100.0% |
| trend_seasonality | 400 | 10.000 | tseda | 0.093 | 0.170 | 2.877 | 19.0% | 100.0% |
| variance_shift | 60 | 2.000 | tseda | 0.200 | 0.401 | 2.520 | 46.5% | 97.0% |
| variance_shift | 60 | 5.000 | tseda | 0.179 | 0.293 | 2.658 | 37.5% | 100.0% |
| variance_shift | 60 | 10.000 | tseda | 0.125 | 0.226 | 2.864 | 17.0% | 100.0% |
| variance_shift | 150 | 2.000 | tseda | 0.214 | 0.395 | 2.656 | 38.0% | 100.0% |
| variance_shift | 150 | 5.000 | tseda | 0.169 | 0.297 | 2.809 | 25.0% | 100.0% |
| variance_shift | 150 | 10.000 | tseda | 0.125 | 0.226 | 2.908 | 13.0% | 100.0% |
| variance_shift | 400 | 2.000 | tseda | 0.216 | 0.390 | 2.765 | 35.5% | 100.0% |
| variance_shift | 400 | 5.000 | tseda | 0.168 | 0.305 | 2.890 | 17.0% | 100.0% |
| variance_shift | 400 | 10.000 | tseda | 0.127 | 0.230 | 2.876 | 21.5% | 100.0% |

## Variance-shift detection

| sample_length | snr | method | change_point_hit_rate | change_point_location_error_mean | detected_change_point_count_mean |
| --- | --- | --- | --- | --- | --- |
| 60 | 2.000 | tseda | 0.905 | 2.321 | 1.360 |
| 60 | 5.000 | tseda | 0.965 | 1.925 | 1.350 |
| 60 | 10.000 | tseda | 0.900 | 2.551 | 1.135 |
| 150 | 2.000 | tseda | 1.000 | 2.175 | 1.745 |
| 150 | 5.000 | tseda | 1.000 | 1.825 | 1.490 |
| 150 | 10.000 | tseda | 0.995 | 2.150 | 1.380 |
| 400 | 2.000 | tseda | 1.000 | 2.225 | 1.940 |
| 400 | 5.000 | tseda | 1.000 | 2.675 | 1.735 |
| 400 | 10.000 | tseda | 1.000 | 1.875 | 1.610 |
