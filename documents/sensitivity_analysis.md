# Persistence-Cutoff Sensitivity Design

## Purpose

Calibrate one Stage 2 persistence cutoff for a stated $N=150$, SNR 5 application.
This replaces the broad r5, tau, half-life, and eigen-pair sensitivity sweep.
No real-world benchmark series are used to select the cutoff.

## Parameter

The package exposes `process_classification.persistence_score_cutoff`.
The hard-coded cutoff 5.0 is replaced with this configuration value while the
existing high-persistence lag shortcut remains active.

Test values:

- stricter: 6.0;
- default: 5.0;
- looser: 4.0.

## Paired synthetic cases

For each cutoff, run 200 paired series for:

1. Stationary AR(1), $\phi=0.8$, reference route `persistence`;
2. Trend plus period 7 with additive AR(1) $\phi=0.5$ errors, reference route
   `structure`.

Both DGPs use $N=150$. The mixed series uses SNR 5. The same seed is used for a
case at all three cutoff settings.

## Predeclared selection rule

The AR(1) false-structure rate must be at or below 5%. Among all cutoff settings
meeting the rule, select the setting routing the largest fraction of mixed
series to `structure`. If no setting meets the rule, report that result; do not
choose a cutoff visually or on the basis of the lowest observed false rate alone.

## Confirmation

Rerun only the default and selected cutoff on a separate fresh-seed stream.
Report exact counts and Wilson 95% intervals for false structure and mixed-signal
structure routing.

## Outputs

Write all artifacts under `results/sensitivity/` and start every run with an empty
output directory:

- `persistence_sensitivity_raw.csv`;
- `persistence_sensitivity_summary.csv`;
- `persistence_sensitivity_confirmation.csv`;
- `persistence_sensitivity_confirmation_summary.csv`;
- `sensitivity_report.md`.

The completed report table is:

| Setting | AR(1) routed to structure | Mixed signal routed to structure | Meets rule? |
|---|---:|---:|---|
| Stricter | 12/200 (6.0%) | 200/200 (100.0%) | no |
| Default | 12/200 (6.0%) | 200/200 (100.0%) | no |
| Looser | 12/200 (6.0%) | 200/200 (100.0%) | no |

Fresh-seed confirmation for the default: 17/200 AR(1) series route to structure
(8.5%) and 200/200 mixed signals route to structure (100.0%). No tested cutoff
met the predeclared 5% false-structure rule, so no cutoff is designated as a
validated selection.

## Scope and confirmation language

The selected cutoff applies only to $N=150$, SNR 5 for the mixed signal, and the
declared AR(1) and trend-plus-periodicity processes. Adopters should repeat the
procedure with their own series lengths, noise levels, error costs, and parameters.
