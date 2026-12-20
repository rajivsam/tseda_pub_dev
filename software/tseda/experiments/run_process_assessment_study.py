"""Run the full-series process-routing calibration simulation."""

from __future__ import annotations

import argparse
import gc
import importlib.metadata
import json
import math
import platform
import subprocess
import shutil
import warnings
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from tseda.config.config_loader import ConfigurationManager
from tseda.decomposition.process_diagnostics import _PROCESS_CACHE
from tseda.notebook_api import NotebookThreeStepAPI


SAMPLE_LENGTHS = (60, 150, 400, 1000, 2000)
SNR_LEVELS = (2.0, 5.0, 10.0)
PILOT_SEED = 20261126
VALIDATION_SEED = 20261217
PACKAGE_ROOT = Path(__file__).resolve().parents[1]
PUBLICATION_ROOT = PACKAGE_ROOT.parent.parent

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
    mixed_truth: str | None
    sample_length: int
    snr: float | None
    noise_parameter: float | None
    replication: int
    seed: int
    seed_stream: str


def build_cases(
    runs_per_cell: int = 200,
    *,
    replications: int | None = None,
    sample_lengths: tuple[int, ...] = SAMPLE_LENGTHS,
    snr_levels: tuple[float, ...] = SNR_LEVELS,
    seed_stream: str = "validation_seed_stream",
) -> list[Case]:
    if replications is not None:
        runs_per_cell = replications
    cases: list[Case] = []

    def add_case(true_class: str, subtype: str, sample_length: int, snr: float | None,
                 noise_parameter: float | None, mixed_truth: str | None = None) -> None:
        replication = sum(1 for item in cases if item.subtype == subtype
                          and item.sample_length == sample_length
                          and item.snr == snr
                          and item.noise_parameter == noise_parameter)
        seed_base = PILOT_SEED if seed_stream == "pilot_seed_stream" else VALIDATION_SEED
        cases.append(Case(
            case_id=len(cases),
            true_class=true_class,
            subtype=subtype,
            mixed_truth=mixed_truth,
            sample_length=sample_length,
            snr=snr,
            noise_parameter=noise_parameter,
            replication=replication,
            seed=seed_base + len(cases),
            seed_stream=seed_stream,
        ))

    for sample_length in sample_lengths:
        for _ in range(runs_per_cell):
            add_case("noise", "white_noise", sample_length, None, None)

        ar_noise_parameters = (-0.6, -0.3, 0.1, 0.2, 0.3, 0.5, 0.6, 0.8, 0.9, 0.95)
        ma_noise_parameters = (-0.6, -0.3, 0.1, 0.2, 0.3, 0.5, 0.6, 0.8)
        for noise_parameter in ar_noise_parameters:
            for _ in range(runs_per_cell):
                add_case("noise", "finite_memory_ar1", sample_length, None, noise_parameter)
        for noise_parameter in ma_noise_parameters:
            for _ in range(runs_per_cell):
                add_case("noise", "finite_memory_ma1", sample_length, None, noise_parameter)

        for persistence_parameter in (0.3, 0.5, 0.6, 0.8, 0.9, 0.95):
            for _ in range(runs_per_cell):
                add_case("persistence", "ar1", sample_length, None, persistence_parameter)
        for subtype in ("random_walk", "random_walk_drift"):
            for _ in range(runs_per_cell):
                add_case("persistence", subtype, sample_length, None, None)

    structured_subtypes = ("trend_only", "trend_seasonality")
    for subtype in structured_subtypes:
        for sample_length in sample_lengths:
            for snr in snr_levels:
                for _ in range(runs_per_cell):
                    add_case("structure", subtype, sample_length, snr, None)

    mixed_subtypes = (
        ("trend_ar1", "trend_with_ar1_errors"),
        ("trend_seasonality_ar1", "trend_seasonality_with_ar1_errors"),
        ("seasonality_ar1", "seasonality_with_ar1_errors"),
    )
    for subtype, mixed_truth in mixed_subtypes:
        for sample_length in sample_lengths:
            for snr in snr_levels:
                for mixed_phi in (0.3, 0.8):
                    for _ in range(runs_per_cell):
                        add_case("structure", subtype, sample_length, snr, mixed_phi, mixed_truth)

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
        phi = case.noise_parameter
        if abs(phi) >= 1.0:
            raise ValueError("finite-memory AR parameter must have absolute value below 1")
        values = np.empty(n, dtype=float)
        values[0] = innovations[0] / math.sqrt(1.0 - phi**2)
        for index in range(1, n):
            values[index] = phi * values[index - 1] + innovations[index]
    elif case.subtype == "finite_memory_ma1":
        assert case.noise_parameter is not None
        innovations = rng.standard_normal(n + 1)
        values = innovations[1:] + case.noise_parameter * innovations[:-1]
    elif case.subtype == "ar1":
        assert case.noise_parameter is not None
        phi = case.noise_parameter
        innovations = rng.standard_normal(n)
        values = np.empty(n, dtype=float)
        values[0] = innovations[0] / math.sqrt(1.0 - phi**2)
        for index in range(1, n):
            values[index] = phi * values[index - 1] + innovations[index]
    elif case.subtype in {"random_walk", "random_walk_drift"}:
        drift = 0.1 if case.subtype == "random_walk_drift" else 0.0
        values = np.cumsum(drift + rng.standard_normal(n))
    else:
        logistic = 2.0 / (1.0 + np.exp(-np.linspace(-3.0, 3.0, n)))
        seasonality = np.zeros(n)
        if case.subtype in {"trend_seasonality", "trend_seasonality_ar1", "seasonality_ar1"}:
            seasonality = 3.0 * np.sin(2.0 * np.pi * time / 7.0)

        trend = logistic if case.subtype in {"trend_only", "trend_ar1", "trend_seasonality", "trend_seasonality_ar1"} else np.zeros(n)
        signal = trend + seasonality
        assert case.snr is not None
        noise_sd = float(np.std(signal)) / math.sqrt(case.snr)

        if case.subtype in {"trend_ar1", "trend_seasonality_ar1", "seasonality_ar1"}:
            phi = case.noise_parameter
            assert phi is not None
            innovations = rng.standard_normal(n)
            errors = np.empty(n, dtype=float)
            errors[0] = innovations[0] / math.sqrt(1.0 - phi**2)
            for index in range(1, n):
                errors[index] = phi * errors[index - 1] + innovations[index]
            values = signal + noise_sd * errors
        else:
            values = signal + rng.standard_normal(n) * noise_sd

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


def expected_decision_state(case: Case, decomposition_status: str) -> str:
    if case.true_class in {"noise", "persistence"}:
        return "stop"
    if case.true_class == "structure":
        return "proceed" if decomposition_status == "suitable" else "qualify"
    return "unidentified"


def run_case(case: Case) -> dict[str, object]:
    series = simulate(case)
    api = NotebookThreeStepAPI(series)
    ssa = api._ensure_ssa()
    process = ssa.get_process_analysis(scope="full_series")
    payload = process.to_dict()
    classification = payload["process_classification"]

    stage_one = str(classification.get("stage_one", "invalid"))
    stage_two = str(classification.get("stage_two", "invalid"))
    route = str(classification.get("label", "unidentified"))
    evidence = payload["evidence"]
    decomposition_status = payload["decomposition_suitability"]["status"]

    selected_window = int(api.get_window())
    eigenvalues = np.asarray(getattr(ssa, "_eigenvalues", []), dtype=float)
    eigenvalue_total = float(np.sum(eigenvalues))
    rho_l = (
        float(eigenvalues[-1]) / eigenvalue_total
        if eigenvalues.size and eigenvalue_total > 0.0
        else None
    )

    stage1_diffuse_threshold = float(ConfigurationManager.get(
        "process_classification.diffuse_noise.max_top_one_ratio", 0.30
    ))
    stage1_organized_threshold = float(ConfigurationManager.get(
        "suitability_check.min_explained_variance", 0.40
    ))
    window_refinement_threshold = float(ConfigurationManager.get(
        "window_refinement.min_tail_spread", 0.10
    ))

    expected_decision = expected_decision_state(case, decomposition_status)
    observed_decision = (
        "stop" if route in {"noise", "persistence"}
        else "qualify" if route == "unidentified"
        else "proceed" if decomposition_status == "suitable"
        else "qualify"
    )

    return {
        "case_id": case.case_id,
        "analysis_scope": "full_series",
        "true_class": case.true_class,
        "subtype": case.subtype,
        "mixed_truth": case.mixed_truth,
        "sample_length": case.sample_length,
        "snr": case.snr,
        "noise_parameter": case.noise_parameter,
        "replication": case.replication,
        "seed": case.seed,
        "seed_stream": case.seed_stream,
        "stage_one": stage_one,
        "stage_one_organized": stage_one == "organized",
        "stage_two": stage_two,
        "stage_two_persistence_affirmative": stage_two == "persistence",
        "final_process_route": route,
        "unidentified": route == "unidentified",
        "decomposition_status": decomposition_status,
        "expected_decision_state": expected_decision,
        "decision_state": observed_decision,
        "decision_correct": observed_decision == expected_decision,
        "selected_window": selected_window,
        "window_candidates": json.dumps(getattr(api, "_window_history", [selected_window])),
        "rho_l": rho_l,
        "window_refinement_threshold": window_refinement_threshold,
        "diffuse_statistic": evidence.get("level_top_one_ratio"),
        "stage1_diffuse_threshold": stage1_diffuse_threshold,
        "stage1_organized_threshold": stage1_organized_threshold,
        "confidence": float(classification.get("confidence", 0.0)),
        "level_top_one_ratio": evidence.get("level_top_one_ratio"),
        "top_k_ratio": evidence.get("top_k_ratio"),
        "level_decay_r_squared": evidence.get("level_decay_r_squared"),
        "leading_eof_smoothness": evidence.get("leading_eof_smoothness"),
        "differenced_top_k_ratio": evidence.get("differenced_top_k_ratio"),
        "adf_level_pvalue": evidence.get("adf_level_pvalue"),
        "adf_trend_pvalue": evidence.get("adf_trend_pvalue"),
        "adf_difference_pvalue": evidence.get("adf_difference_pvalue"),
        "kpss_level_pvalue": evidence.get("kpss_level_pvalue"),
        "lag_one_autocorrelation": evidence.get("lag_one_autocorrelation"),
        "evidence_notes": json.dumps(evidence.get("notes", [])),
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
    route_order = ["noise", "persistence", "structure", "unidentified"]
    confusion = pd.crosstab(
        raw["true_class"], raw["final_process_route"], dropna=False,
    ).reindex(index=["noise", "persistence", "structure"])
    for route in route_order:
        if route not in confusion.columns:
            confusion[route] = 0
    confusion = confusion[[route for route in route_order if route in confusion.columns]]
    confusion["total"] = confusion.sum(axis=1)
    confusion.insert(0, "true_class", confusion.index)
    confusion = confusion.reset_index(drop=True)

    metrics = []
    for true_class in ("noise", "persistence", "structure"):
        tp = int(((raw["true_class"] == true_class) & (raw["final_process_route"] == true_class)).sum())
        fp = int(((raw["true_class"] != true_class) & (raw["final_process_route"] == true_class)).sum())
        fn = int(((raw["true_class"] == true_class) & (raw["final_process_route"] != true_class)).sum())
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2.0 * precision * recall / (precision + recall) if precision + recall else 0.0
        metrics.append({"class": true_class, "precision": precision, "recall": recall,
                        "f1": f1, "tp": tp, "fp": fp, "fn": fn})

    metrics_frame = pd.DataFrame(metrics)

    stratum_rows = []
    group_columns = ["true_class", "subtype", "sample_length"]
    if "snr" in raw:
        group_columns.append("snr")
    for keys, group in raw.groupby(group_columns, dropna=False):
        key_map = dict(zip(group_columns, keys if isinstance(keys, tuple) else (keys,)))
        total = len(group)
        route_counts = group["final_process_route"].value_counts()
        row = dict(key_map)
        row["n"] = total
        for route in route_order:
            successes = int(route_counts.get(route, 0))
            low, high = wilson_interval(successes, total)
            row[f"{route}_count"] = successes
            row[f"{route}_rate"] = successes / total if total else math.nan
            row[f"{route}_wilson_lower"] = low
            row[f"{route}_wilson_upper"] = high
        stratum_rows.append(row)
    stratum_frame = pd.DataFrame(stratum_rows).sort_values(
        ["true_class", "subtype", "sample_length"] + (["snr"] if "snr" in raw else []),
        na_position="last",
    )

    decision_frame = (
        raw.groupby(["true_class", "subtype", "sample_length", "decision_state"], dropna=False)
        .size().unstack(fill_value=0).reset_index()
        if "decision_state" in raw
        else pd.DataFrame()
    )

    false_route_rows = []
    for (true_class, subtype), group in raw.groupby(["true_class", "subtype"], dropna=False):
        total = len(group)
        for route in ("noise", "persistence", "structure", "unidentified"):
            successes = int((group["final_process_route"] == route).sum())
            low, high = wilson_interval(successes, total)
            false_route_rows.append({
                "true_class": true_class,
                "subtype": subtype,
                "route": route,
                "count": successes,
                "n": total,
                "rate": successes / total if total else math.nan,
                "wilson_lower": low,
                "wilson_upper": high,
            })
    false_route_frame = pd.DataFrame(false_route_rows)

    stage_rows = []
    for true_class in ("noise", "persistence", "structure"):
        for sample_length in sorted(raw["sample_length"].dropna().unique()):
            subset = raw[(raw["true_class"] == true_class) & (raw["sample_length"] == sample_length)]
            if subset.empty:
                continue
            stage1_successes = int(subset["stage_one_organized"].sum()) if true_class != "noise" else int((subset["stage_one"] == "noise").sum())
            stage1_total = len(subset)
            stage1_low, stage1_high = wilson_interval(stage1_successes, stage1_total)
            stage_rows.append({
                "true_class": true_class,
                "N": int(sample_length),
                "n": stage1_total,
                "stage1_successes": stage1_successes,
                "stage1_rate": stage1_successes / stage1_total,
                "stage1_wilson_lower": stage1_low,
                "stage1_wilson_upper": stage1_high,
            })
    stage_frame = pd.DataFrame(stage_rows)

    metrics_frame.to_csv(output_dir / "process_screening_rates.csv", index=False)
    confusion.to_csv(output_dir / "process_screening_confusion.csv", index=False)
    stratum_frame.to_csv(output_dir / "process_screening_stratum_rates.csv", index=False)
    false_route_frame.to_csv(output_dir / "process_screening_false_routes.csv", index=False)
    decision_frame.to_csv(output_dir / "process_screening_decisions.csv", index=False)
    stage_frame.to_csv(output_dir / "process_screening_stage_rates.csv", index=False)

    lines = [
        "# Process-Screening Simulation Results",
        "",
        f"Runs per cell: {runs_per_cell}.",
        "Analysis scope: full series.",
        "",
        "## Confusion matrix", "", dataframe_to_markdown(confusion), "",
        "## Precision and recall by route class", "", dataframe_to_markdown(metrics_frame), "",
        "## Wilson stratum route rates", "", dataframe_to_markdown(stratum_frame), "",
        "## False-route rates", "", dataframe_to_markdown(false_route_frame), "",
        "## Decision-state counts", "", dataframe_to_markdown(decision_frame), "",
        "## Stage 1 and Stage 2 stratum rates", "", dataframe_to_markdown(stage_frame), "",
    ]
    (output_dir / "process_screening_summary.md").write_text("\n".join(lines), encoding="utf-8")


def provenance(output_dir: Path, args: argparse.Namespace) -> None:
    try:
        distribution = importlib.metadata.version("tseda")
    except importlib.metadata.PackageNotFoundError:
        distribution = "unknown"
    try:
        upstream = subprocess.run(
            ["git", "-C", str(PACKAGE_ROOT), "rev-parse", "HEAD"],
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
        "seed_stream": getattr(args, "seed_stream", "validation_seed_stream"),
        "pilot_seed": PILOT_SEED,
        "validation_seed": VALIDATION_SEED,
        "sample_lengths": list(SAMPLE_LENGTHS),
        "snr_levels": list(SNR_LEVELS),
        "analysis_scope": "full_series",
        "edge_periodic_cases": "excluded",
        "change_point_cases": "excluded",
        "command": __import__("sys").argv,
    }
    (output_dir / "environment.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs-per-cell", type=int, default=100, help="Independent replications per frozen generator cell")
    parser.add_argument("--batch-size", type=int, default=50)
    parser.add_argument("--resume", action="store_true", help="Preserve an existing checkpoint for shell-batch continuation")
    parser.add_argument("--seed-stream", choices=("pilot_seed_stream", "calibration_seed_stream", "validation_seed_stream"), default="validation_seed_stream")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PUBLICATION_ROOT / "results" / "process-screening-validation",
    )
    args = parser.parse_args()

    if args.runs_per_cell < 1:
        raise SystemExit("--runs-per-cell must be at least 1")
    if args.batch_size < 1:
        raise SystemExit("--batch-size must be at least 1")

    if not args.resume:
        shutil.rmtree(args.output_dir, ignore_errors=True)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    provenance(args.output_dir, args)
    checkpoint = args.output_dir / "process_screening_raw.csv"

    cases = build_cases(args.runs_per_cell, seed_stream=args.seed_stream)
    completed = set()
    if checkpoint.exists():
        existing = pd.read_csv(checkpoint)
        completed = set(existing["case_id"].astype(int).tolist())

    pending = [case for case in cases if case.case_id not in completed]
    pending = pending[:args.batch_size]
    print(f"Starting {len(pending)} of {len(cases)} process-screening series.", flush=True)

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
        print(f"Completed {len(cases)} process-screening series.", flush=True)
    else:
        print(f"Checkpoint saved with {len(raw)}/{len(cases)} series. Rerun the same command to continue.")


if __name__ == "__main__":
    main()
