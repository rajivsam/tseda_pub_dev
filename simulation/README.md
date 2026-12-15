# 5.0.0 Process-Screening Simulation

Run the initial 10-runs-per-cell study from this directory:

```bash
cd /home/rajiv/programming/tseda_pub_dev/simulation
./run_process_screening_batched.sh
```

The launcher uses the pinned publication environment, `tseda==5.0.0`, rather than the embedded 4.0.0 checkout. It runs the diffuse-noise-expanded mix and excludes edge-periodic cases.

Canonical output:

```text
../results/process-screening-5.0.0-diffuse-noise-runs10/
```

Files:

- `process_screening_raw.csv`
- `process_screening_confusion.csv`
- `process_screening_rates.csv`
- `process_screening_summary.md`
- `environment.json`

Rerunning resumes the checkpoint. Override the iteration settings:

```bash
RUNS_PER_CELL=10 BATCH_SIZE=50 ./run_process_screening_batched.sh
OUTPUT_DIR=../results/process-screening-5.0.0-custom RUNS_PER_CELL=20 ./run_process_screening_batched.sh
```

Run a single batch directly if needed:

```bash
uv run --project .. python run_process_screening.py --runs-per-cell 10 --batch-size 50 --output-dir ../results/process-screening-5.0.0-diffuse-noise-runs10
```

Display tabulated results after a run:

```bash
uv run --project .. python summarize_process_screening.py

Do not pipe this command through `tail`; the summary is 63 lines and `tail` will show only the final section.
```

To display a custom result directory:

```bash
uv run --project .. python summarize_process_screening.py --output-dir ../results/process-screening-5.0.0-custom
```
