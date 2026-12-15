"""Run the 5.0.0 process-assessment grounding simulation."""

from __future__ import annotations

import argparse
import gc
import hashlib
import importlib.metadata
import json
import math
import platform
import subprocess
import warnings
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from tseda.decomposition.process_diagnostics import _PROCESS_CACHE
from tseda.notebook_api import NotebookThreeStepAPI


SAMPLE_LENGTHS = (60, 150, 400)
SNR_LEVELS = (2.0, 5.0, 10.0)
MASTER_SEED = 20261126
PROJECT_ROOT = Path(__file__).resolve().parents[1]

warnings.filterwarnings(
    "ignore",
    message=r"adfuller currently returns a plain tuple.*",
    category=FutureWarning,
    module=r"tseda\.decomposition\.process_diagnostics",
)


@dataclass(frozen=True, slots=True)
class Case:
    case_id: int
    true_class: str
    subtype: str
    sample_length: int
    snr: float | None
    noise_parameter: float | None
    replication: int
    seed: int


def build_cases(runs_per_cell: int) -> list[Case]:
    cases: list[Case] = []

    diffuse_noise_specs = (
        ("white_noise", None),
        ("finite_memory_ar1", 0.1),
        ("finite_memory_ar1", 0.2),
        ("finite_memory_ar1", 0.3),
        ("finite_memory_ma1", 0.1),
        ("finite_memory_ma1", 0.2),
        ("finite_memory_ma1", 0.3),
    )

    for sample_length in SAMPLE_LENGTHS:
        for subtype, noise_parameter in diffuse_noise_specs:
            for replication in range(runs_per_cell):
                cases.append(Case(
                    case_id=len(cases),
                    true_class="noise",
                    subtype=subtype,
                    sample_length=sample_length,
                    snr=None,
                    noise_parameter=noise_parameter,
                    replication=replication,
                    seed=MASTER_SEED + len(cases),
                ))

        for subtype in ("ar1", "random_walk", "random_walk_drift"):
            for replication in range(runs_per_cell):
                cases.append(Case(
                    case_id=len(cases),
                    true_class="persistence",
                    subtype=subtype,
                    sample_length=sample_length,
                    snr=None,
                    noise_parameter=None,
                    replication=replication,
                    seed=MASTER_SEED + len(cases),
                ))

    for subtype in ("trend_only", "trend_seasonality", "variance_shift"):
        for sample_length in SAMPLE_LENGTHS:
            for snr in SNR_LEVELS:
                for replication in range(runs_per_cell):
                    cases.append(Case(
                        case_id=len(cases),
                        true_class="structure",
                        subtype=subtype,
                        sample_length=sample_length,
                        snr=snr,
                        noise_parameter=None,
                        replication=replication,
                        seed=MASTER_SEED + len(cases),
                    ))

    return cases


def simulate(case: Case) -> pd.Series:
    rng = np.random.default_rng(case.seed)
    n = case.sample_length
    time = np.arange(n, dtype=float)

    if case.subtype == "white_noise":
        values = rng.standard_normal(n)
    elif case.subtype == "finite_memory_ar1":
        assert case.noise_parameter is not None
        innovations = rng.standard_normal(n)
        values = np.empty(n, dtype=float)
        values[0] = innovations[0] / math.sqrt(1.0 - case.noise_parameter**2)
        for index in range(1, n):
            values[index] = (
                case.noise_parameter * values[index - 1] + innovations[index]
            )
    elif case.subtype == "finite_memory_ma1":
        assert case.noise_parameter is not None
        innovations = rng.standard_normal(n + 1)
        values = innovations[1:] + case.noise_parameter * innovations[:-1]
    elif case.subtype == "ar1":
        innovations = rng.standard_normal(n)
        values = np.empty(n, dtype=float)
        values[0] = innovations[0] / math.sqrt(1.0 - 0.8**2)
        for index in range(1, n):
            values[index] = 0.8 * values[index - 1] + innovations[index]
    elif case.subtype in {"random_walk", "random_walk_drift"}:
        drift = 0.1 if case.subtype == "random_walk_drift" else 0.0
        values = np.cumsum(drift + rng.standard_normal(n))
    else:
        logistic = 2.0 / (1.0 + np.exp(-np.linspace(-3.0, 3.0, n)))
        seasonality = np.zeros(n)
        if case.subtype in {"trend_seasonality", "variance_shift"}:
            seasonality = 3.0 * np.sin(2.0 * np.pi * time / 7.0)

        signal = logistic + seasonality
        assert case.snr is not None
        noise_sd = float(np.std(signal)) / math.sqrt(case.snr)
        if case.subtype == "variance_shift":
            change_point = n // 2
            noise_scale = np.where(time < change_point, 0.5, 2.0)
            noise = rng.standard_normal(n) * noise_sd * noise_scale
        else:
            noise = rng.standard_normal(n) * noise_sd
        values = signal + noise

    return pd.Series(
        values,
        index=pd.date_range("2020-01-01", periods=n, freq="D"),
    )


def wilson_interval(successes: int, total: int, confidence: float = 1.96) -> tuple[float, float]:
    if total == 0:
        return (math.nan, math.nan)
    proportion = successes / total
    denominator = 1.0 + confidence**2 / total
    center = (proportion + confidence**2 / (2.0 * total)) / denominator
    radius = confidence * math.sqrt(
        proportion * (1.0 - proportion) / total
        + confidence**2 / (4.0 * total**2)
    ) / denominator
    return (max(0.0, center - radius), min(1.0, center + radius))


def run_case(case: Case) -> dict[str, object]:
    series = simulate(case)
    api = NotebookThreeStepAPI(series)
    process = api._ensure_ssa().get_process_analysis(scope="full_series")
    payload = process.to_dict()
    classification = payload["process_classification"]

    stage_one = str(classification.get("stage_one", "invalid"))
    stage_two = str(classification.get("stage_two", "invalid"))
    route = str(classification.get("label", "unidentified"))
    evidence = payload["evidence"]

    detected_trend = False
    detected_seasonality = False
    verified_period = False
    decomposition_status = payload["decomposition_suitability"]["status"]

    try:
        if decomposition_status == "suitable":
            auto_tune = api.suggest_grouping_with_window_autotune()
            grouping = api.get_grouping()
            detected_trend = bool(grouping.get("Trend"))
            detected_seasonality = bool(grouping.get("Seasonality"))
        verified_period = bool(payload["periodic_components"])
    except (AttributeError, TypeError, ValueError):
        auto_tune = None

    return {
        "case_id": case.case_id,
        "true_class": case.true_class,
        "subtype": case.subtype,
        "sample_length": case.sample_length,
        "snr": case.snr,
        "noise_parameter": case.noise_parameter,
        "replication": case.replication,
        "seed": case.seed,
        "stage_one": stage_one,
        "stage_one_organized": stage_one == "organized",
        "stage_two": stage_two,
        "stage_two_persistence_affirmative": stage_two == "persistence",
        "final_process_route": route,
        "unidentified": route == "unidentified",
        "decomposition_status": decomposition_status,
        "detected_trend": detected_trend,
        "detected_seasonality": detected_seasonality,
        "verified_period": verified_period,
        "confidence": float(classification.get("confidence", 0.0)),
        "level_top_one_ratio": evidence.get("level_top_one_ratio"),
        "top_k_ratio": evidence.get("top_k_ratio"),
        "level_decay_r_squared": evidence.get("level_decay_r_squared"),
        "adf_level_pvalue": evidence.get("adf_level_pvalue"),
        "adf_trend_pvalue": evidence.get("adf_trend_pvalue"),
        "adf_difference_pvalue": evidence.get("adf_difference_pvalue"),
        "kpss_level_pvalue": evidence.get("kpss_level_pvalue"),
        "lag_one_autocorrelation": evidence.get("lag_one_autocorrelation"),
    }


def rate_row(frame: pd.DataFrame, label: str, successes: pd.Series, total: pd.Series) -> dict[str, object]:
    success_count = int(successes.sum())
    total_count = int(total.sum())
    lower, upper = wilson_interval(success_count, total_count)
    return {
        "metric": label,
        "successes": success_count,
        "denominator": total_count,
        "estimate": success_count / total_count if total_count else math.nan,
        "wilson_lower": lower,
        "wilson_upper": upper,
    }


def dataframe_to_markdown(frame: pd.DataFrame) -> str:
    def render(value: object) -> str:
        if pd.isna(value):
            return "n/a"
        if isinstance(value, float):
            return f"{value:.3f}" if math.isfinite(value) else "n/a"
        return str(value)

    columns = [str(column) for column in frame.columns]
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    rows = [
        "| " + " | ".join(render(value) for value in row) + " |"
        for row in frame.itertuples(index=False, name=None)
    ]
    return "\n".join([header, separator, *rows])


def write_summary(raw: pd.DataFrame, output_dir: Path, runs_per_cell: int) -> None:
    confusion = pd.crosstab(
        raw["true_class"],
        raw["final_process_route"],
        dropna=False,
    ).rename_axis(index="true_class", columns="final_route").reset_index()

    rows: list[dict[str, object]] = []

    structure = raw[raw["true_class"] == "structure"]
    if not structure.empty:
        stage1_success = structure["stage_one_organized"]
        rows.append(rate_row(raw, "structure_stage1_retention", stage1_success, pd.Series(True, index=stage1_success.index)))
        forwarded = structure[structure["stage_one_organized"]]
        if not forwarded.empty:
            rows.append(rate_row(
                raw,
                "structure_stage2_conditional_power",
                forwarded["final_process_route"] == "structure",
                pd.Series(True, index=forwarded.index),
            ))
        rows.append(rate_row(raw, "structure_end_to_end_power", structure["final_process_route"] == "structure", pd.Series(True, index=structure.index)))

    persistence = raw[raw["true_class"] == "persistence"]
    if not persistence.empty:
        stage1_success = persistence["stage_one_organized"]
        rows.append(rate_row(raw, "persistence_stage1_retention", stage1_success, pd.Series(True, index=persistence.index)))
        forwarded = persistence[persistence["stage_one_organized"]]
        if not forwarded.empty:
            rows.append(rate_row(raw, "persistence_stage2_conditional_power", forwarded["final_process_route"] == "persistence", pd.Series(True, index=forwarded.index)))
        rows.append(rate_row(raw, "persistence_end_to_end_power", persistence["final_process_route"] == "persistence", pd.Series(True, index=persistence.index)))

    noise = raw[raw["true_class"] == "noise"]
    if not noise.empty:
        rows.append(rate_row(raw, "noise_detection", noise["final_process_route"] == "noise", pd.Series(True, index=noise.index)))

    for true_class in ("noise", "persistence", "structure"):
        subset = raw[raw["true_class"] == true_class]
        if subset.empty:
            continue
        for incorrect_route in ("structure", "persistence", "noise"):
            rows.append(rate_row(
                raw,
                f"{true_class}_to_{incorrect_route}",
                subset["final_process_route"] == incorrect_route,
                pd.Series(True, index=subset.index),
            ))

    for subtype in sorted(raw["subtype"].unique()):
        subset = raw[raw["subtype"] == subtype]
        rows.append(rate_row(raw, f"subtype_{subtype}_structure", subset["final_process_route"] == "structure", pd.Series(True, index=subset.index)))

    rates = pd.DataFrame(rows)
    rates.to_csv(output_dir / "process_screening_rates.csv", index=False)
    confusion.to_csv(output_dir / "process_screening_confusion.csv", index=False)

    lines = [
        "# 5.0.0 Process-Screening Simulation Results",
        "",
        f"Runs per cell: {runs_per_cell}.",
        "",
        "## Confusion matrix",
        "",
        dataframe_to_markdown(confusion),
        "",
        "## Power and false-route rates",
        "",
        dataframe_to_markdown(rates),
        "",
        "Confidence intervals use the Wilson 95% interval. The 10-run/cell iteration is exploratory, not calibrated.",
        "",
    ]
    (output_dir / "process_screening_summary.md").write_text("\n".join(lines), encoding="utf-8")


def provenance(output_dir: Path, args: argparse.Namespace) -> None:
    try:
        distribution = importlib.metadata.version("tseda")
    except importlib.metadata.PackageNotFoundError:
        distribution = "unknown"
    try:
        upstream = subprocess.run(
            ["git", "-C", str(PROJECT_ROOT / "software" / "tseda"), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        upstream = "unknown"

    output_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "tseda_distribution": distribution,
        "tseda_module": getattr(__import__("tseda"), "__version__", "unknown"),
        "embedded_checkout_commit": upstream,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "runs_per_cell": args.runs_per_cell,
        "master_seed": MASTER_SEED,
        "sample_lengths": list(SAMPLE_LENGTHS),
        "snr_levels": list(SNR_LEVELS),
        "edge_periodic_cases": "excluded",
        "command": __import__("sys").argv,
    }
    (output_dir / "environment.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs-per-cell", type=int, default=10)
    parser.add_argument("--batch-size", type=int, default=50)
    parser.add_argument("--restart", action="store_true")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "results" / "process-screening-5.0.0-diffuse-noise-runs10",
    )
    args = parser.parse_args()

    if args.runs_per_cell < 1:
        raise SystemExit("--runs-per-cell must be at least 1")
    if args.batch_size < 1:
        raise SystemExit("--batch-size must be at least 1")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    provenance(args.output_dir, args)
    checkpoint = args.output_dir / "process_screening_raw.csv"
    if args.restart:
        checkpoint.unlink(missing_ok=True)

    cases = build_cases(args.runs_per_cell)
    completed = set()
    if checkpoint.exists():
        existing = pd.read_csv(checkpoint)
        completed = set(existing["case_id"].astype(int).tolist())

    pending = [case for case in cases if case.case_id not in completed]
    pending = pending[:args.batch_size]
    print(f"Starting {len(pending)} of {len(cases)} 5.0.0 simulation series.", flush=True)

    if completed:
        existing_percent = len(completed) * 100 // len(cases)
        existing_milestone = existing_percent - existing_percent % 10
        if existing_milestone > 0:
            print(
                f"Progress: {existing_milestone}% "
                f"({len(completed)}/{len(cases)} series checkpointed).",
                flush=True,
            )

    next_milestone = max(10, ((len(completed) * 100 // len(cases) // 10) + 1) * 10)

    for case in pending:
        row = run_case(case)
        pd.DataFrame([row]).to_csv(checkpoint, mode="a", header=not checkpoint.exists(), index=False)
        completed.add(case.case_id)
        _PROCESS_CACHE.clear()
        gc.collect()

        completed_count = len(completed)
        percent_complete = 100.0 * completed_count / len(cases)
        while percent_complete >= next_milestone and next_milestone <= 100:
            print(
                f"Progress: {next_milestone}% "
                f"({completed_count}/{len(cases)} series checkpointed).",
                flush=True,
            )
            next_milestone += 10

    if checkpoint.exists():
        raw = pd.read_csv(checkpoint)
    else:
        raw = pd.DataFrame()

    if len(raw) == len(cases) and set(raw["case_id"]) == {case.case_id for case in cases}:
        write_summary(raw, args.output_dir, args.runs_per_cell)
        print(
            f"Progress: 100% ({len(cases)}/{len(cases)} series checkpointed).",
            flush=True,
        )
        print(f"Completed {len(cases)} 5.0.0 simulation series.", flush=True)
    else:
        print(f"Checkpoint saved with {len(raw)}/{len(cases)} series. Rerun the same command to continue.")


if __name__ == "__main__":
    main()
