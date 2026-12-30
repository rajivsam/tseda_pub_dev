# Exploratory Assessment of Time Series: A Reproducible Methodology for Evaluating Signal Structure

## Title & Paper Metadata

**Author:** Rajiv Sambasivan

**Software:** `tseda` v5.2

**Python:** 3.12 or later

**License:** MIT

This repository is the self-contained publication and replication bundle for the Journal of Statistical Software manuscript. It retains the manuscript source, submission assets, vendored package snapshot, experiment runners, bundled data, and generated evidence needed to inspect or rerun the reported studies.

The standalone `tseda` software package is maintained at <https://github.com/rajivsam/tseda>. This repository uses the submitted v5.2 package snapshot under `software/tseda/` for publication evidence.

## Quick Start: End-to-End Replication

Run every command below from the repository root.

### 1. Install the locked environment

The root `pyproject.toml` and `uv.lock` require Python 3.13. The package snapshot uses Python 3.12 or later and has its own frozen environment in `software/tseda/uv.lock`.

With `uv` 0.12 or later:

```bash
uv sync --frozen --python 3.13
```

This installs the archive-level environment. Individual package targets call `uv sync --frozen --python 3.13 --extra dev` in `software/tseda/` where needed.

An alternative standard environment is possible if Python 3.13 is available:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -e "software/tseda[dev]"
python -m pip install pytest
```

The frozen `uv` workflow is the reproducible installation method. Use the virtual-environment alternative only for inspection or environments where `uv` is unavailable.

### 2. Run package verification

```bash
make test-tseda
```

This synchronizes `software/tseda/` with its dev extra and runs the package pytest suite.

### 3. Run the complete staged reproduction

```bash
make reproduce-submission
```

This Makefile target invokes:

```bash
bash software/tseda/experiments/reproduce_submission.sh --all
```

The staged runner executes the package tests, the 10-series real-world benchmark and white-noise control, the process-screening simulation, the 200-replicate tau sensitivity study, and the SSA/STL/MSTL comparison.

For selective reruns, use the verified runner directly:

```bash
bash software/tseda/experiments/reproduce_submission.sh --software
bash software/tseda/experiments/reproduce_submission.sh --real-world
bash software/tseda/experiments/reproduce_submission.sh --simulation
bash software/tseda/experiments/reproduce_submission.sh --sensitivity
bash software/tseda/experiments/reproduce_submission.sh --comparison
```

### 4. Build the manuscript

After the numerical studies are available:

```bash
make manuscript
```

The target validates the sensitivity values against `results/sensitivity/tau_sensitivity_summary.csv` and builds `paper/manuscript.pdf`.

Build the JSS submission copy and the arXiv copy with:

```bash
make jss-submission
make arxiv
```

### Expected runtime and hardware

The sensitivity report retained for this snapshot records 446.8 seconds for the 200-replicate tau sensitivity study.
The repository's simulation design estimates the 25,500-series process-screening run at approximately 75 minutes on the same measurement basis.
Actual runtime depends on CPU speed, package dependency installation, and batch progress.

The 10-series real-world benchmark and SSA/STL/MSTL comparison are fast relative to the process-screening simulation.
Figure and manuscript generation is comparatively lightweight, subject to a working LaTeX installation.

## Mapping Manuscript Figures, Tables, and Code Chunks to Scripts

The static manuscript source is `paper/manuscript.tex`.
The Makefile builds `paper/manuscript.pdf`, `paper/submission/manuscript.pdf`, and `arxiv/manuscript.pdf`.

| Manuscript item | Generation entry point | Primary output |
|---|---|---|
| Figure 1: motivating proceed-and-stop comparison | Static publication asset; `notebooks/create_worked_example_figure.ipynb` contains an additional worked-example figure | `paper/Fig1.png`; notebook helper output `images/worked_proceed_stop.png` |
| Figure 2: evidence-based workflow | Static publication asset | `paper/Fig2.png` |
| Figure 3: Default statsmodels STL decomposition of monthly coffee prices | Static publication asset; no standalone regeneration target is present in the verified Makefile | `paper/coffee_stl_default.png` |
| Figure 4: Synthetic 3-hour, 11-hour, and 24-hour comparison | Static publication asset; `notebooks/seasonality_identification_example.ipynb` documents the worked comparison | `paper/synthetic_stl_tseda_3h_11h_24h.png` |
| Figure 5: Operational flow from source system to decision-ready signal | Static publication asset | `paper/Fig3.pdf` |
| Table 1: claims and boundaries | Static manuscript table | `paper/manuscript.tex` |
| Table 2: initial process routes and analytical actions | Static manuscript table | `paper/manuscript.tex` |
| Table 3: cadence-aware minimum length | Static manuscript table | `paper/manuscript.tex` |
| Table 4: synthetic process-routing matrix | `make process-screening-5`; `software/tseda/experiments/run_process_assessment_study.py` | `results/process-screening-validation/process_screening_summary.md` and companion CSV files |
| Table 5: process-route accuracy by true class | `make process-screening-5`; `software/tseda/experiments/summarize_process_assessment.py` | `results/process-screening-validation/process_screening_confusion.csv` |
| Table 6: route recall and precision summary | `make process-screening-5`; `software/tseda/experiments/summarize_process_assessment.py` | `results/process-screening-validation/process_screening_rates.csv` |
| Table 7: selected false-route rates | `make process-screening-5`; `software/tseda/experiments/summarize_process_assessment.py` | `results/process-screening-validation/process_screening_false_routes.csv` |
| Table 8: window-refinement tau sensitivity | `make sensitivity-analysis`; `software/tseda/experiments/run_sensitivity_analysis.py` | `results/sensitivity/tau_sensitivity_summary.csv`; `results/sensitivity/tau_sensitivity.tex` |
| Table 9: real-world benchmark provenance | `make real-world-benchmark`; `software/tseda/experiments/run_real_world_benchmark.sh` | `results/real-world-benchmark/comprehensive_dataset_results.csv`; `results/real-world-benchmark/comprehensive_dataset_results.md` |
| Table 10: headline real-world outcomes | `make real-world-benchmark`; `software/tseda/tests/test_comprehensive_dataset.py` | `results/real-world-benchmark/comprehensive_dataset_results.md` |
| Table 11: real-world process routes and periods | `make real-world-benchmark`; `software/tseda/experiments/run_real_world_benchmark.sh` | `results/real-world-benchmark/comprehensive_dataset_results.csv` |
| Table 12: full-series and active-scope comparison | `make real-world-benchmark`; `software/tseda/experiments/run_real_world_benchmark.sh` | `results/real-world-benchmark/comprehensive_dataset_results.csv` |
| Table 13: SSA/STL/MSTL explained variance | `make real-world-comparison`; `software/tseda/experiments/run_real_world_comparison.py` | `results/real-world-benchmark/cross_method_variance_comparison.csv`; `results/real-world-benchmark/cross_method_variance_comparison.md` |
| Section 2.3 Example A: coffee prices | `software/tseda/experiments/run_real_world_benchmark.sh`; `software/tseda/src/tseda/notebook_api.py` | `results/real-world-benchmark/`; `paper/coffee_stl_default.png` |
| Section 2.3 Example B: synthetic 3-hour, 11-hour, and 24-hour structure | `notebooks/seasonality_identification_example.ipynb`; `software/tseda/src/tseda/notebook_api.py` | `paper/synthetic_stl_tseda_3h_11h_24h.png` |
| Section 3.1 Notebook workflow code chunk | `notebooks/seasonality_identification_example.ipynb`; `software/tseda/src/tseda/notebook_api.py` | No separate generated file; reproducible through the public Notebook API |

Some manuscript tables are static LaTeX compositions of values generated by the runners above.
Rebuild those results before compiling the manuscript with `make manuscript`, because `make manuscript` validates the sensitivity CSV against selected manuscript values.

## Repository Structure

```text
.
├── Makefile                         # Root submission and reproduction targets
├── pyproject.toml                   # Archive-level Python environment
├── uv.lock                          # Archive-level locked dependencies
├── reproducibility.md               # Detailed environment and execution supplement
├── tseda_baseline_manifest.md       # Historical baseline capture
├── paper/                           # Canonical manuscript, JSS assets, and PDFs
├── arxiv/                           # Generated arXiv variant
├── software/tseda/                  # Submitted tseda v5.2 source snapshot
├── scripts/                         # Submission-integrity and size checks
├── notebooks/                       # Figure and worked-example notebooks
├── real_world/                      # Supplementary real-world inputs
├── results/                         # Runner-generated evidence and captures
├── images/                          # Publication workflow and overview figures
└── documents/                       # Supporting publication notes
```

### Key directory roles

- `software/tseda/` contains the vendored package snapshot with `src/tseda/`, bundled data, tests, package lockfile, and experiment runners.
- `scripts/` contains `check_submission_size.py`, which rejects staged files of 50 MB or more.
- `notebooks/` contains figure-generation and worked-example notebooks.
- `real_world/` contains supplementary inputs such as the QPS and VIC datasets.
- `results/` contains generated raw data, summaries, reports, environment records, and checksums.
- `images/` contains overview and worked-example figures that support the manuscript narrative.
- `documents/` contains supporting simulation, sensitivity, and review notes.
- `reproducibility.md` documents the reproducibility environment and command surfaces in more detail.

## Environment & Integrity Verification

### Inspect package and environment metadata

The active package snapshot declares:

- Package version: `5.2`
- Python requirement: `>=3.12`
- License: MIT

The archive-level `pyproject.toml` declares Python `==3.13.*`, while `software/tseda/pyproject.toml` declares the package's supported Python floor of `>=3.12`.
Use `uv sync --frozen --python 3.13` for the archive workflow and `software/tseda/uv.lock` for the package environment.

### Run package tests

```bash
make test-tseda
```

This is the package-level unit and integration suite under `software/tseda/tests/`.

### Verify real-world evidence

```bash
make real-world-benchmark
make real-world-comparison
```

The benchmark runner writes:

- `results/real-world-benchmark/environment.txt`
- `results/real-world-benchmark/SHA256SUMS.txt`
- `results/real-world-benchmark/comprehensive_dataset_results.csv`
- `results/real-world-benchmark/comprehensive_dataset_results.md`
- `results/real-world-benchmark/cross_method_variance_comparison.csv`
- `results/real-world-benchmark/cross_method_variance_comparison.md`
- `results/real-world-benchmark/white_noise_control_results.json`
- `results/real-world-benchmark/white_noise_control_results.md`

The benchmark SHA256 manifest is verified by the shell runner after generation.

### Verify process-screening evidence

The full process-screening target is:

```bash
make process-screening-5
```

It writes:

- `results/process-screening-validation/process_screening_raw.csv`
- `results/process-screening-validation/process_screening_confusion.csv`
- `results/process-screening-validation/process_screening_rates.csv`
- `results/process-screening-validation/process_screening_stratum_rates.csv`
- `results/process-screening-validation/process_screening_false_routes.csv`
- `results/process-screening-validation/process_screening_decisions.csv`
- `results/process-screening-validation/process_screening_stage_rates.csv`
- `results/process-screening-validation/process_screening_summary.md`

The runner clears the selected output directory before recreating the batch.

### Verify tau sensitivity evidence

```bash
make sensitivity-analysis
```

The generated evidence is under `results/sensitivity/`:

- `tau_sensitivity_raw.csv`
- `tau_sensitivity_summary.csv`
- `tau_sensitivity_confirmation.csv`
- `tau_sensitivity_confirmation_summary.csv`
- `tau_sensitivity.tex`
- `sensitivity_report.md`
- `SHA256SUMS.txt`

After regeneration, verify the sensitivity manifest with:

```bash
cd results/sensitivity
sha256sum -c SHA256SUMS.txt
cd ../..
```

### Inspect manifests and provenance

Use the current package, benchmark, and study records to verify provenance:

```bash
cat results/real-world-benchmark/environment.txt
sha256sum -c results/real-world-benchmark/SHA256SUMS.txt
cat results/sensitivity/sensitivity_report.md
sha256sum -c results/sensitivity/SHA256SUMS.txt
```

`tseda_baseline_manifest.md` records an earlier baseline capture and is historical provenance.
It is not a substitute for the v5.2 package metadata and runner-generated environment records in `results/`.

For a submission-wide staged checksum command, use:

```bash
make checksums
```

Before staging a JSS archive, check submission file sizes with:

```bash
python3 scripts/check_submission_size.py
```
