#!/usr/bin/env bash
set -euo pipefail

# Run from repository root
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

DIST_DIR="dist/jss_submission"
rm -rf "$DIST_DIR"
mkdir -p "$DIST_DIR"

echo "==> 1. Building compiled JSS manuscript PDF..."
make jss-submission
cp paper/submission/manuscript.pdf "$DIST_DIR/manuscript.pdf"

echo "==> 2. Packaging LaTeX source bundle (manuscript_source.zip)..."
(
  cd paper/submission
  zip -q "../../$DIST_DIR/manuscript_source.zip" \
    manuscript.tex \
    references.bib \
    Fig1.png \
    Fig2.png \
    Fig3.pdf \
    coffee_stl_default.png \
    synthetic_stl_tseda_3h_11h_24h.png
)

echo "==> 3. Creating standalone manuscript code replication script..."
cat << 'EOF' > replication_code.py
"""
Standalone replication script for the code snippets in:
'Exploratory Assessment of Time Series: A Reproducible Methodology for Evaluating Signal Structure'
"""
import numpy as np
import pandas as pd
from tseda import NotebookThreeStepAPI, load_example_series

# --- Section 2.3, Example A: Coffee prices ---
print("=== Section 2.3, Example A: Coffee prices ===")
coffee_series = load_example_series("coffee_prices")
api_coffee = NotebookThreeStepAPI(coffee_series)
full_coffee = api_coffee.get_process_analysis(scope="full_series")
record_coffee = api_coffee.build_evidence_record(dataset_name="coffee_prices")

print(full_coffee["process_classification"]["label"])
print(full_coffee["decomposition_suitability"]["status"])
print(record_coffee["decision"]["state"])

# --- Section 2.3, Example B: Synthetic 3-hour, 11-hour, and 24-hour structure ---
print("\n=== Section 2.3, Example B: Synthetic multi-periodic series ===")
n = 1000
t = np.arange(n)
rng = np.random.default_rng(20261226)
deterministic = (
    np.sin(2 * np.pi * t / 3.0)
    + 0.8 * np.sin(2 * np.pi * t / 11.0)
    + 0.6 * np.sin(2 * np.pi * t / 24.0)
)
rms = np.sqrt(np.mean(deterministic**2))
y = deterministic + rng.normal(0.0, 0.05 * rms, n)
index = pd.date_range("2022-01-01", periods=n, freq="h")
synth_series = pd.Series(y, index=index, name="Synthetic")

api_synth = NotebookThreeStepAPI(synth_series)
process_synth = api_synth.get_process_analysis(scope="full_series", extra_periods=[])
print(process_synth["process_classification"]["label"])
print(process_synth["decomposition_suitability"]["status"])
print([item["period"] for item in process_synth["periodic_components"]])

# --- Section 3.1: Functional workflow and evidence record ---
print("\n=== Section 3.1: Monthly car sales workflow ===")
car_series = load_example_series("monthly_car_sales")
api_car = NotebookThreeStepAPI(car_series)
process_car = api_car.get_process_analysis(scope="full_series")
record_car = api_car.build_evidence_record(dataset_name="monthly_car_sales")

print(process_car["process_classification"]["label"])
print(record_car["decision"]["state"])
print(record_car["process_assessment"]["full_series"]["decomposition_suitability"]["status"])
EOF

echo "==> 4. Packaging software & replication archive (tseda_replication.zip)..."
zip -rq "$DIST_DIR/tseda_replication.zip" \
  README.md \
  Makefile \
  pyproject.toml \
  uv.lock \
  reproducibility.md \
  tseda_baseline_manifest.md \
  replication_code.py \
  software/tseda \
  scripts \
  notebooks \
  real_world \
  results \
  images \
  documents \
  -x "*.git*" "*.venv*" "*__pycache__*" "*.pytest_cache*" "*.DS_Store"

# Clean up temporary root replication_code.py (it is preserved inside the zip)
rm -f replication_code.py

echo "==> 5. Verifying archive sizes (JSS 50 MB limit check)..."
ls -lh "$DIST_DIR"
for f in "$DIST_DIR"/*; do
  size_mb=$(du -m "$f" | cut -f1)
  if [ "$size_mb" -ge 50 ]; then
    echo "WARNING: $f is ${size_mb}MB (exceeds 50MB JSS portal limit!)."
    echo "Consider excluding results/process-screening-validation/process_screening_raw.csv from the zip."
  fi
done

echo "==> Done! Upload the three files inside $DIST_DIR/ to the JSS portal."
