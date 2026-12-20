#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
package="$root/software/tseda"
output_dir="$root/results/real-world-benchmark"

mkdir -p "$output_dir"
cd "$package"

uv sync --frozen --python 3.13 --extra dev
PYTHONPATH=src uv run --frozen pytest -q tests/test_comprehensive_dataset.py
PYTHONPATH=src uv run --frozen pytest -q tests/test_comparison_validation_similar_methods.py
PYTHONPATH=src uv run --frozen python experiments/run_real_world_comparison.py

python_version="$(PYTHONPATH=src uv run --frozen python -c 'import sys; print("Python " + ".".join(map(str, sys.version_info[:3])))')"
package_version="$(PYTHONPATH=src uv run --frozen python -c 'import importlib.metadata as m; print(m.version("tseda"))')"
commit="$(git rev-parse HEAD 2>/dev/null || printf 'unknown')"

cat > "$output_dir/environment.txt" <<EOF
python=$python_version
package_tseda=$package_version
package_commit=$commit
platform=$(PYTHONPATH=src uv run --frozen python -c 'import platform; print(platform.platform())')
EOF

cd "$root"
sha256sum \
    software/tseda/uv.lock \
    software/tseda/data/coffee_prices.csv \
    software/tseda/data/trimmed_biomass\ -\ generated_biomass_MW_series.csv \
    software/tseda/data/monthly-car-sales.csv \
    software/tseda/data/uci_air_quality_hourly_co.csv \
    software/tseda/data/ticket_resolution_hourly_nyc311.csv \
    software/tseda/data/hyndman_arrivals_quarterly_japan.csv \
    software/tseda/data/hyndman_goog_daily_close.csv \
    software/tseda/data/hyndman_hyndsight_daily_pageviews.csv \
    software/tseda/data/hyndman_sunspot_monthly_area.csv \
    software/tseda/data/hyndman_usconsumption_quarterly_consumption.csv \
    software/tseda/data/comprehensive_test/comprehensive_dataset_results.csv \
    software/tseda/data/comprehensive_test/comprehensive_dataset_results.md \
    software/tseda/data/comprehensive_test/results_meta-data.md \
    software/tseda/data/comprehensive_test/white_noise_control_results.json \
    software/tseda/data/comprehensive_test/white_noise_control_results.md \
    results/real-world-benchmark/environment.txt \
    results/real-world-benchmark/cross_method_variance_comparison.csv \
    results/real-world-benchmark/cross_method_variance_comparison.md \
    > "$output_dir/SHA256SUMS.txt"

cp -f \
    software/tseda/data/comprehensive_test/comprehensive_dataset_results.csv \
    software/tseda/data/comprehensive_test/comprehensive_dataset_results.md \
    software/tseda/data/comprehensive_test/results_meta-data.md \
    software/tseda/data/comprehensive_test/white_noise_control_results.json \
    software/tseda/data/comprehensive_test/white_noise_control_results.md \
    "$output_dir/"

sha256sum -c "$output_dir/SHA256SUMS.txt"
