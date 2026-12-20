# Trend-only suitability bug report

## Status

**Open for package-side analysis and correction.**

This report records a confirmed mismatch between the trend-only simulation case and the package process-classification decision. It does not prescribe a final fix. The classification rule should be corrected in the `tseda` package only after evaluating the false-positive consequences for stationary persistent processes, random walks, drifted random walks, and other boundary cases.

## Summary

A smooth deterministic logistic trend with additive Gaussian noise is classified predominantly as `stochastic_persistence` rather than `deterministic_trend`. The consequence is that decomposition suitability is reported as unsuitable for the large majority of trend-only simulations.

In the complete 9,000-case simulation artifact, trend-only suitability was:

| Sample length | Suitable process cases | Process-suitability rate | Reported simulation suitability rate |
|---:|---:|---:|---:|
| 60 | 54/600 | 9.00% | 7.50% |
| 150 | 37/600 | 6.17% | 5.83% |
| 400 | 6/600 | 1.00% | 1.00% |

The dominant process classification was `stochastic_persistence`: 546/600 cases at \(N=60\), 563/600 at \(N=150\), and 594/600 at \(N=400\).

This behavior has been reproduced with the installed publication distribution reporting `tseda 4.0.1`. It is therefore not limited to interpretation of the retained 4.0.0 results.

## Evidence provenance

The complete retained simulation artifact is:

- `results/simulation-full-3.8/simulation_study_raw.csv`
- 9,000 rows
- recorded distribution: `tseda 4.0.0`
- recorded upstream commit: `69234a2cb289ecd76629dfc9b68a4dce3d95860c`

The directory name `simulation-full-3.8` is historical and does not match the version recorded in its own environment metadata. The separate `results/simulation-full-4.0.0/` directory is incomplete, containing 2,779 rows, and should not be treated as the primary 9,000-case result.

A small matched runtime check used the publication environment pinned to `tseda==4.0.1`. Package-distribution metadata reports 4.0.1, while the package's internal `__version__` value reports 4.0.0. Both values should be retained in package investigation provenance.

## Simulated signal

The trend-only generator is in `software/tseda/experiments/run_simulation_study.py`.

It constructs:

\[
x_t = 2/\left[1+\exp(-z_t)\right] + \epsilon_t,
\]

where:

- \(z_t\) is evenly spaced from -3 to 3;
- \(\epsilon_t\sim N(0,\sigma_\epsilon^2)\);
- \(\sigma_\epsilon=\operatorname{sd}(x_t)/\sqrt{\mathrm{SNR}}\);
- SNR is 2, 5, or 10;
- sample length is 60, 150, or 400.

The known DGP has a deterministic monotonic trend and no periodic component.

The observed poor performance is therefore not attributable to an absent or extremely weak signal. At SNR 5, the median linear-trend \(R^2\) recorded by the classifier was approximately 0.82 for trend-only cases. The poor decision is occurring despite substantial direct evidence of a trend.

## Observed behavior

In the complete 4.0.0 artifact, trend-only process classifications were:

| Sample length | Deterministic trend | Mixed | Stochastic persistence |
|---:|---:|---:|---:|
| 60 | 13 | 41 | 546 |
| 150 | 2 | 35 | 563 |
| 400 | 0 | 6 | 594 |

Median diagnostic evidence across the trend-only cases was:

| Diagnostic | Median |
|---|---:|
| Level ADF p-value | 0.8580 |
| ADF with trend p-value | \(1.50\times10^{-8}\) |
| Linear trend \(R^2\) | 0.8227 |
| Differenced leading-eigenvalue ratio | 0.3754 |
| Lag-one autocorrelation | 0.8332 |

Thus, the series is highly persistent in the level, appears smooth in finite samples, and becomes less concentrated after differencing. These characteristics resemble stochastic persistence to the current rule, but the same series is also well described by a deterministic trend and rejects the unit root when an ADF trend term is included.

## Controlling classifier path

The relevant implementation is `software/tseda/src/tseda/decomposition/process_diagnostics.py`.

The classifier computes a six-indicator persistence score using:

1. leading level eigenvalue concentration;
2. eigenspectrum decay slope and fit;
3. leading EOF smoothness;
4. concentration after first differencing;
5. level ADF versus differenced ADF behavior;
6. KPSS level evidence.

Persistence is supported when the score reaches at least five, or when a separate high-persistence fallback is satisfied. The fallback uses lag-one autocorrelation and low concentration after differencing.

For the retained trend-only cases:

- the leading-eigenvalue indicator fires in all cases;
- the smooth-EOF indicator fires in approximately 98% of persistence-classified cases;
- the differencing indicator fires in approximately 99.7% of persistence-classified cases;
- the ADF level/difference indicator fires in approximately 98.7% of persistence-classified cases;
- the KPSS indicator fires in all persistence-classified cases;
- the high-persistence fallback fires in approximately 98.0% of all trend-only cases.

The current ordering therefore assigns `stochastic_persistence` before ordinary trend support is considered. Once persistence is assigned, decomposition is marked unsuitable.

## Specific suspicious condition

A late deterministic-trend override attempts to rescue `indeterminate` or `stochastic_persistence` cases. It currently requires all of the following:

- classification is `indeterminate` or `stochastic_persistence`;
- ADF without trend has \(p\leq0.05\);
- ADF with trend has \(p\leq0.05\);
- trend evidence is supported;
- no verified periodic component exists.

The requirement that the ADF without a trend term reject is statistically inconsistent with the likely evidence pattern for a trend-stationary deterministic series. A deterministic trend may be nonstationary around its level process, so the level ADF can fail to reject, while ADF with a trend can reject the remaining unit-root hypothesis.

In the trend-only evidence:

- 86.17% satisfied trend-ADF rejection plus linear trend \(R^2\geq0.30\);
- only 0.056% additionally satisfied level-ADF rejection.

For the 600 AR(1) null cases:

- only 2.83% met the trend-ADF-plus-trend-fit candidate condition;
- 1.5% met the current full override condition.

These counts indicate that the current requirement may suppress an available discriminating signal, but they do not by themselves establish the correct final rule. The false-positive behavior of any relaxed rule must be tested against random walks, drifted random walks, AR(1), nonlinear stochastic trends, broken trends, and short noisy series.

## Alternative explanations checked

### 1. The trend-only generator is weak or malformed

Not supported as the main explanation.

The signal is a known deterministic logistic curve, and median recorded linear trend \(R^2\) is approximately 0.82. The SNR definition is also internally consistent: noise variance is set from the variance of the deterministic signal divided by the requested SNR.

### 2. The diffuse-noise threshold \(r_5\) rejects the series

Not supported.

The trend-only failures are labeled `stochastic_persistence`, not `diffuse_noise`. The issue occurs after the series passes the diffuse-noise concentration gate.

### 3. Window refinement selects an unsuitable window

Not supported as the controlling cause.

A direct 4.0.1 check repeated matched noisy logistic trends with fixed windows of 5, 10, 24, and 48. The same persistence classification occurred across those windows. At SNR 5, 30-replicate checks produced 16.7% suitability at \(N=60\), 3.3% at \(N=150\), and 0% at \(N=400\), consistently across tested windows.

Window selection may still affect other diagnostics, but it does not explain the dominant failure mode in the available evidence.

### 4. Increasing SNR solves the decision problem

Not supported.

The full artifact's trend-only suitability rates remained low at SNR 2, 5, and 10. The issue is structural: even as trend strength increases, the persistence indicators continue to classify the smooth deterministic level path as stochastic persistence.

### 5. The exact noiseless trend should always be a passing case

Only partly supported.

A noiseless 240-observation logistic trend is used by the existing test and passes as `deterministic_trend`. The noiseless behavior at \(N=60\), however, was not reliable under the same logic in a direct check, and noisy series at the simulation lengths remain the relevant operational case. The current unit test therefore does not protect the simulation behavior.

## Test-coverage gap

The existing test `test_trend_only_series_is_not_claimed_periodic` verifies that one noiseless 240-observation logistic trend is not assigned a periodic component. It does not assert the robust recovery of deterministic trend for noisy study cases.

The simulation test `test_random_walk_drift_and_trend_only_boundary_cases` verifies only that the generated trend-only case has a known trend and no seasonality. It does not assert process classification, suitability, or detected trend output for that case.

A package fix should add explicit tests for:

- trend-only logistic signals at \(N\in\{60,150,400\}\);
- SNR 2, 5, and 10;
- process label and suitability separately;
- decomposition/grouping outcome separately;
- no false periodic component;
- stationary AR(1) at the same lengths;
- random walk and drifted random walk;
- weak, moderate, and strong deterministic trend;
- linear and nonlinear deterministic trends;
- level shifts or broken trends where a single deterministic trend claim may not be warranted.

## Separate simulation-metric issue

The simulation's `suitable` field is not a pure process-suitability metric.

The estimator returns `suitable = False` when either:

1. process assessment says the series is unsuitable; or
2. automatic grouping returns no grouping, even if the process assessment was suitable.

This combines process identification with downstream grouping/reconstruction behavior. At \(N=60\), for example, 9.0% of trend-only cases had process suitability, while only 7.5% were reported as suitable by the simulation runner.

The exact `deterministic_trend` cases were especially affected: all 13 process-suitable cases at \(N=60\) were classified as deterministic trend, but only 4 were reported suitable by the combined metric.

Publication reporting should separate:

- process suitability;
- decision state (`proceed`, `stop`, or `qualify`);
- successful grouping;
- retained trend component;
- retained seasonality component;
- verified period;
- reconstruction diagnostics.

## Questions for package-side investigation

1. Why is deterministic trend evidence evaluated only after persistence support, when several persistence indicators are nonspecific to stochastic versus deterministic smoothness?
2. Is the requirement for both level-ADF and trend-ADF rejection intentional, or is it an incorrect application of unit-root testing?
3. Should trend-ADF rejection plus strong trend fit produce an explicit `deterministic_trend` branch before the generic persistence branch?
4. Should the high-persistence fallback be suppressed or qualified when trend-ADF and direct trend-fit evidence support a trend-stationary interpretation?
5. Can a deterministic trend be represented without requiring a linear-trend fit that is too restrictive for nonlinear curves?
6. What role should KPSS play when a deterministic trend is present but the KPSS test is level-stationarity oriented?
7. Should persistence, periodicity, and deterministic trend produce a structured multi-evidence result rather than mutually overriding labels?
8. Are the spectral indicators intended to classify process type, or only to screen against deterministic decomposition?
9. What confidence interval or uncertainty estimate is needed before the new rule is accepted as corrected rather than merely tuned to this logistic DGP?
10. Which existing AR(1) and random-walk protections constrain the package fix?

## Acceptance criteria for a correction

A package correction should be considered ready for simulation rerun only when all of the following are demonstrated:

1. The intended statistical rationale for distinguishing trend-stationary deterministic trend from stochastic persistence is documented.
2. The rule is expressed in implementation terms and is not overfit to a single logistic curve.
3. Noisy logistic trend-only cases are recovered at a materially useful rate across the study lengths and SNRs.
4. No verified false periodicity is introduced by the correction.
5. AR(1), random-walk, and drifted-random-walk false-suitability rates remain controlled and are compared with the current baseline.
6. Deterministic trend recognition does not rely solely on sample length, SNR, or a selected SSA window.
7. Process suitability and grouping success are recorded and summarized separately.
8. Focused package tests pass, including the new regression tests and existing persistence tests.
9. The corrected package version and commit are recorded before rerunning the publication simulation.
10. Any resulting manuscript claims use the corrected version's regenerated and audited evidence, not the current trend-only rates.

## Recommended package investigation sequence

1. Reproduce the issue with one fixed noisy logistic series and print all diagnostic values.
2. Trace the exact persistence-score and fallback branches that assign `stochastic_persistence`.
3. Compare the same diagnostics for a random walk, AR(1), and drifted random walk.
4. Evaluate candidate trend-rescue rules without changing the package defaults.
5. Measure trend-only recovery and null-process false positives across the full simulation matrix.
6. Select the simplest statistically defensible correction.
7. Add focused unit tests and outcome-level assertions.
8. Run the package test suite and focused simulation checks.
9. Bump and record the corrected package version.
10. Return the verified rule, package commit, and regenerated results to the publication workspace.

## Reproduction snippets

### Inspect one noisy trend-only case

```python
import numpy as np
import pandas as pd
from tseda.notebook_api import NotebookThreeStepAPI

n = 150
snr = 5.0
rng = np.random.default_rng(20261126)
trend = 2.0 / (1.0 + np.exp(-np.linspace(-3.0, 3.0, n)))
y = trend + rng.standard_normal(n) * np.std(trend) / np.sqrt(snr)
series = pd.Series(y, index=pd.date_range("2020-01-01", periods=n, freq="D"))

api = NotebookThreeStepAPI(series)
analysis = api._ensure_ssa().get_process_analysis(scope="full_series")
print(analysis.process_classification)
print(analysis.decomposition_suitability)
print(analysis.evidence.to_dict())
```

### Required matched comparison

Run the same diagnostic extraction for:

```python
# Trend-only logistic signal
# Stationary AR(1), phi = 0.8
# Random walk without drift
# Random walk with drift 0.1
```

Compare at \(N=60,150,400\), SNR 2, 5, and 10 where SNR applies, with identical seeds and replications.

## Current publication consequence

Until a package correction is implemented, tested, versioned, and rerun, the manuscript should not present the low trend-only suitability rate as a stable property of the workflow or interpret it as an expected operating boundary. It is evidence of a classification defect or unresolved rule-design issue.

The present results can be retained for diagnosis and provenance, but trend-only performance claims should remain blocked from final publication use.
