#!/usr/bin/env bash
set -euo pipefail

package_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
publication_root="$(cd "$package_root/../.." && pwd)"
cd "$publication_root"

runs_per_cell="${RUNS_PER_CELL:-100}"
batch_size="${BATCH_SIZE:-50}"
seed_stream="${SEED_STREAM:-validation_seed_stream}"
output_dir="${OUTPUT_DIR:-results/process-screening-validation}"
if [[ "$output_dir" != /* ]]; then
    output_dir="$publication_root/$output_dir"
fi

rm -rf "$output_dir"
mkdir -p "$output_dir"

echo "Process-screening start: seed_stream=$seed_stream, runs_per_cell=$runs_per_cell, batch_size=$batch_size"
echo "Process-screening output: $output_dir"

target_series="$(uv run --project "$publication_root" python - <<PY
import sys
sys.path.insert(0, "$package_root/experiments")
import run_process_assessment_study
print(len(run_process_assessment_study.build_cases($runs_per_cell, seed_stream="$seed_stream")))
PY
)"

while true; do
    completed=0
    if [[ -f "$output_dir/process_screening_raw.csv" ]]; then
        completed=$(( $(wc -l < "$output_dir/process_screening_raw.csv") - 1 ))
    fi

    uv run --project "$publication_root" python "$package_root/experiments/run_process_assessment_study.py" \
        --runs-per-cell "$runs_per_cell" \
        --batch-size "$batch_size" \
        --seed-stream "$seed_stream" \
        --output-dir "$output_dir" \
        --resume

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

uv run --project "$publication_root" python "$package_root/experiments/summarize_process_assessment.py" \
    --output-dir "$output_dir" \
    --markdown-output "$output_dir/process_screening_summary.md"
