# Reproduction workflow

## Persistence-cutoff sensitivity

Run the focused persistence-cutoff study. The default is 200 paired series per
DGP and 3 cutoff settings:

```bash
make sensitivity-analysis
```

Run the dedicated rerun script with progress printed to stdout:

```bash
bash experiments/rerun_sensitivity_analysis.sh
```

The rerun script clears `results/sensitivity/`, recreates the focused study,
prints replication progress, and writes and verifies `SHA256SUMS.txt`.

Run a smoke rerun through the dedicated script:

```bash
bash experiments/rerun_sensitivity_analysis.sh --smoke
```

The runner writes reviewer-facing artifacts under `results/sensitivity/`:

- `persistence_sensitivity_raw.csv`
- `persistence_sensitivity_summary.csv`
- `persistence_sensitivity_confirmation.csv`
- `persistence_sensitivity_confirmation_summary.csv`
- `sensitivity_report.md`

The report compares stricter, default, and looser Stage 2 persistence cutoffs.
The 200-series-per-DGP comparison uses paired seeds; confirmation uses fresh seeds.


The publication workspace uses the root `uv.lock` for Python and package
versions. Python 3.13 is pinned because `tseda` 3.4 constrains SciPy to versions
below 1.16; the available Python 3.14 environment required a SciPy source build
and could not be used.

The executable upstream reference is retained at:

- repository: `https://github.com/rajivsam/tseda`
- revision:
  `f4f253f1b3534478a1d0a71cd39e96c4f3fa7825`
- checkout: `software/tseda/`
- installed distribution: `tseda==3.4`

Run the focused simulation tests:

```bash
make test-simulation
```

Regenerate the four-cell smoke design:

```bash
make simulation-smoke
make checksums
```

The smoke design contains one replication at sample length 60 and SNR 5. Its
four cells are the upstream runner's AR(1) null, trend-seasonality,
short-terminal-regime, and variance-shift scenarios. Generated evidence is
written under `results/simulation-smoke/`.

This smoke run validates execution and artifact wiring. It is not the final
publication simulation and does not support stable rate estimates.

## Full 6,000-cell replication

Run the full study with:

```bash
make simulation-full
```

The full runner must be invoked in fresh-process batches. A single naive
6,000-cell Python invocation can retain allocator and analysis state, grow
memory use, and terminate after writing a valid partial checkpoint. The batch
driver runs at most 50 cells per process, resumes from
`results/simulation-full/simulation_study_raw.csv`, and retains a log for each
process boundary. It does not use `--restart`, so an interrupted run resumes
from the last complete row.

The equivalent direct commands repeat this pattern until the summary files are
produced:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen python \
  software/tseda/experiments/run_simulation_study.py \
  --replications 200 \
  --workers 1 \
  --max-cells 50 \
  --output-dir ../../results/simulation-full
```

The final invocation generates `simulation_study_summary.csv`,
`simulation_study_summary.md`, and `simulation_study_summary.tex` only after
all 6,000 checkpoint rows validate. The documented batch boundary is part of
the reproduction protocol, not an optional optimization. `BATCH_SIZE` defaults
to 50 and should not be increased without a corresponding memory benchmark.

Verify all 6,000 cases and the three summary artifacts:

```bash
make simulation-verify
```

The standalone interpretation and comparison record is
`paper/simulation_results.md`.

## Focused frequency-trend grouping triage

Run the 1,000-case matched diagnostic study with:

```bash
make frequency-triage
```

It compares periodic-only and trend-plus-periodic series at periods 4, 7, 14,
28, and 40, with 100 replications per cell. The study uses the same locked
upstream environment and fresh 25-case process boundaries. It is intended to
localize grouping failures without changing the validated 6,000-cell benchmark.

Results and interpretation are recorded in
`paper/frequency_trend_triage_results.md`.

## AR(1) seasonality false-positive triage

Run the persistence ladder with:

```bash
make ar1-triage
```

The 900-case design compares \(\phi=0,0.4,0.8\) at sample lengths 60, 150, and
400. It records process-level periodicity separately from final seasonality
grouping to locate the failure boundary. Results are recorded in
`paper/ar1_failure_triage.md`.

## Independent clean rerun

For journal-grade reproducibility verification, rerun the study from an empty
directory with:

```bash
make simulation-rerun
```

This target deletes only
`results/simulation-full-rerun/`, then recreates all 6,000 cases with the same
50-cell, one-worker process boundaries. Do not replace the clean target with a
single long-lived invocation: the 50-cell boundary is the documented response
to the runner's retained-memory limitation. The rerun directory is compared
separately with the first execution and the committed upstream result.

Verify the independent rerun with:

```bash
make simulation-rerun-verify
```
