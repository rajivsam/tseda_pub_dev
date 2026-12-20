#!/usr/bin/env bash
set -euo pipefail

package="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
root="$(cd "$package/../.." && pwd)"
output_dir="$root/results/sensitivity"
replications=200
sample_length=200

while [[ $# -gt 0 ]]; do
    case "$1" in
        --smoke)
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
        --sample-length)
            sample_length="$2"
            shift 2
            ;;
        --sample-length=*)
            sample_length="${1#*=}"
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
        *)
            echo "Unknown sensitivity argument: $1" >&2
            exit 2
            ;;
    esac
done

if [[ "$output_dir" != /* ]]; then
    output_dir="$root/$output_dir"
fi

rm -rf "$output_dir"
mkdir -p "$output_dir"

printf '[persistence sensitivity] Started: %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
printf '[persistence sensitivity] Replications per DGP: %s\n' "$replications"
printf '[persistence sensitivity] Sample length: %s\n' "$sample_length"
printf '[persistence sensitivity] Output: %s\n' "$output_dir"

cd "$package"
uv sync --frozen --python 3.13 --extra dev
PYTHONPATH=src uv run --frozen python experiments/run_sensitivity_analysis.py \
    --persistence-sensitivity \
    --replications "$replications" \
    --sample-length "$sample_length" \
    --output-dir "$output_dir"

printf '[persistence sensitivity] Completed: %s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
printf '[persistence sensitivity] Report: %s/sensitivity_report.md\n' "$output_dir"
