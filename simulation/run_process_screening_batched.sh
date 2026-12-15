#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

runs_per_cell="${RUNS_PER_CELL:-10}"
batch_size="${BATCH_SIZE:-50}"
output_dir="${OUTPUT_DIR:-results/process-screening-5.0.0-diffuse-noise-runs10}"
if [[ "$output_dir" != /* ]]; then
    output_dir="$root/$output_dir"
fi

mkdir -p "$output_dir"

target_series="$(uv run --project "$root" python - <<PY
import sys
sys.path.insert(0, "$root/simulation")
import run_process_screening
print(len(run_process_screening.build_cases($runs_per_cell)))
PY
)"

while true; do
    completed=0
    if [[ -f "$output_dir/process_screening_raw.csv" ]]; then
        completed=$(( $(wc -l < "$output_dir/process_screening_raw.csv") - 1 ))
    fi

    uv run --project "$root" python "$root/simulation/run_process_screening.py" \
        --runs-per-cell "$runs_per_cell" \
        --batch-size "$batch_size" \
        --output-dir "$output_dir"

    new_completed=0
    if [[ -f "$output_dir/process_screening_raw.csv" ]]; then
        new_completed=$(( $(wc -l < "$output_dir/process_screening_raw.csv") - 1 ))
    fi

    if (( new_completed <= completed )) && (( new_completed < target_series )); then
        echo "Process-screening batch failed to advance: $completed -> $new_completed." >&2
        exit 1
    fi

    if (( new_completed >= target_series )); then
        break
    fi
done

echo "Completed $target_series/$target_series process-screening series."
