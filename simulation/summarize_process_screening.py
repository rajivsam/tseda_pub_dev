"""Print a tabulated summary of the 5.0.0 process-screening simulation."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = (
    PROJECT_ROOT / "results" / "process-screening-5.0.0-diffuse-noise-runs10"
)


def format_percent(value: float) -> str:
    if pd.isna(value):
        return "n/a"
    return f"{100.0 * float(value):.1f}%"


def format_interval(row: pd.Series) -> str:
    if pd.isna(row["wilson_lower"]):
        return "n/a"
    return (
        f"[{100.0 * float(row['wilson_lower']):.1f}%, "
        f"{100.0 * float(row['wilson_upper']):.1f}%]"
    )


def print_table(title: str, frame: pd.DataFrame) -> None:
    print(f"\n{title}")
    print(frame.to_string(index=False))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    raw_path = args.output_dir / "process_screening_raw.csv"
    if not raw_path.exists():
        raise SystemExit(
            f"No simulation checkpoint found at {raw_path}. "
            "Run ./run_process_screening_batched.sh first."
        )

    raw = pd.read_csv(raw_path)
    required = {"true_class", "subtype", "sample_length", "final_process_route"}
    missing = required.difference(raw.columns)
    if missing:
        raise SystemExit(f"Checkpoint is missing required columns: {', '.join(sorted(missing))}")

    route_order = ["noise", "persistence", "structure", "unidentified"]

    confusion = pd.crosstab(
        raw["true_class"],
        raw["final_process_route"],
        dropna=False,
    ).reindex(index=["noise", "persistence", "structure"])
    for route in route_order:
        if route not in confusion.columns:
            confusion[route] = 0
    confusion = confusion[[route for route in route_order if route in confusion.columns]]
    confusion["total"] = confusion.sum(axis=1)
    confusion.insert(0, "true_class", confusion.index)
    confusion = confusion.reset_index(drop=True)

    print("5.0.0 Process-Screening Simulation Summary")
    print(f"Checkpoint: {raw_path}")
    print(f"Rows: {len(raw)}")

    structure_routes = int((raw["final_process_route"] == "structure").sum())
    persistence_routes = int((raw["final_process_route"] == "persistence").sum())
    noise_routes = int((raw["final_process_route"] == "noise").sum())
    unidentified_routes = int((raw["final_process_route"] == "unidentified").sum())

    print("\nHeadline")
    print(f"  structure={structure_routes}/{len(raw)}")
    print(f"  persistence={persistence_routes}/{len(raw)}")
    print(f"  noise={noise_routes}/{len(raw)}")
    print(f"  unidentified={unidentified_routes}/{len(raw)}")

    noise_truth = raw[raw["true_class"] == "noise"]
    noise_as_structure = int(
        (noise_truth["final_process_route"] == "structure").sum()
    )
    print(
        "  diffuse-noise falsely routed to structure="
        f"{noise_as_structure}/{len(noise_truth)}"
    )

    print_table("Confusion matrix", confusion)

    route_groups = (
        raw.groupby(["subtype", "noise_parameter"], dropna=False)
        .agg(runs=("case_id", "count") if "case_id" in raw else ("subtype", "count"))
        .reset_index()
    )

    for route in route_order:
        route_groups[route] = 0

    for (subtype, noise_parameter), group in raw.groupby(
        ["subtype", "noise_parameter"], dropna=False
    ):
        matching = (
            (route_groups["subtype"] == subtype)
            & (
                route_groups["noise_parameter"].isna()
                if pd.isna(noise_parameter)
                else route_groups["noise_parameter"] == noise_parameter
            )
        )
        route_counts = group["final_process_route"].value_counts()
        for route in route_order:
            route_groups.loc[matching, route] = int(route_counts.get(route, 0))

    route_groups["label"] = route_groups.apply(
        lambda row: (
            f"{row['subtype']} (p={row['noise_parameter']:.1f})"
            if pd.notna(row["noise_parameter"])
            else str(row["subtype"])
        ),
        axis=1,
    )
    route_groups = route_groups[
        ["label", "runs", *[route for route in route_order if route in route_groups]]
    ].rename(columns={"label": "subtype"})

    print_table("Route counts by signal subtype", route_groups)

    rates_path = args.output_dir / "process_screening_rates.csv"
    if rates_path.exists():
        rates = pd.read_csv(rates_path)
        display_rates = rates[
            [
                "metric",
                "successes",
                "denominator",
                "estimate",
                "wilson_lower",
                "wilson_upper",
            ]
        ].copy()
        display_rates["estimate"] = display_rates["estimate"].map(format_percent)
        display_rates["wilson_95"] = display_rates.apply(format_interval, axis=1)
        display_rates = display_rates.drop(columns=["wilson_lower", "wilson_upper"])
        print_table("Power and false-route rates", display_rates)

    noise = raw[raw["true_class"] == "noise"]
    noise_summary = (
        noise.groupby(
            ["subtype", "noise_parameter", "final_process_route"],
            dropna=False,
        )
        .size()
        .unstack(fill_value=0)
        .reset_index()
    )
    if not noise_summary.empty:
        print_table("Diffuse-noise detection detail", noise_summary)


if __name__ == "__main__":
    main()
