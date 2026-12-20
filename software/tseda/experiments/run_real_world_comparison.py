#!/usr/bin/env python3
import csv
from pathlib import Path

import numpy as np
from statsmodels.tsa.seasonal import MSTL, STL

from tseda.decomposition.variance_metrics import compute_reconstruction_variance
from tseda.notebook_api import NotebookThreeStepAPI, load_series_from_csv


COMPARISON_DATASETS = (
    ("monthly_car_sales", "data/monthly-car-sales.csv", 12),
    ("uci_air_quality_hourly_co", "data/uci_air_quality_hourly_co.csv", 24),
    ("hyndman_arrivals_quarterly_japan", "data/hyndman_arrivals_quarterly_japan.csv", 4),
    ("hyndman_hyndsight_daily_pageviews", "data/hyndman_hyndsight_daily_pageviews.csv", 7),
    ("hyndman_sunspot_monthly_area", "data/hyndman_sunspot_monthly_area.csv", 132),
    ("ticket_resolution_hourly_nyc311", "data/ticket_resolution_hourly_nyc311.csv", 24),
)

ROOT = Path(__file__).resolve().parents[3]
PACKAGE = ROOT / "software" / "tseda"
OUTPUT_DIR = ROOT / "results" / "real-world-benchmark"


def explained_and_unexplained(observed: np.ndarray, fitted: np.ndarray) -> tuple[float, float]:
    return compute_reconstruction_variance(observed, fitted)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []

    for name, relative_path, period in COMPARISON_DATASETS:
        dataset_path = PACKAGE / relative_path
        series = load_series_from_csv(str(dataset_path))
        api = NotebookThreeStepAPI(series)
        suitability = api.get_suitability_result()
        if not suitability.is_suitable:
            raise RuntimeError(f"{name} did not pass the initial suitability triage")

        api.suggest_grouping_with_window_autotune()
        ssa = api._ensure_ssa()
        observed = ssa.get_reconstructed_series("raw_signal")
        structural = ssa.get_reconstructed_series("structural_signal")
        if observed is None or structural is None:
            raise RuntimeError(f"{name} did not produce SSA reconstructed series")

        observed_values = observed.to_numpy(dtype=float)
        structural_values = structural.to_numpy(dtype=float)
        ssa_explained, ssa_unexplained = explained_and_unexplained(
            observed_values, structural_values
        )

        stl_result = STL(observed_values, period=period).fit()
        mstl_result = MSTL(observed_values, periods=(period,)).fit()
        stl_explained, stl_unexplained = explained_and_unexplained(
            observed_values,
            np.asarray(stl_result.trend) + np.asarray(stl_result.seasonal),
        )
        mstl_explained, mstl_unexplained = explained_and_unexplained(
            observed_values,
            np.asarray(mstl_result.trend) + np.asarray(mstl_result.seasonal),
        )

        rows.append(
            {
                "dataset": name,
                "documented_period": period,
                "ssa_explained_percent": ssa_explained,
                "ssa_unexplained_percent": ssa_unexplained,
                "stl_explained_percent": stl_explained,
                "stl_unexplained_percent": stl_unexplained,
                "mstl_explained_percent": mstl_explained,
                "mstl_unexplained_percent": mstl_unexplained,
                "ssa_minus_stl_percentage_points": ssa_explained - stl_explained,
                "ssa_minus_mstl_percentage_points": ssa_explained - mstl_explained,
            }
        )

    csv_path = OUTPUT_DIR / "cross_method_variance_comparison.csv"
    fieldnames = list(rows[0])
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    md_path = OUTPUT_DIR / "cross_method_variance_comparison.md"
    lines = [
        "# Cross-method variance comparison",
        "",
        "This comparison is computed over each complete series.",
        "The SSA and alternative-method results use the SSA-preprocessed observed series.",
        "STL and MSTL receive the documented period and retain default library settings.",
        "",
        "| Dataset | Period | SSA explained | SSA unexplained | STL explained | STL unexplained | MSTL explained | MSTL unexplained | SSA - STL pp | SSA - MSTL pp |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            "| {dataset} | {documented_period:g} | {ssa_explained_percent:.2f}% | "
            "{ssa_unexplained_percent:.2f}% | {stl_explained_percent:.2f}% | "
            "{stl_unexplained_percent:.2f}% | {mstl_explained_percent:.2f}% | "
            "{mstl_unexplained_percent:.2f}% | {ssa_minus_stl_percentage_points:+.2f} | "
            "{ssa_minus_mstl_percentage_points:+.2f} |".format(**row)
        )

    mean_ssa = float(np.mean([row["ssa_explained_percent"] for row in rows]))
    mean_stl = float(np.mean([row["stl_explained_percent"] for row in rows]))
    mean_mstl = float(np.mean([row["mstl_explained_percent"] for row in rows]))
    lines.append(
        f"| **Mean** | -- | **{mean_ssa:.2f}%** | **{100.0 - mean_ssa:.2f}%** | "
        f"**{mean_stl:.2f}%** | **{100.0 - mean_stl:.2f}%** | "
        f"**{mean_mstl:.2f}%** | **{100.0 - mean_mstl:.2f}%** | -- | -- |"
    )

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {csv_path}")
    print(f"Wrote {md_path}")


if __name__ == "__main__":
    main()
