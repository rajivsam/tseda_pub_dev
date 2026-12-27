#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
package="$root/software/tseda"
output_dir="$root/results/sensitivity"
replications=200
sample_length=200
mode="full"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --smoke)
            mode="smoke"
            replications=1
            shift
            ;;
        --replications)
            replications="$2"
            shift 2
            ;;
        --replications=*)
            replications="${1#*=}"
            shift
            ;;
        --output-dir)
            output_dir="$2"
            shift 2
            ;;
        --output-dir=*)
            output_dir="${1#*=}"
            shift
            ;;
        --sample-length)
            sample_length="$2"
            shift 2
            ;;
        --sample-length=*)
            sample_length="${1#*=}"
            shift
            ;;
        *)
            echo "Unknown tau sensitivity argument: $1" >&2
            exit 2
            ;;
    esac
done

if [[ "$output_dir" != /* ]]; then
    output_dir="$root/$output_dir"
fi

manifest="$output_dir/SHA256SUMS.txt"
rm -rf "$output_dir"
mkdir -p "$output_dir"

printf '[sensitivity rerun] Started: %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
printf '[sensitivity rerun] Mode: %s\n' "$mode"
printf '[tau sensitivity rerun] Replications: %s\n' "$replications"
printf '[sensitivity rerun] Output: %s\n' "$output_dir"

mkdir -p "$output_dir"

printf '[sensitivity rerun] Syncing package environment...\n'
cd "$package"
uv sync --frozen --python 3.13 --extra dev

printf '[tau sensitivity rerun] Running analysis...\n'
PYTHONPATH=src uv run --frozen python experiments/run_sensitivity_analysis.py \
    --tau-sensitivity \
    --replications "$replications" \
    --sample-length "$sample_length" \
    --output-dir "$output_dir"

printf '[sensitivity rerun] Generating SHA-256 manifest...\n'
cd "$root"
files=(
    "$output_dir/tau_sensitivity_raw.csv"
    "$output_dir/tau_sensitivity_summary.csv"
    "$output_dir/tau_sensitivity_confirmation.csv"
    "$output_dir/tau_sensitivity_confirmation_summary.csv"
    "$output_dir/tau_sensitivity.tex"
    "$output_dir/sensitivity_report.md"
)
sha256sum "${files[@]}" > "$manifest"

printf '[sensitivity rerun] Verifying SHA-256 manifest...\n'
sha256sum -c "$manifest"
printf '[sensitivity rerun] Completed: %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
printf '[sensitivity rerun] Report: %s/sensitivity_report.md\n' "$output_dir"
