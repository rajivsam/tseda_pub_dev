# `tseda` Manuscript Baseline Manifest

**Captured:** 2026-11-29  
**Baseline purpose:** immutable starting point for manuscript, evidence, and
reproducibility work; no package behavior was changed during capture.

## Repository identity

| Field | Value |
|---|---|
| Repository | `rajivsam/tseda` |
| URL | https://github.com/rajivsam/tseda |
| Branch | `main` |
| Commit | `1812ecedd6f4aa02fb2ac7c27cf9f1bc057dcb23` |
| Commit timestamp | `2026-11-29T07:46:35+05:30` |
| Commit subject | `adding process schematic.` |
| Worktree status | Clean (`git status --porcelain=v2` returned no entries) |
| Remote | `git@github.com:rajivsam/tseda.git` |

The earlier planning review used commit
`b0f5684fb163288121e4a4a532061a47533a0de6`. The live `main` branch advanced
before execution, so all subsequent manuscript work must use the newer audited
commit above unless an explicit revision is recorded.

## Package baseline

| Field | Value |
|---|---|
| Package | `tseda` |
| Version | `3.3` |
| Python | `>=3.12` |
| Build backend | `setuptools.build_meta` |
| Build requirements | `setuptools>=68`, `wheel` |
| Package layout | `src/tseda` |
| Runtime console script | `tseda = tseda.user_interface.ts_analyze_ui:main` |
| Development extra | `pytest>=8.0`, `pytest-cov>=7.0.0` |
| Documentation extra | Sphinx, Furo, MyST Parser, Sphinx Copybutton |
| License | MIT |

The repository contains a committed `uv.lock`. `uv 0.12.0` was available in the
capture environment.

## Immutable-file checksums

SHA-256 checksums:

```text
b7a8e475b60531dd24e0c6d49d65102bdede179cf7163b83da07dcc42128a66d  uv.lock
333a04f6f88344f8e56ffbe06ecdf146c8a8e882f3bf5e448ce7841c40ec5fd5  pyproject.toml
86bc8d0beb99da36d1d8c9a4bc6b22936669aee30f20f0a89d5c591d08221f1b  requirements.txt
1b3fb434ae0919a05b6f6d57e2bd67b5085208cb7cead9d08a41eb47b65e9d30  references.bib

65fc16f8526810598d8db83b0a21de5def6158d34bfb64486905194940f19312  data/simulation_studies/simulation_study_raw.csv
e1c9b72ff8b74a7d72d50d232cf8f02704581878af5d4eed0606a980eb7aea14  data/simulation_studies/simulation_study_summary.csv
cec100cc6b17f5b6273efa05d1211949d4b537c2295a19b58b7dbb1c47c56eba  data/simulation_studies/simulation_study_summary.md
e4045b9c484e93569457cb4b51022333029950570e33e970d0a20677a9808b6e  data/simulation_studies/simulation_study_summary.tex

edf4218a00258bfa64313b0946cb1ecd9770feb55ca8915a72610f2673bf9e24  documents/decomposition_process_spec.md
0883db1b6c9192e668527fe7b5b6ab5aeb107b8eedbfa92a9600588c1e0536e6  documents/process_aware_ssa_design.md
98444df885fb7be3040d2705c7f033f05576e8c950717d1f6da37b55da87dc82  documents/synthetic_data_studies.md
0f2c683f3dcd4786f4a3d00a124ee4ed2d8b078858a2adf724d71ee421dde7ab  documents/test_datasets_report.md
540007737b6a17d0c3a36cdb07044c3a7845a1240cd874f7860e3139b2961adc  documents/test_case_ground_truth.md
```

The raw simulation file contains 6,001 lines including its header, matching
6,000 result rows. The summary CSV contains 30 data rows plus its header.

## Existing publication and experiment assets

### Experiment code

```text
experiments/run_simulation_study.py
```

Only one standalone experiment runner is present at baseline.

### Existing generated evidence

```text
data/simulation_studies/simulation_study_raw.csv
data/simulation_studies/simulation_study_summary.csv
data/simulation_studies/simulation_study_summary.md
data/simulation_studies/simulation_study_summary.tex
documents/synthetic_data_studies.md
documents/comparison_validation_similar_methods.md
documents/test_datasets_report.md
documents/test_case_ground_truth.md
```

### Paper-facing methods and evidence documents

```text
README.md
about_tseda.md
window_selection_algorithm.md
half_life_window_adjustment.md
references.bib
documents/ARCHITECTURE.md
documents/PRODUCT.md
documents/operational_context.md
documents/decomposition_process_flow.d2
documents/decomposition_process_spec.md
documents/process_aware_ssa_design.md
documents/process_classification_reference.md
documents/seasonality_decomposition.md
documents/synthetic_data_studies.md
documents/comparison_validation_similar_methods.md
documents/test_case_ground_truth.md
documents/test_datasets_report.md
documents/biomass_power_gen_example.md
documents/car_sales_example.md
documents/coffee_example.md
documents/white_noise_example.md
```

### Repository scale

- 23 tracked test modules.
- 24 tracked files immediately under `documents/`.
- 22 tracked top-level CSV files under `data/`.
- 38 tracked Python files under `src/tseda/`.

## Test inventory

```text
tests/test_autocorrelation_vis.py
tests/test_autocorrelation_vis_additional.py
tests/test_automatic_grouping_heuristic_additional.py
tests/test_bump_version.py
tests/test_callback_services.py
tests/test_change_point_estimator.py
tests/test_comparison_validation_similar_methods.py
tests/test_comprehensive_dataset.py
tests/test_config_loader.py
tests/test_fft_analyzer.py
tests/test_notebook_api.py
tests/test_notebook_api_additional.py
tests/test_pelt_change_point_estimator.py
tests/test_process_diagnostics.py
tests/test_sampling_prop.py
tests/test_segment_selection.py
tests/test_series_histogram_visualizer.py
tests/test_series_kde_visualizer.py
tests/test_simulation_study.py
tests/test_ssa_decomposition.py
tests/test_ssa_phase_change_detection.py
tests/test_ssa_result_summary.py
tests/test_ts_analyze_ui.py
```

## Baseline validation commands

These commands are recorded by the baseline but were not executed during A0.
Running the full test suite belongs to the smoke-evidence task after formal
specification and confidence-policy review.

### Package suite

```bash
PYTHONPATH=src pytest -q
```

### Focused publication smoke suite

```bash
PYTHONPATH=src pytest -q \
  tests/test_process_diagnostics.py \
  tests/test_pelt_change_point_estimator.py \
  tests/test_automatic_grouping_heuristic_additional.py \
  tests/test_ssa_decomposition.py \
  tests/test_notebook_api.py \
  tests/test_simulation_study.py
```

### Benchmark consistency

```bash
PYTHONPATH=src pytest -q \
  tests/test_comprehensive_dataset.py \
  tests/test_comparison_validation_similar_methods.py
```

### Dataset report

```bash
PYTHONPATH=src python -m tseda \
  --generate-test-dataset-report \
  --report-output documents/test_datasets_report.md
```

### Existing reduced simulation test

```bash
PYTHONPATH=src pytest -q tests/test_simulation_study.py
```

### Complete existing simulation command

Do not run until Phase A protocol gates are complete.

```bash
PYTHONPATH=src python experiments/run_simulation_study.py \
  --replications 200 \
  --workers 1 \
  --max-cells 50 \
  --output-dir data/simulation_studies
```

## Missing manuscript infrastructure

Absent at the baseline commit:

- root `Makefile`;
- `paper/` directory;
- `.github/workflows/`;
- one-command paper artifact generation;
- clean-install paper reproduction workflow;
- generated-artifact checksum manifest;
- paper manuscript source and bibliography build configuration.

These are publication-infrastructure gaps, not package-method gaps.

## Baseline limitations

- Existing experiment code produces `tseda` results only; comparator code is
  presently implemented in a test-oriented form.
- The existing simulation summary is exploratory evidence, not a finalized
  held-out analysis.
- The existing `confidence` values must not be interpreted as calibrated
  probabilities without a separate calibration study.
- Dataset provenance is documented but still requires frozen manifests and
  primary/secondary classification.
- Baseline capture did not execute tests or regenerate any result.

## A0 acceptance

- [x] Exact live commit recorded.
- [x] Clean repository status recorded.
- [x] Lockfile and generated-result checksums recorded.
- [x] Test and document inventories recorded.
- [x] Paper infrastructure absence recorded.
- [x] Validation commands recorded.
- [x] No package or experiment files changed.

**Task A0 status:** `done`

**Next task:** A1 — create the gap and claim-to-evidence ledgers.
