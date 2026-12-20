#!/usr/bin/env bash
set -euo pipefail

package_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
publication_root="$(cd "$package_root/../.." && pwd)"
output_dir="$publication_root/results/real-world-benchmark"

printf '[real-world comparison] Started: %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
printf '[real-world comparison] Package: %s\n' "$package_root"
printf '[real-world comparison] Output: %s\n' "$output_dir"

mkdir -p "$output_dir"
cd "$package_root"
uv sync --frozen --python 3.13 --extra dev

printf '[real-world comparison] Running SSA/STL/MSTL comparison...\n'
PYTHONPATH=src uv run --frozen python experiments/run_real_world_comparison.py

printf '[real-world comparison] Report: %s/cross_method_variance_comparison.md\n' "$output_dir"
printf '[real-world comparison] Data: %s/cross_method_variance_comparison.csv\n' "$output_dir"
printf '[real-world comparison] Completed: %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
