# Window-Refinement Tau Sensitivity Design

## Purpose

Evaluate the window-refinement threshold $\tau$ for a stated $N=200$, SNR 1.5 application.
This replaces the prior Stage 2 persistence-cutoff study.
No real-world benchmark series are used to select the threshold.

## Parameter

The package exposes `window_refinement.min_tail_spread`.
The threshold $\tau$ is the minimum acceptable fraction of total eigenvalue
variance explained by the smallest retained eigenvalue. The test values are:

- 0.15;
- default: 0.10;
- 0.05;
- 0.03.

## Paired synthetic case

For each threshold, run 200 paired trend-plus-period-7 series with additive
Gaussian noise and SNR 1.5. The same seed is used across all four
settings.

## Predeclared interpretation

For the paired design, record the SSA window, observation-scale reconstruction
explained and noise variance, signal/noise component counts and pooled spectral
share, and residual Durbin-Watson statistic. The threshold is supported when
explained variance changes negligibly while lower thresholds add noise-pool
components or variance and the residual remains in the 1.5--2.5 range. Do not
select or endorse a threshold if the four settings produce no meaningful
window or noise-pool difference.

## Confirmation

Rerun the default and smallest threshold on a separate fresh-seed stream.
Report means and paired differences from $\tau=0.10$.

## Outputs

Write all artifacts under `results/sensitivity/` and start every run with an empty
output directory:

- `tau_sensitivity_raw.csv`;
- `tau_sensitivity_summary.csv`;
- `tau_sensitivity_confirmation.csv`;
- `tau_sensitivity_confirmation_summary.csv`;
- `sensitivity_report.md`.

The report table summarizes mean SSA window, explained variance, noise variance,
noise component count, noise spectral share, and residual Durbin-Watson at each
threshold.

## Scope and confirmation language

The result applies only to $N=200$, SNR 1.5, and the declared trend-plus-periodicity
process. Adopters should repeat the procedure with representative series, sample
lengths, noise levels, and application conditions.
