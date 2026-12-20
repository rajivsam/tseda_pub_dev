# Real-world benchmark reproduction

Run the 10-series package benchmark and synthetic white-noise negative control:

```bash
make real-world-benchmark
```

This uses `software/tseda/uv.lock`, the submitted source under `software/tseda/src/`, and the bundled CSV inputs. The executable is `software/tseda/experiments/run_real_world_benchmark.sh`; it executes `tests/test_comprehensive_dataset.py` and `tests/test_comparison_validation_similar_methods.py`, copies the generated benchmark reports, generates the SSA/STL/MSTL comparison report, records environment identity, and creates an SHA-256 manifest under `results/real-world-benchmark/`.

To run only the real-world decomposition comparison:

```bash
make real-world-comparison
```

This writes `cross_method_variance_comparison.csv` and `cross_method_variance_comparison.md` under `results/real-world-benchmark/`. The CSV provides exact numeric values; the Markdown report provides the reviewer-facing table.

The benchmark is an implementation-and-regression check for the selected series. It is not a population-level accuracy claim.
