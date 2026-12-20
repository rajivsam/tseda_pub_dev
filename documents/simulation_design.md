# tseda 5.1.1 Process-Screening Simulation Design

## 1. Purpose

The frozen package is `tseda 5.1.1`; record the installed distribution metadata,
module version, upstream commit, Python version, lockfile checksum, and command
for every run. The authoritative implementation is in `software/tseda/experiments/`. Run it
from that package directory or through the publication Make target. The
publication result directory stores generated evidence, but it does not own
simulation implementation.

This simulation evaluates the process-routing performance of `tseda` across
known data-generating processes and false-positive boundary cases. It characterizes
operating behavior for a regularly sampled univariate time series: the package
should distinguish diffuse noise, stochastic persistence, organized structure,
and indeterminate evidence before trend, period, or reconstruction meaning is
assigned.

The package runtime contract is:

1. Stage 1 returns `noise` when the level-series spectrum is diffuse.
2. If organized, Stage 2 checks for affirmative stochastic persistence.
3. Affirmative persistence returns `persistence`; otherwise an organized series
   returns `structure`.
4. Invalid or outside-calibration inputs return `unidentified`.

This is a routing and operating-envelope study, not a claim of universal
process-identification accuracy. An adopter may repeat the same stratified design
using representative series and expert-established truth for an application.
The expert truth must be declared before package outputs are compared.

## 2. Scope and manuscript relationship

The process-screening study uses full-series analysis only. The implementation
must set `analysis_scope=full_series` for every case and must not invoke PELT
segmentation, active-regime selection, terminal-regime controls, or change-point
analysis. PELT and change-point behavior are established implementation choices
and adjacent questions, not contributors to this process-routing result. A
later end-to-end study should assess scope handling and change-point behavior
separately.

The design is aligned with the manuscript's three-step synthetic-study framing:

- process assessment asks whether the selected series has organized or diffuse
  structure and whether persistence is affirmative;
- downstream trend, seasonality, grouping, reconstruction, and residual checks
  are not used to change the process route;
- the proceed, stop, qualify, or unidentified decision is scored separately
  from component recovery and period verification.

An AR(1), or first-order autoregressive, process is
$x_t=\phi x_{t-1}+\epsilon_t$, where $\epsilon_t$ is an innovation. Signal-to-
noise ratio (SNR) compares deterministic signal variance with additive Gaussian
noise variance. A logistic trend is smooth and S-shaped, and period $P$ repeats
every $P$ observations.

The design includes supported signals and intentional finite-sample boundary
cases: diffuse noise, weak finite memory, stationary and persistent AR behavior,
random walks, trend-only signals, trend plus period-7 seasonality, and mixed
series containing structure plus serially dependent errors. These cases test
whether apparent component structure remains defensible and where routing or
human interpretation requires qualification.

Retain sample lengths $N \in \{60,150,400,1000,2000\}$ and SNR values
$\mathrm{SNR} \in \{2,5,10\}$ for additive-noise structured signals. The final
Cartesian matrix must be frozen before validation. Short lengths characterize
finite-sample behavior; 1000- and 2000-observation lengths cover benchmark-scale
and long-series behavior.

The pilot matrix is implementation-and-statistics evidence, not a precision
claim and not an assumed final cell count. The final run count and exact cell
list must be frozen with the held-out validation seed stream.

| Pilot bucket | Reference truth | Exact subtype coverage | Sample lengths | SNR |
|---|---|---|---|---|
| Diffuse noise | Noise | white noise; AR(1) negative/weak $\phi=-0.6,-0.3,0.1,0.2,0.3$; MA(1) $\theta=-0.6,-0.3,0.1,0.2,0.3$ | 60, 150, 400, 1000, 2000 | SNR-free |
| MA boundary noise | Noise with gray-zone boundary | MA(1) $\theta=0.5,0.6,0.8$; record route and `unidentified` outcomes separately | 60, 150, 400, 1000, 2000 | SNR-free |
| AR gray zone | No fixed route target | stationary AR(1) $\phi=0.5,0.6$ | 60, 150, 400, 1000, 2000 | SNR-free |
| Stationary persistence | Persistence | AR(1) $\phi=0.8,0.9,0.95$ | 60, 150, 400, 1000, 2000 | SNR-free |
| Random-walk persistence | Persistence | random walk, drifted random walk | 60, 150, 400, 1000, 2000 | SNR-free |
| Structured smooth signals | Structure | trend-only; trend plus period 7; trend plus period 7 plus AR(1) error (`trend_seasonality_ar1`) | 60, 150, 400, 1000, 2000 | 2, 5, 10 |
| Mixed signals | Mixed; declared route target varies | trend plus AR(1) error at $\phi=0.3,0.8$; trend plus period 7 plus AR(1) error at $\phi=0.3,0.8$; seasonality plus AR(1) error at $\phi=0.3,0.8$ | 60, 150, 400, 1000, 2000 | 2, 5, 10 |

A pilot cell is the Cartesian combination of subtype, sample length, and SNR
where SNR is defined. The pilot matrix must be reported with exact subtype,
parameter, length, SNR, and replication counts before the held-out validation
matrix is frozen.

## 3. Signal organization

### A. Structured signals

These cases have known smooth or seasonal components and should be assigned
`structure` only when Stage 1 finds organization and Stage 2 does not find
affirmative stochastic persistence.

- `trend_only`: logistic trend, no seasonality;
- `trend_seasonality`: logistic trend plus sine period 7;
- `trend_seasonality_ar1`: logistic trend plus sine period 7, with additive
  stationary AR(1) innovations;
- `trend_ar1`: logistic trend with additive stationary AR(1) innovations;
- `seasonality_ar1`: sine period 7 with additive stationary AR(1) innovations.

For `trend_seasonality`, success has separate meanings:

- route success: final route `structure`;
- suitability success: the decomposition-suitability state permits conditional
  reconstruction;
- downstream trend success: retain trend components;
- downstream periodicity success: verify period 7 according to the configured
  periodicity rule;
- decision success: assign the frozen `proceed` or `qualify` expectation.

Mixed cases must be labelled with both process truth and mixed subtype. They
test false stops and false persistence without adding a change-point or scope
conclusion.

### B. Caught by the noise filter

- `white_noise`: independent Gaussian observations;
- `finite_memory_ar1`: finite-memory innovations with
  $\phi\in\{-0.6,-0.3,0.1,0.2,0.3\}$. These negative and weak positive values
  are noise controls.
- `finite_memory_ma1`: finite-memory moving-average innovations with
  $\theta\in\{-0.6,-0.3,0.1,0.2,0.3\}$. These are noise controls.
- no trend, no seasonality, no stochastic persistence.

The reference route is `noise`. This is a false-structure control when
`structure` is observed and a false-persistence control when `persistence` is
observed.

### C. Caught by the persistence filter

- `ar1_phi08`: $x_t=0.8x_{t-1}+\epsilon_t$, initialized at stationarity;
- `ar1_phi09`: $x_t=0.9x_{t-1}+\epsilon_t$, initialized at stationarity;
- `ar1_phi95`: $x_t=0.95x_{t-1}+\epsilon_t$, initialized at stationarity;
- `random_walk`: $x_t=x_{t-1}+\epsilon_t$;
- `random_walk_drift`: $x_t=x_{t-1}+0.1+\epsilon_t$.

The reference route is `persistence`. Random-walk, drifted-random-walk, and
high-persistence AR cases are also explicit false-structure controls.

The AR(1) cases are SNR-free persistence controls. They must not be described
as trend-only or periodicity-free trend evidence. AR(1) $\phi=0.5,0.6$ are
reported separately as gray-zone cases rather than assigned a fixed
persistence or noise truth label.

## 4. Gray zone and mixed-process coverage

Add a persistence transition range rather than concentrating only on weak and
strong values:

- finite-memory AR parameters: $\phi=-0.6,-0.3,0.1,0.2,0.3$ are noise controls;
  $\phi=0.5,0.6$ are gray-zone cases with no fixed route target; $\phi=0.8,0.9,0.95$
  are persistence controls;
- finite-memory MA parameters: $\theta=-0.6,-0.3,0.1,0.2,0.3$ are noise controls;
  $\theta=0.5,0.6,0.8$ are finite-memory boundary cases with no fixed route target.
- random walks, with and without drift;
- trend, seasonality, trend-plus-seasonality, and additive stationary AR(1)
  innovations.

The gray-zone values should be reported at every sample length and not pooled
with weak finite-memory controls. Negative parameters are separate subtypes;
they test sign and direction of dependence rather than being folded into
magnitude-only controls.

Drop `short_terminal_regime`, variance shifts, PELT boundaries, and change-point
outcomes from this study. Those cases introduce scope and boundary questions
that must be assessed in separate end-to-end work.

A trend-only pilot is mandatory. Recent primary-study results showed that only
7.5%, 5.8%, and 1.0% of trend-only series were suitable at $N=60,150,400$,
respectively. This trend-only pattern is a diagnostic warning, not an accepted
result: before setting trend-only acceptance targets, determine whether the
generator, spectral screening, persistence route, or suitability implementation
causes the falling suitability rate.

## 5. Seeds and replication configuration

Use independent, explicitly named seed streams rather than a single master seed:

- `pilot_seed_stream`: implementation, generator, and trend-only diagnosis;
- `calibration_seed_stream`: threshold and generator review, when calibration is
  performed;
- `validation_seed_stream`: frozen held-out validation;
- `application_bootstrap_seed_stream`: stratified bootstrap resampling only.

The seed schedule must be monotonic and documented, and one deterministic seed
must be assigned to each generated series. Add a `case_id` containing a stable
hash or ordered index of the full cell definition. Validation seeds and validation
cases must not be used to choose thresholds or acceptance targets.

Runs per cell must be configurable. The implementation and batch wrapper accept
`--runs-per-cell` or `RUNS_PER_CELL`. The initial pilot may use 20 or 50 runs per
cell. A full held-out validation requires the run count to be frozen with the
final matrix. Start with 100 replications for validation. Increase or decrease
this configurable run count only after a pilot confidence-width and runtime
review.

Suggested pilot CLI:

```text
python run_process_assessment_study.py \
  --runs-per-cell 50 \
  --batch-size 25 \
  --output-dir ../../../results/process-screening-pilot
```

Suggested full-run CLI:

```text
python run_process_assessment_study.py \
  --runs-per-cell 100 \
  --batch-size B \
  --output-dir ../../../results/process-screening-validation
```

Here 100 is the default held-out replication count and $B$ is the batch size
used for checkpointing. The pilot count is not a precision claim. The final count
must be selected from a declared confidence-width target and the frozen cell
matrix.

## 6. Runtime sizing

The process screen performs one level decomposition and one differenced
decomposition plus ADF, KPSS, autocorrelation, and related small diagnostics.
Downstream trend, grouping, period, reconstruction, and change-point work must
remain separate and must not execute in the routing pilot unless the pilot
explicitly isolates it.

The 255-case smoke measurement took approximately 45 seconds, or 0.176 seconds
per process-screen series. At 100 replications, the exact 255-subtype pilot
matrix becomes 25,500 cases and is estimated at approximately 75 minutes.
This is a planning estimate, not a guarantee. Let $C$ be the frozen number of
process-screen cells, $R$ the frozen runs per cell, and $t$ the measured median
seconds per complete process screen. The planning estimate is

$$
T_{\text{estimate}} \approx C R t.
$$

Use the pilot to measure scaling by sample length and report median and 95th-
percentile runtime, wall-clock elapsed, completed cases, and extrapolated full
runtime. Batch size is separate from replication count. Runtime is a
reproducibility and resource constraint, not a route-performance statistic.

The wrapper should report:

- frozen seed stream and seed schedule;
- runs per cell and completed cases;
- wall-clock elapsed;
- median and 95th-percentile seconds per case by sample length;
- extrapolated runtime for the frozen validation matrix;
- package distribution and module version;
- upstream commit and lockfile checksum.

Do not change the frozen matrix silently after a runtime measurement. If runtime
is too large, reduce batch width, optimize execution, or run a documented smaller
pilot; changes to the validation matrix require a new freeze and repeat.

## 7. Generator formulas and raw outcome fields

Define the deterministic signal $s_t$ before additive noise.

The logistic trend is

$$
s_t=\frac{2}{1+\exp\{-\text{logistic time}_t\}},
$$

where the time coordinate is evenly spaced from $-3$ to $3$ across the series.
The period-7 seasonal component is

$$
p_t=3\sin(2\pi t/7).
$$

For deterministic signal $s_t$, additive Gaussian noise is generated with

$$
\sigma_\epsilon=\frac{\operatorname{sd}(s_t)}{\sqrt{\mathrm{SNR}}},
$$

and $x_t=s_t+\epsilon_t$, $\epsilon_t\sim N(0,\sigma_\epsilon^2)$.
Mixed trend or seasonality plus AR(1) errors use

$$
x_t=s_t+u_t,\qquad u_t=\phi u_{t-1}+\epsilon_t,
$$

with stationary initialization and the selected $\phi$ value. Finite-memory AR
noise is $x_t=\phi x_{t-1}+\epsilon_t$ with
$x_0=\epsilon_0/\sqrt{1-\phi^2}$. Finite-memory MA noise is
$x_t=\epsilon_t+\theta\epsilon_{t-1}$, where $\epsilon_t$ is an independent
standard-normal innovation. Stationary AR, random-walk, and drifted-random-walk
controls use their definitions in this section.

Each raw row should contain:

- `case_id`;
- `analysis_scope`, always `full_series`;
- `true_class`: `noise`, `persistence`, or `structure`;
- `mixed_truth` or `true_subtype` for mixed and gray-zone cases;
- `sample_length`;
- `snr`;
- `noise_parameter`;
- `replication`, `seed`, and `seed_stream`;
- `stage1_route`, `stage1_organized`;
- `stage2_route`, `stage2_persistence_affirmative`;
- `final_process_route`, `unidentified`;
- `decomposition_suitability`, `decision_state`;
- `selected_window`, `window_candidates`, and `rho_l`;
- `diffuse_statistic`, Stage 1 threshold, and Stage 2 threshold;
- ADF level/trend/difference p-values or statistics;
- KPSS level p-value or statistic;
- lag-one autocorrelation;
- downstream trend, seasonality, and verified-period fields only where explicitly
  requested by a separate downstream study;
- `distribution_tseda`, `module_tseda_version`, and `upstream_commit`.

The first-stage and second-stage fields are necessary because `structure` must
not be inferred from the final route alone.

## 8. Power and false-positive calculation

### 8.1 Structural route

For a held-out true structural series,

$$
\operatorname{Power}_{\text{structure}}
=
P(\text{structure}\mid\text{true structure}).
$$

Stage 1 retention is

$$
P(O\mid\text{true structure}),
$$

and Stage 2 conditional power is

$$
P(\text{structure}\mid O,\text{true structure}).
$$

Therefore,

$$
\operatorname{Power}_{\text{structure}}
=
P(O\mid\text{true structure})
P(\text{structure}\mid O,\text{true structure}).
$$

Estimation uses held-out counts:

- $n_s$: true structural series;
- $n_{s,O}$: true structural series retained by Stage 1;
- $n_{s,\text{structure}}$: true structural series routed to `structure`.

Thus

$$
\widehat P(O\mid s)=\frac{n_{s,O}}{n_s},\qquad
\widehat P(\text{structure}\mid O,s)
=\frac{n_{s,\text{structure}}}{n_{s,O}},
$$

and

$$
\widehat{\operatorname{Power}}_{\text{structure}}
=
\frac{n_{s,O}}{n_s}\frac{n_{s,\text{structure}}}{n_{s,O}}
=
\frac{n_{s,\text{structure}}}{n_s}.
$$

Reporting both factors prevents a low pipeline result from being mislabeled as a
single-stage defect.

### 8.2 Persistence route

Analogously,

$$
\widehat{\operatorname{Power}}_{\text{persistence}}
=
\widehat P(O\mid p)
\widehat P(p\mid O,p).
$$

Let $n_p$ be all true persistent series and $n_{p,p}$ be the persistent series
routed to `persistence`. Report $n_{p,O}/n_p$ and $n_{p,p}/n_{p,O}$ separately.

### 8.3 Noise detection

For true noise,

$$
\widehat P(\text{noise}\mid\text{true noise})
=\frac{n_{\text{noise,noise}}}{n_{\text{noise}}}.
$$

Noise detection is reported independently because it is not one minus
structural or persistence power; routes to `unidentified` and the other outcomes
remain visible.

### 8.4 Wilson confidence intervals

For a stratum rate $\hat p=x/n$, use the Wilson 95% interval

$$
\frac{
\hat p+\frac{z^2}{2n}
\pm z\sqrt{
\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}
}
}{1+\frac{z^2}{n}},
\qquad z=1.96.
$$

Report the interval for every stage rate, pipeline route rate, false-route rate,
unidentified share, and decision-state rate. For $n=200$, $x=0$ gives an upper
Wilson false-route bound of approximately $0.018$; $x=1$ gives approximately
$[0.001,0.028]$. Counts and denominators are required even when the interval is
reported.

Wilson intervals are appropriate within independent true-class, subtype, and
sample-length strata. They are not applied directly to weighted application-mix
combinations.

### 8.5 False-route rates

For each true nonstructure class $c$,

$$
\widehat{\operatorname{FPR}}_{c,\text{structure}}
=
\frac{n_{c,\text{structure}}}{n_c},
$$

where $n_c$ is the held-out count in class $c$. Report separate rates for white
noise, weak finite-memory AR/MA, stationary gray-zone AR, random walk, drifted
random walk, mixed trend, and mixed seasonality subtypes.

The analogous false-persistence rate is

$$
\widehat{\operatorname{FPR}}_{c,\text{persistence}}
=
\frac{n_{c,\text{persistence}}}{n_c}
$$

for true noise and true structure classes. Report these rates separately and
never infer one false-route rate from the other.

## 9. Decision-state and application-mix calculation

Route accuracy and decision-state accuracy are separate. A row contributes to
route accuracy by comparing `final_process_route` with `true_class`. It contributes
to decision accuracy only after comparing `decision_state` with the frozen
expected decision for that row.

For each class, report:

- route precision and recall;
- proceed, stop, qualify, and unidentified counts;
- expected-versus-observed decision counts;
- downstream trend and period verification only for rows that executed a separate
  downstream study;
- no downstream change-point or PELT fields in the primary route denominator.

A single application false-route rate is meaningful only after declaring class
proportions $\pi_c$. For structure-route power and nonstructure false-route rates,
compute the weighted estimate

$$
P_{\text{mix}}=\sum_c\pi_c P(\text{result}\mid c).
$$

Do not use a Wilson interval for this weighted combination. Use a stratified
bootstrap:

1. hold the declared application proportions fixed;
2. independently resample held-out series within every true class;
3. calculate the stratum route or decision rate in each replicate;
4. apply $\pi_c$ to the resampled stratum estimates;
5. take the bootstrap distribution of the weighted metric;
6. report its percentile 95% interval and replicate count.

For illustration only, suppose an application mix contains 600 structure, 250
persistence, and 150 noise cases; structural power is $0.90$; persistence false
structure is $0.05$; and noise false structure is $0.02$. The expected
structure-route counts are 540, 12.5, and 3, and precision is

$$
\frac{540}{540+12.5+3}=\frac{540}{555.5}\approx0.9721.
$$

The bootstrap interval must use realized held-out replicates. The $0.9721$ value
is only an arithmetic illustration, not a package result.

## 10. Stratified reporting

The summary should report, for each sample length, SNR, and true class:

- count and proportion in each final route;
- Stage 1 route and Stage 2 outcome counts;
- Wilson 95% intervals for binomial stratum rates;
- unidentified share and reason;
- false-structure and false-persistence rates against every relevant subclass;
- proceed, stop, qualify, repair/re-examine, and unidentified decision counts;
- trend-only, trend-plus-seasonality, and mixed-process route behavior separately;
- selected-window and rho-L summaries;
- ADF, KPSS, lag-one, and diffuse-diagnostic summaries;
- application-mix estimates and stratified-bootstrap intervals.

No aggregate false-route or power estimate should hide sample-length, subtype,
or mixed-process differences.

## 11. Pilot and acceptance criteria

The first implementation task is a pilot, not an assumed fixed large iteration.
The pilot must include trend-only, trend-plus-period-7,
trend-plus-AR(1), seasonality-plus-AR(1), gray-zone AR(1), negative AR/MA, and
representative 60, 150, 400, 1000, and 2000-observation cases.

The pilot succeeds only if it:

- records `analysis_scope=full_series` for every row;
- completes every predeclared pilot cell without duplicate case IDs;
- records both process stages and the final route;
- preserves every unidentified row in its denominator;
- diagnoses the trend-only suitability pattern without changing thresholds;
- identifies mixed-process false stops or false persistence;
- records package, commit, lockfile, seed-stream, runtime, and diagnostic fields;
- produces no PELT, change-point, or active-scope result in the routing table.

After the pilot, freeze generator formulas, seed streams, thresholds, sample
lengths, SNR values, class definitions, expected decision states, and acceptance
targets. Preliminary targets are recommendations only and must not be relabelled
as acceptance criteria before pilot diagnosis:

- noise routing at least 95%;
- persistence routing at least 95%;
- false structure from random walks and high-persistence AR at most 5%;
- false structure from diffuse white, weak AR, and weak MA controls at most 2.5%;
- trend-plus-period-7 structure routing at least 90% in the intended structured
  cells.

Trend-only acceptance is deferred until its falling suitability pattern is
diagnosed. The held-out validation may include trend-only cases, but their target
must be set after the pilot and before validation execution.

A second iteration may add generators or recalculate thresholds only after the
held-out confusion matrix is inspected. It must preserve fixed calibration and
validation splits before claiming process-routing performance. No change in
scope, PELT, or change-point behavior is included in this acceptance result.

## 12. Implementation and report organization

The executable process-screening implementation is
`software/tseda/experiments/run_process_assessment_study.py`. It is invoked from
that package directory or by a publication Make target. The runner should:

- construct one complete series per case ID;
- call the Notebook API with `analysis_scope=full_series`;
- record process-stage evidence and the final process route;
- record decomposition suitability and the frozen expected/observed decision;
- record selected-window and diagnostic fields listed in Section 7;
- preserve package, module, commit, Python, platform, seed, and lockfile provenance;
- write raw, summary, confusion, and environment artifacts under `results/`;
- verify duplicate case IDs and incomplete or missing route fields before completion.

The primary raw artifact should use one row per independent series. The summary
should include route counts, stage counts, Wilson stratum intervals, false-route
rates, decision-state counts, application-mix bootstrap intervals, and runtime
measurements. Environment and checksum records should make the package snapshot
and held-out run reproducible.

This layout mirrors the manuscript treatment of synthetic experiments:

- the purpose and operating claim are stated before the matrix;
- the DGP formulas and intentional boundary cases are explicit;
- route and decision outcomes are separated from downstream component recovery;
- sample length and SNR are held as stratifying variables;
- every confusion or false-positive claim retains exact counts and denominators;
- package and environment provenance are reported with the generated evidence.

The process-screening study should not be presented beside PELT or change-point
results as though it supports active-segment or end-to-end scope claims. Those
claims require their own protocol and evidence.
