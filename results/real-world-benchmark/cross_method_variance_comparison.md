# Cross-method variance comparison

This comparison is computed over each complete series.
The SSA and alternative-method results use the SSA-preprocessed observed series.
STL and MSTL receive the documented period and retain default library settings.

| Dataset | Period | SSA explained | SSA unexplained | STL explained | STL unexplained | MSTL explained | MSTL unexplained | SSA - STL pp | SSA - MSTL pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| monthly_car_sales | 12 | 97.28% | 2.72% | 96.54% | 3.46% | 95.46% | 4.54% | +0.74 | +1.82 |
| uci_air_quality_hourly_co | 24 | 74.82% | 25.18% | 81.68% | 18.32% | 75.52% | 24.48% | -6.86 | -0.70 |
| hyndman_arrivals_quarterly_japan | 4 | 97.29% | 2.71% | 99.06% | 0.94% | 99.18% | 0.82% | -1.77 | -1.89 |
| hyndman_hyndsight_daily_pageviews | 7 | 85.89% | 14.11% | 90.07% | 9.93% | 88.52% | 11.48% | -4.18 | -2.63 |
| hyndman_sunspot_monthly_area | 132 | 73.42% | 26.58% | 74.65% | 25.35% | 65.80% | 34.20% | -1.22 | +7.62 |
| ticket_resolution_hourly_nyc311 | 24 | 80.37% | 19.63% | 74.42% | 25.58% | 68.23% | 31.77% | +5.95 | +12.14 |
| **Mean** | -- | **84.84%** | **15.16%** | **86.07%** | **13.93%** | **82.12%** | **17.88%** | -- | -- |
