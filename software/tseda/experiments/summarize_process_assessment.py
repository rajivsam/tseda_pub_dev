"""Print a tabulated summary of the full-series process-screening study."""

from __future__ import annotations

import argparse
import json
import math
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
PUBLICATION_ROOT = PACKAGE_ROOT.parent.parent
DEFAULT_OUTPUT_DIR = PUBLICATION_ROOT / "results" / "process-screening-validation"
DEFAULT_MARKDOWN_OUTPUT = PACKAGE_ROOT / "experiments" / "simulation_results.md"


def format_percent(value: float) -> str:
    if pd.isna(value):
        return "n/a"
    return f"{100.0 * float(value):.1f}%"


def wilson_interval(successes: int, total: int, z: float = 1.96) -> tuple[float, float]:
    if total == 0:
        return (math.nan, math.nan)
    p_hat = successes / total
    denominator = 1.0 + z * z / total
    center = (p_hat + z * z / (2.0 * total)) / denominator
    radius = z * math.sqrt(
        p_hat * (1.0 - p_hat) / total + z * z / (4.0 * total * total)
    ) / denominator
    return (max(0.0, center - radius), min(1.0, center + radius))


def stratified_application_bootstrap(
    raw: pd.DataFrame,
    application_mix: dict[str, float],
    replicates: int = 1000,
    seed: int = 20261217,
) -> dict[str, tuple[float, float, float]]:
    rng = np.random.default_rng(seed)
    estimates: dict[str, list[float]] = {"structure_power": [], "structure_precision": []}

    for _ in range(replicates):
        stratum_structure_rates: dict[str, float] = {}
        for true_class in ("noise", "persistence", "structure"):
            subset = raw[raw["true_class"] == true_class]
            if subset.empty:
                stratum_structure_rates[true_class] = 0.0
                continue
            sample = subset.iloc[rng.integers(0, len(subset), size=len(subset))]
            stratum_structure_rates[true_class] = float(
                (sample["final_process_route"] == "structure").mean()
            )

        expected_true_structure = (
            application_mix.get("structure", 0.0)
            * stratum_structure_rates["structure"]
        )
        expected_predicted_structure = sum(
            application_mix.get(true_class, 0.0) * stratum_structure_rates[true_class]
            for true_class in ("noise", "persistence", "structure")
        )
        structure_power = expected_true_structure / application_mix.get("structure", 1.0)
        structure_precision = (
            expected_true_structure / expected_predicted_structure
            if expected_predicted_structure > 0.0
            else 0.0
        )
        estimates["structure_power"].append(structure_power)
        estimates["structure_precision"].append(structure_precision)

    output: dict[str, tuple[float, float, float]] = {}
    for metric, values in estimates.items():
        array = np.asarray(values, dtype=float)
        output[metric] = (
            float(np.mean(array)),
            float(np.quantile(array, 0.025)),
            float(np.quantile(array, 0.975)),
        )
    return output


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


def dataframe_to_markdown(frame: pd.DataFrame) -> str:
    def render(value: object) -> str:
        if pd.isna(value):
            return "n/a"
        if isinstance(value, float):
            return f"{value:.3f}" if value == value else "n/a"
        return str(value)

    columns = [str(column) for column in frame.columns]
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    rows = [
        "| " + " | ".join(render(value) for value in row) + " |"
        for row in frame.itertuples(index=False, name=None)
    ]
    return "\n".join([header, separator, *rows])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument(
        "--markdown-output",
        type=Path,
        default=DEFAULT_MARKDOWN_OUTPUT,
        help="Markdown report to create or refresh.",
    )
    parser.add_argument(
        "--application-mix",
        default="{\"structure\":0.60,\"persistence\":0.25,\"noise\":0.15}",
        help="Illustrative JSON class proportions unless replaced by a declared application mix.",
    )
    parser.add_argument("--bootstrap-replicates", type=int, default=1000)
    parser.add_argument("--bootstrap-seed", type=int, default=20261217)
    args = parser.parse_args()

    raw_path = args.output_dir / "process_screening_raw.csv"
    if not raw_path.exists():
        raise SystemExit(
            f"No simulation checkpoint found at {raw_path}. "
            "Run ./run_process_assessment_study.sh first; use a pilot or validation seed stream."
        )

    raw = pd.read_csv(raw_path)

    try:
        application_mix = json.loads(args.application_mix)
        application_mix = {
            key: float(application_mix.get(key, 0.0))
            for key in ("noise", "persistence", "structure")
        }
        mix_total = sum(application_mix.values())
        if mix_total <= 0.0:
            raise ValueError("application-mix proportions must sum to a positive value")
        application_mix = {key: value / mix_total for key, value in application_mix.items()}
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        raise SystemExit(f"Invalid --application-mix JSON: {exc}")

    bootstrap = stratified_application_bootstrap(
        raw,
        application_mix,
        replicates=args.bootstrap_replicates,
        seed=args.bootstrap_seed,
    )

    simulation_version = "process-routing validation"
    environment_path = args.output_dir / "environment.json"
    if environment_path.exists():
        try:
            environment = json.loads(environment_path.read_text(encoding="utf-8"))
            simulation_version = str(
                environment.get("tseda_distribution")
                or environment.get("distribution_tseda")
                or simulation_version
            )
        except (json.JSONDecodeError, OSError):
            pass
    required = {"analysis_scope", "true_class", "subtype", "sample_length", "final_process_route"}
    missing = required.difference(raw.columns)
    if missing:
        raise SystemExit(f"Checkpoint is missing required columns: {', '.join(sorted(missing))}")
    if not (raw["analysis_scope"] == "full_series").all():
        raise SystemExit("Process-screening summary requires analysis_scope=full_series for every row.")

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

    print(f"{simulation_version} Process-Screening Simulation Summary")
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
    print("  declared application mix=" + json.dumps(application_mix, sort_keys=True))
    for metric, (mean, lower, upper) in bootstrap.items():
        print(
            f"  {metric}=mean {100.0 * mean:.1f}% "
            f"[bootstrap 95% {100.0 * lower:.1f}%, {100.0 * upper:.1f}%]"
        )

    headline = (
        f"{simulation_version} Process-Screening Simulation Summary\n\n"
        f"- Checkpoint: `{raw_path}`\n"
        f"- Rows: {len(raw)}\n"
        f"- Analysis scope: full series\n"
        f"- Structure: {structure_routes}/{len(raw)}\n"
        f"- Persistence: {persistence_routes}/{len(raw)}\n"
        f"- Noise: {noise_routes}/{len(raw)}\n"
        f"- Unidentified: {unidentified_routes}/{len(raw)}\n"
        "- Diffuse-noise falsely routed to structure: "
        f"{noise_as_structure}/{len(noise_truth)}\n"
        f"- Declared application mix: `{json.dumps(application_mix, sort_keys=True)}`\n"
        + "".join(
            f"- {metric}: mean {100.0 * mean:.1f}% "
            f"[bootstrap 95% {100.0 * lower:.1f}%, {100.0 * upper:.1f}%]\n"
            for metric, (mean, lower, upper) in bootstrap.items()
        )
    )

    print_table("Confusion matrix", confusion)

    route_groups = (
        raw.groupby(["subtype", "sample_length", "noise_parameter", "snr"], dropna=False)
        .agg(runs=("case_id", "count") if "case_id" in raw else ("subtype", "count"))
        .reset_index()
    )

    for route in route_order:
        route_groups[route] = 0

    for (subtype, sample_length, noise_parameter, snr), group in raw.groupby(
        ["subtype", "sample_length", "noise_parameter", "snr"], dropna=False
    ):
        matching = (
            (route_groups["subtype"] == subtype)
            & (route_groups["sample_length"] == sample_length)
            & (
                route_groups["noise_parameter"].isna()
                if pd.isna(noise_parameter)
                else route_groups["noise_parameter"] == noise_parameter
            )
            & (
                route_groups["snr"].isna()
                if pd.isna(snr)
                else route_groups["snr"] == snr
            )
        )
        route_counts = group["final_process_route"].value_counts()
        for route in route_order:
            route_groups.loc[matching, route] = int(route_counts.get(route, 0))

    route_groups["label"] = route_groups.apply(
        lambda row: (
            f"{row['subtype']} (N={int(row['sample_length'])}, p={row['noise_parameter']:.1f})"
            if pd.notna(row["noise_parameter"])
            else (
                f"{row['subtype']} (N={int(row['sample_length'])}, SNR={row['snr']:.1f})"
                if pd.notna(row["snr"])
                else f"{row['subtype']} (N={int(row['sample_length'])})"
            )
        ),
        axis=1,
    )
    route_groups = route_groups[
        ["label", "runs", *[route for route in route_order if route in route_groups]]
    ].rename(columns={"label": "subtype"})

    print_table("Route counts by signal subtype and sample length", route_groups)

    class_metrics = []
    for true_class in ("noise", "persistence", "structure"):
        true_positive = int(
            ((raw["true_class"] == true_class)
             & (raw["final_process_route"] == true_class)).sum()
        )
        false_positive = int(
            ((raw["true_class"] != true_class)
             & (raw["final_process_route"] == true_class)).sum()
        )
        false_negative = int(
            ((raw["true_class"] == true_class)
             & (raw["final_process_route"] != true_class)).sum()
        )
        supported = true_positive + false_positive
        actual = true_positive + false_negative
        precision = true_positive / supported if supported else 0.0
        recall = true_positive / actual if actual else 0.0
        f1 = (
            2.0 * precision * recall / (precision + recall)
            if precision + recall else 0.0
        )
        class_metrics.append({
            "class": true_class,
            "precision": format_percent(precision),
            "recall": format_percent(recall),
            "f1": format_percent(f1),
            "tp": true_positive,
            "fp": false_positive,
            "fn": false_negative,
        })

    class_metrics_frame = pd.DataFrame(class_metrics)
    print_table("Precision and recall by route class", class_metrics_frame)

    stage_rows = []
    for true_class in ("structure", "persistence", "noise"):
        for sample_length in sorted(raw["sample_length"].dropna().unique()):
            subset = raw[
                (raw["true_class"] == true_class)
                & (raw["sample_length"] == sample_length)
            ]
            if subset.empty:
                continue

            if true_class == "noise":
                stage1_successes = int((subset["stage_one"] == "noise").sum()) if "stage_one" in subset else int((subset["final_process_route"] == "noise").sum())
                stage1_forwarded = 0
            else:
                if "stage_one_organized" in subset:
                    stage1_successes = int(subset["stage_one_organized"].sum())
                    stage1_forwarded = stage1_successes
                elif "stage1_organized" in subset:
                    stage1_successes = int(subset["stage1_organized"].sum())
                    stage1_forwarded = stage1_successes
                else:
                    stage1_successes = int((subset["final_process_route"] != "unidentified").sum())
                    stage1_forwarded = stage1_successes

            stage1_total = len(subset)
            stage1_low, stage1_high = wilson_interval(stage1_successes, stage1_total)

            if true_class == "noise":
                stage2_successes = 0
                stage2_forwarded = 0
            else:
                if "stage_two" in subset:
                    stage2_forwarded = int((subset["stage_two"] == true_class).sum())
                    stage2_successes = int(
                        ((subset["stage_two"] == true_class)
                         & (subset["final_process_route"] == true_class)).sum()
                    )
                else:
                    stage2_forwarded = stage1_forwarded
                    stage2_successes = int((subset["final_process_route"] == true_class).sum())

            stage2_low, stage2_high = wilson_interval(stage2_successes, stage2_forwarded)

            stage_rows.append({
                "true_class": true_class,
                "N": int(sample_length),
                "n": stage1_total,
                "stage1_successes": stage1_successes,
                "stage1_rate": format_percent(stage1_successes / stage1_total),
                "stage1_95_ci": f"[{100.0 * stage1_low:.1f}%, {100.0 * stage1_high:.1f}%]",
                "stage2_successes": stage2_successes if stage2_forwarded else "n/a",
                "stage2_forwarded": stage2_forwarded if stage2_forwarded else "n/a",
                "stage2_rate": format_percent(stage2_successes / stage2_forwarded) if stage2_forwarded else "n/a",
                "stage2_95_ci": f"[{100.0 * stage2_low:.1f}%, {100.0 * stage2_high:.1f}%]" if stage2_forwarded else "n/a",
            })

    stage_metrics_frame = pd.DataFrame(stage_rows)
    print_table("Stage 1 and Stage 2 rates", stage_metrics_frame)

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

    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    sections = [
        f"# {simulation_version} Process-Screening Simulation Results\n\n",
        headline,
        f"- Generated: {generated}\n\n",
        "## Confusion matrix\n\n",
        dataframe_to_markdown(confusion),
    ]

    sections.extend([
        "\n\n## Precision and recall by route class\n\n",
        dataframe_to_markdown(class_metrics_frame),
        "\n\n## Stage 1 and Stage 2 rates\n\n",
        dataframe_to_markdown(stage_metrics_frame),
        "\n\n## Route counts by signal subtype and sample length\n\n",
        dataframe_to_markdown(route_groups),
    ])

    if not noise_summary.empty:
        sections.extend([
            "\n\n## Diffuse-noise detection detail\n\n",
            dataframe_to_markdown(noise_summary),
        ])

    markdown_path = args.markdown_output
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.write_text("".join(sections).rstrip() + "\n", encoding="utf-8")
    print(f"\nMarkdown report written to: {markdown_path}")


if __name__ == "__main__":
    main()
