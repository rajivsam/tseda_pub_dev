# Reproducibility Materials for `tseda`

## Public reproduction quick start

This repository contains the publication materials and the submitted `tseda`
5.1.1 source snapshot. Use the immutable submission tag, not the moving
`master` branch:

```bash
mkdir tseda-evaluation
cd tseda-evaluation
git clone --branch v1.0.1-submission --depth 1 \
  https://github.com/rajivsam/tseda_pub_dev.git
cd tseda_pub_dev
```

Run all commands from the repository root on Linux or WSL. Python 3.13 and
`uv` 0.12 or later are required.

```bash
uv sync --frozen --python 3.13
make test-tseda
```

### 1. Simulation process-screening study

Run the 25,500-series reported study:

```bash
make process-screening-5
```

The runner is
`software/tseda/experiments/run_process_assessment_study.sh`. It writes route
counts, summary reports, environment data, and raw rows under
`results/process-screening-validation/`. For a low-count execution check, use:

```bash
make process-screening-smoke
```

This uses one replication per frozen generator cell and writes to
`results/process-screening-smoke/`; it does not replace the reported full study.

### 2. Persistence-cutoff sensitivity study

Run the paired 200-replicate-per-DGP study reported in the manuscript:

```bash
make sensitivity-analysis
```

The runner is
`software/tseda/experiments/run_sensitivity_analysis.sh`. It clears and writes
raw, summary, confirmation, and report artifacts under `results/sensitivity/`.
For a low-count execution check:

```bash
make sensitivity-analysis-smoke
```

### 3. Real-world dataset benchmark

Run the 10-series benchmark:

```bash
make real-world-benchmark
```

This invokes
`software/tseda/experiments/run_real_world_benchmark.sh`, which runs the
bundled-dataset tests and packages benchmark reports under
`results/real-world-benchmark/`.

### 4. STL and MSTL cross-validation

Run the SSA/STL/MSTL reconstruction comparison:

```bash
make real-world-comparison
```

This invokes
`software/tseda/experiments/run_real_world_comparison.sh` and writes
`cross_method_variance_comparison.csv` and
`cross_method_variance_comparison.md` under
`results/real-world-benchmark/`.

| Study | Full command | Verification or smoke command | Primary output |
|---|---|---|---|
| Package verification | `make test-tseda` | Same | Package pytest suite |
| Synthetic process routing | `make process-screening-5` | `make process-screening-smoke` | `results/process-screening-validation/` |
| Persistence-cutoff sensitivity | `make sensitivity-analysis` | `make sensitivity-analysis-smoke` | `results/sensitivity/` |
| 10-series real-world benchmark | `make real-world-benchmark` | Package benchmark test | `results/real-world-benchmark/` |
| SSA/STL/MSTL comparison | `make real-world-comparison` | Package comparison test | `results/real-world-benchmark/cross_method_variance_comparison.*` |

To run the staged package, benchmark, and simulation entry point:

```bash
bash software/tseda/experiments/reproduce_submission.sh --all
```

The staged runner with no options executes all five stages. Run individual
stages with `--software`, `--real-world`, `--simulation`, `--sensitivity`, or
`--comparison`. The result directories contain raw rows, summaries, reports,
environment records, and checksums where supplied by the runner.


## Purpose and scope

This supplement accompanies the manuscript and provides the code, data,
environment, commands, and expected outputs needed to reproduce its
computational evidence. It covers installation, the browser interface, the
software test suite, the bundled-data test report, and the synthetic
supplementary material. It is organized as a self-contained reproducibility
supplement for the JSS submission, with repository identity, pinned
dependencies, commands, generated outputs, environment records, and checksums.

The reproducibility claim is deliberately narrow. These materials reproduce the
submitted `tseda` source snapshot, its bundled benchmark analyses, the
6,000-case synthetic study, and the generated reports. They do not establish
universal algorithmic superiority, calibrated probabilities for the package's
`confidence` field, or correctness outside the inputs and operating conditions
represented here.

All commands use relative paths. Unless noted otherwise, run them from the root
of the supplied reproducibility archive.

## Journal of Statistical Software submission requirements

JSS requires a PDF in JSS style, the complete software source, and replication
materials for manuscript results, preferably through a standalone replication
script. The submitted code must carry a GNU GPL-compatible license. This
archive records the package's MIT license in `software/tseda/pyproject.toml`;
MIT is GPL-compatible. JSS may independently recheck the effective license of
bundled dependencies and third-party data.

The archive separates two reproducibility surfaces:

- **Software requirements:** `software/tseda/` contains the implementation,
  package metadata, source lockfile, tests, bundled inputs, and package license.
  Run `make test-tseda` for package behavior and `make real-world-benchmark`
  for the 10-series package benchmark.
- **Paper requirements:** `simulation/` contains manuscript batch and verification
  drivers, `real_world/` packages the benchmark invocation, `paper/` records
  interpretation and claim evidence, and `results/` contains generated outputs.
  Run `software/tseda/experiments/reproduce_submission.sh --all` to execute the complete staged
  workflow sequentially.

The root `uv.lock` provides archive-level tooling, while
`software/tseda/uv.lock` provides package-level numerical dependencies. The
lockfiles and this document must be retained together; changing them changes
the reproducibility claim.

## 1. Repository identity and layout

The archive contains two related layers:

```text
.
|-- Makefile
|-- pyproject.toml
|-- uv.lock
|-- simulation/
|-- real_world/
|-- paper/
|-- results/
|-- software/
|   `-- tseda/
|       |-- pyproject.toml
|       |-- uv.lock
|       |-- src/tseda/
|       |-- tests/
|       |-- experiments/
|       |-- data/
|       `-- documents/
`-- reproducibility.md
```

Their roles are:

| Path | Purpose |
|---|---|
| `software/tseda/` | Submission source snapshot containing the implementation, package data, tests, and simulation runner |
| `software/tseda/src/tseda/` | Source imported during reproduction; `PYTHONPATH=src` prevents use of an unrelated installed copy |
| `software/tseda/data/` | Bundled input data, generated baseline simulation summaries, and comprehensive-test artifacts |
| `software/tseda/tests/` | Unit, integration, benchmark, comparison, UI, and simulation tests |
| `software/tseda/experiments/` | Executable manuscript-level experiment, benchmark, sensitivity, and reproduction runners |
| `software/tseda/experiments/run_real_world_benchmark.sh` | Real-world benchmark runner and benchmark result packaging |
| `software/tseda/experiments/reproduce_submission.sh` | Sequential JSS-oriented reproduction entry point |
| `results/` | Smoke, full-replication, clean-rerun, and triage evidence |
| `paper/` | Study protocol, result interpretation, and claim-to-evidence records |
| `uv.lock` | Locked environment for archive-level commands |
| `software/tseda/uv.lock` | Locked environment for the submitted package source |
| `Makefile` | Entry points for smoke checks, full simulation, verification, and focused studies |

### Result-to-command map

| Result class | Command | Primary outputs |
|---|---|---|
| Package software checks | `make test-tseda` | Package test suite and terminal result |
| Real-world benchmark | `make real-world-benchmark` | `results/real-world-benchmark/` and package comprehensive-test artifacts |
| Bundled-data test report | `python -m tseda --generate-test-dataset-report ...` in `software/tseda/` | `results/test-report/test_datasets_report.md` |
| Simulation execution smoke test | `make test-simulation` | Terminal result |
| Four-cell simulation smoke run | `make simulation-smoke` | `results/simulation-smoke/` |
| Full 6,000-case simulation | `make simulation-full` | `results/simulation-full/` |
| Full simulation verification | `make simulation-verify` | Terminal comparison and exit status |
| Historical 3.6 simulation rerun | `make simulation-rerun` followed by `make simulation-rerun-verify` | `results/simulation-full-rerun/` |
| Current 3.8 simulation rerun | `make simulation-38` | `results/simulation-full-3.8/` |
| Historical 3.7 simulation rerun | `make simulation-37` | `results/simulation-full-3.7/` |
| Frequency-period grouping diagnostic | `make frequency-triage` and `make frequency-triage-verify` | `results/frequency-trend-triage/` |
| AR(1) seasonality diagnostic | `make ar1-triage` and `make ar1-triage-verify` | `results/ar1-seasonality-triage/` |

The manuscript currently obtains no reported numerical table from the interactive
UI. The UI is supplied to reproduce the user-facing workflow and to support
inspection of the same analytical pathway exercised by the notebook and test
code.

### Frozen software identity

| Item | Value |
|---|---|
| Source repository | <https://github.com/rajivsam/tseda> |
| Source baseline commit | `c11b712d12b41332a4348779c8d720b29ca5ac66` |
| Revision package version | `3.8` |
| Package minimum Python version | Python 3.12 |
| Submission verification Python | Python 3.13.x; 3.13.14 in the recorded environment |
| Package layout | `src/tseda` |
| UI entry point | `python -m tseda` or the `tseda` console script |
| License | MIT |

The revision snapshot is based on the stated upstream commit and package
release 3.8. The supplied archive, rather than repository state reconstructed
after publication preparation, is the reproducibility source of record.

If the archive includes nested Git metadata, the baseline can be inspected with:

```bash
git -C software/tseda rev-parse HEAD
git -C software/tseda status --short
```

The first command prints
`c11b712d12b41332a4348779c8d720b29ca5ac66`. Revision-only modifications appear
in the second command. Archives normally omit `.git` directories; for an archive
without Git metadata, the lockfiles and checksum manifests establish the
revision file state.

## 2. Software requirements and installation

### 2.1 What must be installed

Install the following tools on the host machine:

| Requirement | Reason |
|---|---|
| Git | Optional; used only to inspect the source baseline commit when `.git` metadata is included |
| `uv` 0.12.0 | Creates the locked environments; this version was used for the recorded verification |
| Python 3.13.x | The root lockfile requires Python 3.13; the recorded interpreter was 3.13.14 |
| GNU Make 4.4.1 | Runs the archive-level `Makefile` targets |
| Bash and standard Unix tools | Required by the batch drivers (`wc`, `tee`, `cmp`, `awk`, and `sha256sum`) |

The recorded environment was Linux x86-64. A native Linux environment is
recommended. On Windows, use WSL so that the Bash and Unix-command assumptions
in the batch scripts are preserved. No database, GPU, cloud account, or
external API is required.

The package's foundational runtime dependencies are declared in
`software/tseda/pyproject.toml` and pinned by
`software/tseda/uv.lock`. Important numerical dependencies in the recorded
environment include NumPy 2.4.0, pandas 2.3.3, SciPy 1.15.3, statsmodels 0.14.6,
ruptures 1.1.10, and ssalib 0.1.3. Reviewers should use the lockfiles rather
than install these packages individually. `uv` lockfiles include hashes for
resolved distributions and artifacts.

If `uv` is not already available, install the recorded version with a Python
package installer before running `uv sync`:

```bash
python3 -m pip install --user uv==0.12.0
```

### 2.2 Install the locked environments

From the reproduction root:

```bash
uv --version
uv sync --frozen --python 3.13
```

The first installation creates the archive-root `.venv` from the root
`uv.lock`. It installs the submitted `tseda` 3.7 source tree used by
archive-level tooling. Next install the submitted package source and its test
dependencies:

```bash
cd software/tseda
uv sync --frozen --python 3.13 --extra dev
cd ../..
```

This creates `software/tseda/.venv` as an editable installation of the submitted
source and includes `pytest` and `pytest-cov`. The `--frozen` option is required:
it prevents `uv` from changing the submitted dependency resolution.

### 2.3 Verify the installation

Verify the root environment:

```bash
uv run --frozen python --version
uv run --frozen python -c "import tseda; print(tseda.__file__)"
```

The interpreter should be Python 3.13.x. The root environment installs the
submitted `tseda==3.7` source tree for archive-level tooling. The UI and
package-level commands below are therefore run from `software/tseda/` with
`PYTHONPATH=src`, ensuring that the submitted source—not an installed wheel—is
tested.

Verify the editable submission source:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen python --version
PYTHONPATH=src uv run --frozen python -c "import tseda; print(tseda.__file__)"
cd ../..
```

The final path should resolve under `software/tseda/src/tseda/`, not to a
site-packages directory.

Record the package version and source location during verification:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen python -c \
  "import importlib.metadata as m, tseda; print(m.version('tseda')); print(tseda.__version__); print(tseda.__file__)"
cd ../..
```

Expected leading output:

```text
3.7
3.7
.../software/tseda/src/tseda/__init__.py
```

If only package commands are required, `software/tseda/.venv` is sufficient.
The root environment remains necessary for `Makefile` targets and publication
workspace verification.

## 3. Launch and use the browser UI

### 3.1 Start the local application

Run the UI from the submitted package-source directory:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen python -m tseda
```

Then open <http://127.0.0.1:8050> in a browser. Stop the server with `Ctrl-C`.
The application does not require network access after dependencies are
installed.

The default host and port may be changed through environment variables:

```bash
TSEDA_HOST=127.0.0.1 TSEDA_PORT=8051 \
  PYTHONPATH=src uv run --frozen python -m tseda
```

Keep the host at `127.0.0.1` unless access from another machine is explicitly
required. Debug mode is off by default; it is only enabled when `TSEDA_DEBUG`
is set to `1`, `true`, `yes`, or `on`.

### 3.2 Input requirements

Upload a CSV or Excel file with these properties:

- at least two columns;
- the first column parseable as dates or datetimes;
- the second column numeric;
- a regular, inferable cadence;
- no missing timestamp/value pairs after parsing;
- no more than 2,000 data rows;
- a cadence of five minutes or less frequent, in accordance with the
  package configuration.

Only the first two columns are used. Bundled example inputs can be selected
through the UI file picker, for example:

- `software/tseda/data/monthly-car-sales.csv`;
- `software/tseda/data/coffee_prices.csv`;
- `software/tseda/data/white_noise_data.csv`.

For any manuscript dataset not supplied in the archive, the manuscript's data
statement must provide its source, file checksum, column definitions, units,
access terms, and preprocessing. The supplied computational examples require no
external data download.

### 3.3 Basic three-step UI workflow

1. **Initial assessment**
   - Upload the file and wait for the summary and exploratory plots.
   - Inspect sample count, start/end dates, inferred cadence, KDE, raw signal,
     ACF, and PACF.
   - Review full-series and active-regime guidance. The UI may retain the full
     series for context while selecting a final active analysis segment.
   - Treat `diffuse_noise` and `stochastic_persistence` suitability stops as
     intended outcomes rather than attempting to force decomposition.

2. **Decomposition and grouping**
   - Continue only when the suitability gate permits decomposition.
   - Review the suggested SSA window and variance profile.
   - Accept or adjust the grouping controls, then inspect reconstructed
     trend, seasonality, noise, residual diagnostics, and change-point
     information.
   - A verified period and a valid reconstruction are separate outcomes from a
     semantic guarantee that every labeled component is substantive.

3. **Observation and export**
   - Review the generated narrative and add analyst notes.
   - Export components to CSV or save an evidence record through the available
     UI controls.
   - Preserve rejected, indeterminate, and unsuitable outcomes in the review
     record; do not report only successful decompositions.

The file [docs/user_guide.md](software/tseda/docs/user_guide.md) and the worked
examples in [documents/](software/tseda/documents/) provide additional visual
instructions.

## 4. Run and verify the simulation

### 4.1 Simulation design

The simulation runner is:

```text
software/tseda/experiments/run_simulation_study.py
```

The full design contains 6,000 cases:

- 200 replications;
- sample lengths 60, 150, and 400;
- SNR levels 2, 5, and 10 for the three signal-bearing families;
- an SNR-free AR(1) null control;
- scenarios for trend plus seasonality, a short terminal seasonal regime,
  and a residual-variance shift.

Seeds are deterministic. Case construction starts at seed `20261126` and
increments the seed for every case. The publication batch driver uses one worker.

The 50-cell fresh-process boundary is part of the protocol. A single
multi-thousand-cell process retained allocator and analysis state and terminated
after a valid partial checkpoint. The batch driver resumes from the checkpoint
without changing cases, seeds, metrics, or row order.

### 4.2 Fast smoke simulation

Run the four-cell smoke design from the reproduction root:

```bash
make simulation-smoke
```

It produces:

```text
results/simulation-smoke/simulation_study_raw.csv
results/simulation-smoke/simulation_study_summary.csv
results/simulation-smoke/simulation_study_summary.md
results/simulation-smoke/simulation_study_summary.tex
```

This run contains one replication at sample length 60 and SNR 5. It checks
execution and artifact wiring only; it does not support stable rate estimates.

The corresponding focused test is:

```bash
make test-simulation
```

### 4.3 Full 6,000-case simulation

Run or resume the full study from the reproduction root:

```bash
make simulation-full
```

`simulation/run_simulation_batched.sh` starts a fresh Python process for at
most 50 cells, records a `batch-<completed>.log`, and resumes
`results/simulation-full/simulation_study_raw.csv` until all 6,000 rows exist.
Do not add `--restart` to resume an interrupted run.

An equivalent direct invocation, repeated until 6,000 rows are complete, is:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen python \
  experiments/run_simulation_study.py \
  --replications 200 \
  --workers 1 \
  --max-cells 50 \
  --output-dir ../../results/simulation-full
cd ../..
```

Expected completion output:

```text
Completed 6000/6000 simulation cells.
```

When the final case is appended, the runner also generates:

```text
results/simulation-full/simulation_study_raw.csv
results/simulation-full/simulation_study_summary.csv
results/simulation-full/simulation_study_summary.md
results/simulation-full/simulation_study_summary.tex
```

### 4.4 Verify the submitted full-simulation artifacts

From the reproduction root:

```bash
make simulation-verify
```

Verification performs all of the following:

- compares every case key and categorical result across all 6,000 rows;
- permits a numerical tolerance of `1e-12` for the specified floating-point
  fields and reports the maximum absolute difference;
- requires exact byte equality for the three summary artifacts;
- compares against the baseline reference data under
  `software/tseda/data/simulation_studies/`.

The recorded independent reproduction reported a maximum raw numeric
difference of approximately
`1.33e-15`; the CSV, Markdown, and LaTeX summaries were byte-identical. The raw
CSV need not be byte-identical because floating-point serialization can differ
while all values remain within tolerance.

### Release provenance of the simulation artifacts

| Artifact set | Recorded package provenance | Status in this submission draft |
|---|---|---|
| `results/simulation-full/` | `tseda` distribution 3.4 | Historical algorithmic-baseline reproduction |
| `results/simulation-full-rerun/` | `tseda` distribution 3.6 | Clean independent rerun under the current submission environment |
| `results/simulation-full-3.7/` | `tseda` distribution 3.7 | Historical clean rerun for provenance |
| `results/simulation-full-3.8/` | `tseda` distribution 3.8 | Active revision evidence under the corrected source |
| `software/tseda/data/simulation_studies/` | Baseline upstream data | Reference summaries used by `make simulation-verify` |

Historical transitions among package versions 3.4, 3.6, and 3.7 are preserved
as provenance records. They are not used as active revision evidence. The
independent 3.7 rerun in `results/simulation-full-3.7/` was generated from an
empty output directory with the 3.7 lockfile and matched the 3.6 rerun in all
6,000 raw cases and all three summary artifacts exactly. The 3.8 revision rerun
uses the corrected implementation and is recorded in
`results/simulation-full-3.8/`.

Expected summary SHA-256 values:

| Artifact | SHA-256 |
|---|---|
| `simulation_study_summary.csv` | `e1c9b72ff8b74a7d72d50d232cf8f02704581878af5d4eed0606a980eb7aea14` |
| `simulation_study_summary.md` | `cec100cc6b17f5b6273efa05d1211949d4b537c2295a19b58b7dbb1c47c56eba` |
| `simulation_study_summary.tex` | `e4045b9c484e93569457cb4b51022333029950570e33e970d0a20677a9808b6e` |

### 4.5 Independent clean rerun

To reproduce the 3.8 revision evidence from an empty output directory:

```bash
rm -rf results/simulation-full-3.8
make simulation-38
```

`simulation-38` runs the fresh-process, 50-cell protocol from row zero under
revision `c11b712d12b41332a4348779c8d720b29ca5ac66`. It records the package
version, Python, platform, lockfile, raw output, summaries, batch logs, and
artifact checksums. Historical 3.6 and 3.7 rerun targets remain available only
for provenance.

## 5. Run the software tests and generate the benchmark report

The test evidence has two complementary parts:

1. the comprehensive pytest case, which asserts expected classifications and
   evidence-record behavior;
2. a generated Markdown report, which presents the reviewer-facing results.

Run both in order.

### 5.1 Run the package test suite

From the submitted package-source directory:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen pytest -q
cd ../..
```

This is the complete package suite. A successful run exits with status zero and
does not modify manuscript inputs.

To run only the tests most directly connected with the supplementary evidence:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen pytest -q \
  tests/test_process_diagnostics.py \
  tests/test_ssa_decomposition.py \
  tests/test_notebook_api.py \
  tests/test_evidence_capture.py \
  tests/test_comprehensive_dataset.py \
  tests/test_simulation_study.py
cd ../..
```

All paths named above are included in the submission archive.

### 5.2 Generate comprehensive test artifacts and JUnit XML

Create a clean output directory and run the comprehensive benchmark test:

```bash
mkdir -p results/test-report/comprehensive
cd software/tseda
COMPREHENSIVE_TEST_OUTPUT=../../results/test-report/comprehensive \
PYTHONPATH=src uv run --frozen pytest -q \
  tests/test_comprehensive_dataset.py \
  --junitxml=../../results/test-report/comprehensive.junit.xml
cd ../..
```

The test evaluates 11 bundled datasets through the notebook analysis objects
that share their core workflow with the UI. It asserts expected full-series
process classes and expected periodic values, validates generated evidence
records, and retains unsuitable, rejected, and indeterminate outcomes.

Expected generated files:

```text
results/test-report/comprehensive.junit.xml
results/test-report/comprehensive/comprehensive_dataset_results.csv
results/test-report/comprehensive/comprehensive_dataset_results.md
results/test-report/comprehensive/results_meta-data.md
```

### 5.3 Generate the publication-facing Markdown report

Run the report command from the package source checkout:

```bash
cd software/tseda
PYTHONPATH=src uv run --frozen python -m tseda \
  --generate-test-dataset-report \
  --report-output ../../results/test-report/test_datasets_report.md
cd ../..
```

This command does not start the Dash UI. The report should contain:

- one row for each of the 11 bundled datasets;
- full and active process classifications;
- verified full-series periods;
- trend, seasonality, and persistence disposition;
- variance-change and suitability information;
- reconstruction variance, noise variance, and Durbin-Watson results where
  applicable.

The submitted reference report is
`software/tseda/documents/test_datasets_report.md`. Compare a clean
regeneration with it as follows:

```bash
cmp software/tseda/documents/test_datasets_report.md \
  results/test-report/test_datasets_report.md
```

No output and a zero exit status mean that the reports are byte-identical. A
nonzero exit must be treated as a failed reproduction; the reference report
should not be replaced without reviewing the numerical and textual
differences.

## Sensitivity experiment

Run the 100-replication OAT threshold sweep:

```bash
make sensitivity-analysis
```

Run a one-replication all-configurations smoke test:

```bash
make sensitivity-analysis-smoke
```

The runner regenerates the four files under `results/sensitivity/`, including
`real_world_sensitivity_raw.csv`, both sensitivity summaries, and
`sensitivity_report.md`. The Markdown report uses the same compact
baseline-versus-perturbation structure as the manuscript threshold table.

## 6. Additional focused experiments

Two focused diagnostic studies are included in addition to the 6,000-case
benchmark.

```bash
make frequency-triage
make frequency-triage-verify

make ar1-triage
make ar1-triage-verify
```

These targets regenerate:

```text
results/frequency-trend-triage/
results/ar1-seasonality-triage/
```

The frequency-trend study contains 1,000 cases, and the AR(1) seasonality study
contains 900 cases. The verification targets check expected row counts and the
submitted SHA-256 manifests. These studies diagnose identified failure modes;
they are not substitutes for the frozen benchmark.

## 7. Data, randomness, and intermediate artifacts

### Inputs and data dictionaries

The benchmark CSV files are included in `software/tseda/data/`; the reported
simulation data are synthetic and generated by the checked-in runner. The
simulation commands do not download data.

The benchmark result fields are described in:

```text
software/tseda/data/comprehensive_test/results_meta-data.md
```

Dataset ground-truth labels and expected periods are recorded in
`software/tseda/documents/test_case_ground_truth.md`. They are analyst-curated
benchmark expectations, not population-level ground truth for all operational
uses.

The archive identifies every observational series used in the reported
evaluation through the package data, ground-truth document, and manuscript
provenance records. These records distinguish source, units, licensing or
access conditions, and preprocessing. If an external source is refreshed, a
new archive revision and checksum are required rather than an in-place
replacement.

### Randomness

The synthetic study uses deterministic NumPy random generators. The base seed
is `20261126`, incremented once for each generated case. The batch driver does
not modify the sequence. Verification of the submitted design requires one
worker, the default 50-cell batch size, sample lengths 60/150/400, SNR levels
2/5/10, and 200 replications.

### Intermediate and final artifacts

The archive retains raw checkpoints, summary CSV files, Markdown and LaTeX
summaries, batch logs, environment records, and checksum manifests. These
artifacts allow the row-level outputs to be inspected independently of the
manuscript tables.

As an archive integrity check, verify the recorded full-simulation checksums from the
reproduction root:

```bash
sha256sum -c results/simulation-full/SHA256SUMS.txt
```

Checksum verification confirms file integrity. It does not replace execution of
the documented commands or review of the resulting values.

## 8. Known limitations that must remain visible

The reported evidence supports a bounded interpretation. It preserves the
following limitations:

- persistent AR(1) null series frequently passed the submitted suitability gate
  and were assigned deterministic-looking components;
- stable period recognition was strong in the trend-plus-seasonality design,
  but trend and seasonal semantic separation was not uniformly reliable;
- the short terminal seasonal regime was usually not identified from
  full-series evidence;
- residual-variance change localization was accurate in the reported design,
  while additional change-point markers were over-reported;
- the package `confidence` field is an operational score and is not a
  calibrated probability;
- real benchmark labels are analyst-curated; they do not make all observational
  datasets objective ground truth;
- a Durbin-Watson value within a target range is a residual diagnostic, not
  proof of a correct decomposition.

These are reported as reproducible outcomes, including unsuccessful and
indeterminate cases, rather than omitted from aggregate summaries. Interpretation
and claim boundaries are recorded in `paper/simulation_results.md` and the
related claim-to-evidence documents.

## 9. Reproduction sequence

A reviewer can execute the workflows in this order:

1. Install the root and package locked environments.
2. Verify that Python imports the submitted `software/tseda/src/tseda/` tree.
3. Run the full package test suite.
4. Generate and compare the comprehensive test report.
5. Run `make simulation-smoke` and `make test-simulation`.
6. Run the full simulation and `make simulation-verify`.
7. For an independent check, run the clean-rerun pair.
8. Launch the UI and reproduce a bundled example if interface behavior is part
   of the review.
9. Retain the executed commands, environment report, exit status, differences,
   and checksum results.

## 10. Submission-package hygiene

The journal archive should contain this guide, source code, required data,
lockfiles, and artifacts needed to verify the reported results. It should
exclude `.git/`, `.venv/`, cache directories, `__pycache__/`, credentials,
temporary files, and operating-system metadata.

This guide does not replace the Author Contributions Checklist (ACC) form.
Locations named in the ACC form for public code and data should match the
submission archive and any permanent repository deposit. If a Git repository
is used, the supplementary archive or DOI-backed deposit remains the
long-term record of the submitted materials.
