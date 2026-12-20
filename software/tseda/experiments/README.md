# Executable experiments

Run all commands from this directory:

```bash
cd /home/rajiv/programming/tseda_pub_dev/software/tseda/experiments
```

| Purpose | Shell script | Experiment / cell specification | Generated evidence |
|---|---|---|---|
| Sensitivity analysis smoke | `./run_sensitivity_analysis.sh --smoke --workers 2` | 1 replication per DGP; 13 OAT settings; 10 real-world series; 4 synthetic DGPs | `../../../../results/sensitivity/` |
| Sensitivity analysis rerun | `./rerun_sensitivity_analysis.sh --replications 100 --workers 8` | 100 replications per DGP; 13 OAT settings; 10 real-world series; 4 synthetic DGPs; doubled perturbations by default | `../../../../results/sensitivity/` |
| Real-world-only sensitivity | `./rerun_sensitivity_analysis.sh --real-world-only --smoke --workers 2` | Runs only the 10 real-world benchmark series across the OAT settings | `../../../../results/sensitivity/` |
| Synthetic-only sensitivity | `./rerun_sensitivity_analysis.sh --synthetic-only --smoke --workers 2` | Runs only the 4 representative synthetic DGPs at 1 replication in smoke mode | `../../../../results/sensitivity/` |
| Custom sensitivity rerun | `./rerun_sensitivity_analysis.sh --replications N --workers W --perturbation-multiplier M` | Replace `N` with replications per DGP, `W` with worker count, and `M` with sweep width; `M=2` doubles the perturbation distance | `../../../../results/sensitivity/` |
| Process-screening simulation | `./run_process_assessment_study.sh` | Full-series routing; defaults to `RUNS_PER_CELL=100`, `BATCH_SIZE=50`, `SEED_STREAM=validation_seed_stream`; clears the selected output before a run | `../../../../results/process-screening-validation/` |
| Real-world dataset benchmark | `./run_real_world_benchmark.sh` | 10 bundled real-world datasets plus the white-noise control | `../../../../results/real-world-benchmark/` |
| SSA/STL/MSTL comparison | `./run_real_world_comparison.sh` | 6 periodic real-world datasets; documented periods; default STL/MSTL settings | `../../../../results/real-world-benchmark/` |
| Submission reproduction | `./reproduce_submission.sh --all` | Runs package, real-world, and process-screening stages according to the selected flags | Repository `results/` directories |

The table uses shell scripts as the entry point for every experiment. Python
runners are invoked by those scripts and should not need separate manual setup.

## Process-assessment simulations

The authoritative process-screening implementation lives in this directory.

Start a pilot or validation run from this directory. The shell script clears the
selected output directory before the run and keeps checkpoint progress across
batches:

```bash
cd /home/rajiv/programming/tseda_pub_dev/software/tseda/experiments
SEED_STREAM=pilot_seed_stream RUNS_PER_CELL=50 BATCH_SIZE=25 ./run_process_assessment_study.sh
```

After pilot acceptance, run the frozen held-out validation by selecting the
validation seed stream and the replication count agreed by the design:

```bash
SEED_STREAM=validation_seed_stream RUNS_PER_CELL=100 BATCH_SIZE=50 ./run_process_assessment_study.sh
```

The runner writes checkpoints and summaries under:

```text
../../../results/process-screening-validation/
```

Display the generated result:

```bash
uv run --project /home/rajiv/programming/tseda_pub_dev python \
  /home/rajiv/programming/tseda_pub_dev/software/tseda/experiments/summarize_process_assessment.py \
  --output-dir /home/rajiv/programming/tseda_pub_dev/results/process-screening-validation \
  --markdown-output /home/rajiv/programming/tseda_pub_dev/results/process-screening-validation/process_screening_summary.md
```

The active design uses full-series analysis. It includes white noise, weak and
negative finite-memory AR/MA noise, gray-zone and high-persistence AR(1),
random walk and drifted random walk, trend-only, trend-plus-period-7, and mixed
trend or seasonality with AR(1) errors. It excludes PELT, terminal-regime,
active-scope, variance-shift, and change-point outcomes from the routing matrix.

## Persistence-cutoff sensitivity

Run a low-count smoke test:

```bash
./run_sensitivity_analysis.sh --smoke
```

Run the full paired study with 200 series per DGP and three cutoff settings:

```bash
./rerun_sensitivity_analysis.sh --replications 200
```

The runner clears `results/sensitivity/` before every run. It evaluates a
single configured Stage 2 persistence-score cutoff at 6.0 (stricter), 5.0
(default), and 4.0 (looser). The paired cases are AR(1) phi=0.8 and trend plus
period 7 with AR(1) phi=0.5 errors, each at N=150.

It writes:

- `persistence_sensitivity_raw.csv`
- `persistence_sensitivity_summary.csv`
- `persistence_sensitivity_confirmation.csv`
- `persistence_sensitivity_confirmation_summary.csv`
- `sensitivity_report.md`

The summary applies a predeclared rule: false structure for AR(1) phi=0.8 must
stay at or below 5%; among qualifying cutoffs, the one routing the most mixed
series to `structure` is selected. The selected setting and default are confirmed
on fresh seeds.

## Real-world comparison

Run the real-world benchmark and cross-method report from this directory:

```bash
./run_real_world_benchmark.sh
./run_real_world_comparison.sh
```
