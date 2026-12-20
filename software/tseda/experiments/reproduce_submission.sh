#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"

usage() {
    cat <<'EOF'
Usage: software/tseda/experiments/reproduce_submission.sh [--software] [--real-world] [--simulation] [--all]

Runs reproduction stages sequentially. With no options, runs --all.

Stages:
  --software    Run the package test suite
  --real-world  Run the 10-series real-world benchmark and white-noise control
  --simulation  Run the configurable 5.0.0 process-screening study
  --all         Run software, real-world, and process-screening stages
EOF
}

run_software=false
run_real_world=false
run_simulation=false

if (( $# == 0)); then
    run_software=true
    run_real_world=true
    run_simulation=true
else
    while (( $# > 0)); do
        case "$1" in
            --software) run_software=true ;;
            --real-world) run_real_world=true ;;
            --simulation) run_simulation=true ;;
            --all)
                run_software=true
                run_real_world=true
                run_simulation=true
                ;;
            -h|--help) usage; exit 0 ;;
            *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
        esac
        shift
    done
fi

cd "$root"

if [[ "$run_software" == true ]]; then
    make test-tseda
fi
if [[ "$run_real_world" == true ]]; then
    make real-world-benchmark
fi
if [[ "$run_simulation" == true ]]; then
    make process-screening-5
fi
