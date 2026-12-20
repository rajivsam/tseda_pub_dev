#!/usr/bin/env python3
"""Run one-at-a-time sensitivity analysis for the tseda heuristic thresholds."""

from __future__ import annotations

import argparse
import copy
from concurrent.futures import ProcessPoolExecutor, as_completed
import gc
import math
import platform
import shutil
import sys
import time
from pathlib import Path
from typing import Iterator

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
PACKAGE_SRC = ROOT / "software" / "tseda" / "src"
if str(PACKAGE_SRC) not in sys.path:
    sys.path.insert(0, str(PACKAGE_SRC))

from tseda.config.config_loader import ConfigurationManager
from tseda.decomposition.process_diagnostics import _PROCESS_CACHE
from tseda.notebook_api import NotebookThreeStepAPI, load_series_from_csv

SEED_ORIGIN = 20261210
SNR = 5.0
SAMPLE_LENGTH = 150

PARAMETER_SWEEPS = {
    "r5_diffuse_noise": (0.30, 0.40, 0.50),
    "tau_window_refinement": (0.05, 0.10, 0.15),
    "h_active_lookback": (15.0, 30.0, 60.0),
    "delta_eigen_pair": (0.15, 0.22, 0.30),
}
DEFAULTS = {
    "r5_diffuse_noise": 0.40,
    "tau_window_refinement": 0.10,
    "h_active_lookback": 30.0,
    "delta_eigen_pair": 0.22,
}

EXPECTED_REAL_WORLD_PERIODS = {
    "monthly_car_sales": 12.0,
    "uci_air_quality_hourly_co": 24.0,
    "ticket_resolution_hourly_nyc311": 24.0,
    "hyndman_arrivals_quarterly_japan": 4.0,
    "hyndman_hyndsight_daily_pageviews": 7.0,
    "hyndman_sunspot_monthly_area": 132.0,
}
PERIODIC_REAL_WORLD_DATASETS = set(EXPECTED_REAL_WORLD_PERIODS)

BENCHMARKS = (
    ("coffee_prices", "coffee_prices.csv", 0, 1),
    ("trimmed_biomass", "trimmed_biomass - generated_biomass_MW_series.csv", 0, 1),
    ("monthly_car_sales", "monthly-car-sales.csv", 0, 1),
    ("uci_air_quality_hourly_co", "uci_air_quality_hourly_co.csv", 0, 1),
    ("ticket_resolution_hourly_nyc311", "ticket_resolution_hourly_nyc311.csv", 0, 1),
    ("hyndman_arrivals_quarterly_japan", "hyndman_arrivals_quarterly_japan.csv", 0, 1),
    ("hyndman_goog_daily_close", "hyndman_goog_daily_close.csv", 0, 1),
    ("hyndman_hyndsight_daily_pageviews", "hyndman_hyndsight_daily_pageviews.csv", 0, 1),
    ("hyndman_sunspot_monthly_area", "hyndman_sunspot_monthly_area.csv", 0, 1),
    ("hyndman_usconsumption_quarterly_consumption", "hyndman_usconsumption_quarterly_consumption.csv", 0, 1),
)


def apply_perturbation(parameter: str | None, value: float | None) -> None:
    config = ConfigurationManager._config
    if parameter is None:
        return
    if parameter == "r5_diffuse_noise":
        config["suitability_check"]["min_explained_variance"] = float(value)
    elif parameter == "tau_window_refinement":
        config["window_refinement"]["min_tail_spread"] = float(value)
    elif parameter == "h_active_lookback":
        config["segmentation"]["final_segment_half_life"] = float(value)
    elif parameter == "delta_eigen_pair":
        config["process_periodicity"]["pair_similarity_tolerance"] = float(value)
        config["grouping_heuristic"]["pair_similarity_tolerance"] = float(value)


def run_configuration(parameter: str | None, value: float | None):
    reset_config()
    apply_perturbation(parameter, value)


def reset_config() -> None:
    ConfigurationManager._config = copy.deepcopy(DEFAULT_CONFIG)
    ConfigurationManager._loaded = True


def decision_from_status(status: str) -> str:
    return {"suitable": "proceed", "unsuitable": "stop", "indeterminate": "qualify"}.get(status, status)


def recovered_periods(analysis) -> list[float]:
    if hasattr(analysis, "periodic_components"):
        components = analysis.periodic_components
        periods = [float(item.period) for item in components if getattr(item, "period", None) is not None]
    else:
        components = analysis.get("periodic_components", [])
        periods = [float(item["period"]) for item in components if item.get("period") is not None]
    return sorted(set(round(period, 8) for period in periods))


def first_period(analysis) -> float:
    if hasattr(analysis, "periodic_components"):
        components = analysis.periodic_components
        periods = [float(item.period) for item in components if getattr(item, "period", None) is not None]
    else:
        components = analysis.get("periodic_components", [])
        periods = [float(item["period"]) for item in components if item.get("period") is not None]
    return min(periods) if periods else math.nan


def analyze_real_series(name: str, path: Path, timestamp_col: int, value_col: int) -> dict:
    series = load_series_from_csv(path, timestamp_col=timestamp_col, value_col=value_col)
    api = NotebookThreeStepAPI(series)
    ssa = api._ensure_ssa()
    full = ssa.get_process_analysis(
        scope="full_series",
        run_monte_carlo=False,
        verify_periodicity=True,
    )
    active = ssa.get_process_analysis(
        scope="active_regime",
        run_monte_carlo=False,
        verify_periodicity=True,
    )
    full_status = full.decomposition_suitability.status
    active_status = active.decomposition_suitability.status
    return {
        "dataset": name,
        "full_series_process_label": full.process_classification.label,
        "full_series_decision": decision_from_status(full_status),
        "full_series_recovered_period": first_period(full),
        "full_series_recovered_periods": ";".join(f"{period:g}" for period in recovered_periods(full)),
        "active_regime_process_label": active.process_classification.label,
        "active_regime_decision": decision_from_status(active_status),
        "active_regime_recovered_period": first_period(active),
        "active_regime_recovered_periods": ";".join(f"{period:g}" for period in recovered_periods(active)),
    }


def simulate(dgp: str, replication: int, seed: int) -> pd.Series:
    rng = np.random.default_rng(seed)
    n = SAMPLE_LENGTH
    time = np.arange(n, dtype=float)
    index = pd.date_range("2020-01-01", periods=n, freq="D")

    if dgp == "Stationary AR(1)":
        phi = 0.8
        errors = rng.standard_normal(n)
        values = np.empty(n)
        values[0] = errors[0] / math.sqrt(1.0 - phi**2)
        for index_position in range(1, n):
            values[index_position] = phi * values[index_position - 1] + errors[index_position]
        return pd.Series(values, index=index)

    trend = 2.0 / (1.0 + np.exp(-np.linspace(-3.0, 3.0, n)))
    base_seasonality = 3.0 * np.sin(2.0 * np.pi * time / 7.0)
    if dgp == "Trend plus stable seasonality":
        seasonality = base_seasonality
        change_point = None
    elif dgp == "Short terminal regime":
        terminal_start = int(round(0.65 * n))
        seasonality = np.where(time >= terminal_start, 3.0 * np.sin(2.0 * np.pi * time / 4.0), 0.0)
        change_point = None
    elif dgp == "Residual-variance shift":
        seasonality = base_seasonality
        change_point = n // 2
    else:
        raise ValueError(f"Unknown DGP: {dgp}")

    signal = trend + seasonality
    noise_sd = float(np.std(signal)) / math.sqrt(SNR)
    if change_point is None:
        noise = rng.standard_normal(n) * noise_sd
    else:
        noise_scale = np.where(time < change_point, 0.5, 2.0)
        noise = rng.standard_normal(n) * noise_sd * noise_scale
    return pd.Series(signal + noise, index=index)


SYNTHETIC_PERIOD_GROUND_TRUTH = {
    "Trend plus stable seasonality": 7.0,
    "Short terminal regime": 4.0,
    "Residual-variance shift": 7.0,
}


def analyze_synthetic(dgp: str, replication: int) -> dict:
    seed = SEED_ORIGIN + 100000 * 0 + replication
    dgp_offset = {
        "Stationary AR(1)": 0,
        "Trend plus stable seasonality": 1,
        "Short terminal regime": 2,
        "Residual-variance shift": 3,
    }[dgp]
    seed += dgp_offset * 10000
    series = simulate(dgp, replication, seed)
    api = NotebookThreeStepAPI(series)
    suitability = api.get_suitability_result()
    ssa = api._ensure_ssa()
    analysis = ssa.get_process_analysis(
        scope="full_series",
        run_monte_carlo=False,
        verify_periodicity=True,
    )
    period = first_period(analysis)
    status = analysis.decomposition_suitability.status

    change_point_hit = False
    if dgp == "Residual-variance shift":
        api.suggest_grouping_with_window_autotune()
        detected = tuple(api.get_variance_change_points(auto_suggest_if_missing=False))
        if detected:
            change_point_hit = any(abs(float(point) - SAMPLE_LENGTH / 2) <= 0.10 * SAMPLE_LENGTH for point in detected)

    expected_period = SYNTHETIC_PERIOD_GROUND_TRUTH.get(dgp)
    correct_period = (
        not math.isnan(period)
        and expected_period is not None
        and abs(period - expected_period) / max(abs(expected_period), 1e-12) <= 0.15
    )
    result = {
        "dgp": dgp,
        "replication": replication,
        "seed": seed,
        "suitable": suitability.is_suitable,
        "decision": decision_from_status(status),
        "verified_period": not math.isnan(period),
        "correct_period": bool(correct_period),
        "detected_period": period,
        "false_period": dgp == "Stationary AR(1)" and not math.isnan(period),
        "change_point_hit": change_point_hit,
    }
    _PROCESS_CACHE.clear()
    gc.collect()
    return result


def analyze_synthetic_parallel(dgp: str, replication: int, parameter: str, value: float) -> dict:
    reset_config()
    apply_perturbation(None if parameter == "baseline" else parameter, None if parameter == "baseline" else value)
    return analyze_synthetic(dgp, replication)


def widened_sweep(parameter: str, multiplier: float) -> tuple[float, float, float]:
    default = float(DEFAULTS[parameter])
    values = PARAMETER_SWEEPS[parameter]
    widened = tuple(
        default + multiplier * (float(value) - default)
        for value in values
    )
    if parameter == "h_active_lookback":
        widened = tuple(max(1.0, float(value)) for value in widened)
    return widened


def configuration_runs(multiplier: float = 1.0) -> Iterator[tuple[str, float]]:
    yield ("baseline", float("nan"))
    for parameter in PARAMETER_SWEEPS:
        for value in widened_sweep(parameter, multiplier):
            yield (parameter, float(value))


def write_synthetic_summary(frame: pd.DataFrame, output_path: Path) -> None:
    rows = []
    for (parameter, value, dgp), subset in frame.groupby(["parameter", "value", "dgp"], dropna=False):
        row = {
            "parameter": parameter,
            "value": "default" if parameter == "baseline" else float(value),
            "dgp": dgp,
            "replications": len(subset),
            "proceed_rate": float(subset["decision"].eq("proceed").mean()),
            "verified_period_rate": float(subset["verified_period"].mean()),
            "correct_period_rate": float(subset["correct_period"].mean()),
            "false_period_rate": float(subset["false_period"].mean()) if dgp == "Stationary AR(1)" else math.nan,
            "change_point_hit_rate": float(subset["change_point_hit"].mean()) if dgp == "Residual-variance shift" else math.nan,
        }
        rows.append(row)
    summary = pd.DataFrame(rows)
    summary["_sort_value"] = summary.apply(
        lambda row: -1 if row["value"] == "default" else float(row["value"]),
        axis=1,
    )
    summary.sort_values(["parameter", "_sort_value", "dgp"], na_position="first").drop(columns="_sort_value").to_csv(output_path, index=False)


def write_real_summary(frame: pd.DataFrame, output_path: Path) -> None:
    rows = []
    baseline = frame[frame["parameter"] == "baseline"]
    baseline_by_dataset = {row.dataset: row for row in baseline.itertuples(index=False)}
    for (parameter, value), subset in frame.groupby(["parameter", "value"], dropna=False):
        if parameter == "baseline":
            continue
        stable_decisions = 0
        stable_periods = 0
        for row in subset.itertuples(index=False):
            base = baseline_by_dataset[row.dataset]
            if row.full_series_decision == base.full_series_decision:
                stable_decisions += 1
            if row.dataset in PERIODIC_REAL_WORLD_DATASETS and period_matches_ground_truth(row):
                stable_periods += 1
        rows.append({
            "parameter": parameter,
            "value": float(value),
            "series_count": len(subset),
            "decision_stability_rate": stable_decisions / len(subset),
            "period_stability_rate": stable_periods / len(PERIODIC_REAL_WORLD_DATASETS),
            "combined_stability_rate": sum(
                1 for row in subset.itertuples(index=False)
                if row.full_series_decision == baseline_by_dataset[row.dataset].full_series_decision
                and stable_period_pair(row, baseline_by_dataset[row.dataset])
            ) / len(subset),
        })
    summary = pd.DataFrame(rows, columns=[
        "parameter", "value", "series_count",
        "decision_stability_rate", "period_stability_rate",
        "combined_stability_rate",
    ])
    if not summary.empty:
        summary = summary.sort_values(["parameter", "value"])
    summary.to_csv(output_path, index=False)


def period_set_from_text(value) -> list[float]:
    if value is None:
        return []
    text = str(value).strip()
    if not text:
        return []
    return [float(item) for item in text.split(";") if item]


def period_matches_ground_truth(row) -> bool:
    expected = EXPECTED_REAL_WORLD_PERIODS.get(row.dataset)
    if expected is None:
        return False
    perturbed = period_set_from_text(
        getattr(row, "full_series_recovered_periods", "")
    )
    if not perturbed:
        period = getattr(row, "full_series_recovered_period", float("nan"))
        if not math.isnan(float(period)):
            perturbed = [float(period)]
    return any(
        abs(candidate - expected) / max(abs(expected), 1e-12) <= 0.15
        for candidate in perturbed
    )


def period_sets_match(row, base) -> bool:
    if hasattr(row, "full_series_recovered_periods"):
        perturbed = period_set_from_text(row.full_series_recovered_periods)
    else:
        perturbed = [float(row.full_series_recovered_period)] if not math.isnan(float(row.full_series_recovered_period)) else []
    if hasattr(base, "full_series_recovered_periods"):
        default = period_set_from_text(base.full_series_recovered_periods)
    else:
        default = [float(base.full_series_recovered_period)] if not math.isnan(float(base.full_series_recovered_period)) else []
    if not default or not perturbed:
        return False
    if len(default) != len(perturbed):
        return False
    unmatched = list(perturbed)
    for period in default:
        match = next((candidate for candidate in unmatched if abs(candidate - period) / max(abs(period), 1e-12) <= 0.15), None)
        if match is None:
            return False
        unmatched.remove(match)
    return True


def stable_period_pair(row, base) -> bool:
    if row.dataset not in PERIODIC_REAL_WORLD_DATASETS:
        return True
    return period_matches_ground_truth(row)


def period_matches(row, baseline) -> bool:
    if row.dataset not in PERIODIC_REAL_WORLD_DATASETS:
        return True
    return period_matches_ground_truth(row)


def write_markdown(real_raw: pd.DataFrame, synthetic_summary: pd.DataFrame, output_path: Path, elapsed: float, perturbation_multiplier: float = 1.0) -> None:
    baseline_real = real_raw[real_raw["parameter"] == "baseline"]
    baseline_by_dataset = {
        row.dataset: row for row in baseline_real.itertuples(index=False)
    }

    def safe_percent(value: float) -> str:
        if value is None or math.isnan(float(value)):
            return "—"
        return f"{float(value):.0%}"

    def real_counts(parameter: str, value: float) -> tuple[int, int]:
        if real_raw.empty:
            return 0, 0
        rows = real_raw[
            (real_raw["parameter"] == parameter)
            & np.isclose(real_raw["value"].astype(float), value)
        ]
        if rows.empty:
            return 0, 0
        decision_matches = sum(
            row.full_series_decision == baseline_by_dataset[row.dataset].full_series_decision
            for row in rows.itertuples(index=False)
        )
        period_matches_count = sum(
            row.dataset in PERIODIC_REAL_WORLD_DATASETS
            and period_matches_ground_truth(row)
            for row in rows.itertuples(index=False)
        )
        return decision_matches, period_matches_count

    def synthetic_cell(parameter: str, value: str, dgp: str) -> dict:
        if synthetic_summary.empty or "parameter" not in synthetic_summary.columns:
            return {}
        subset = synthetic_summary[
            (synthetic_summary["parameter"] == parameter)
            & (synthetic_summary["value"].astype(str) == value)
            & (synthetic_summary["dgp"] == dgp)
        ]
        return subset.iloc[0].to_dict() if not subset.empty else {}

    def ar1_rates(parameter: str, value: str) -> tuple[float, float]:
        row = synthetic_cell(parameter, value, "Stationary AR(1)")
        return float(row.get("proceed_rate", math.nan)), float(row.get("false_period_rate", math.nan))

    def period_identification(parameter: str, value: str) -> float:
        row = synthetic_cell(parameter, value, "Trend plus stable seasonality")
        return float(row.get("correct_period_rate", math.nan))

    def terminal_rate(parameter: str, value: str) -> float:
        row = synthetic_cell(parameter, value, "Short terminal regime")
        return float(row.get("proceed_rate", math.nan))

    def cp_rate(parameter: str, value: str) -> float:
        row = synthetic_cell(parameter, value, "Residual-variance shift")
        return float(row.get("change_point_hit_rate", math.nan))

    sweep_order = (
        ("delta_eigen_pair", widened_sweep("delta_eigen_pair", perturbation_multiplier)),
        ("h_active_lookback", widened_sweep("h_active_lookback", perturbation_multiplier)),
        ("tau_window_refinement", widened_sweep("tau_window_refinement", perturbation_multiplier)),
        ("r5_diffuse_noise", widened_sweep("r5_diffuse_noise", perturbation_multiplier)),
    )
    display_name = {
        "delta_eigen_pair": "$\\delta_{\\mathrm{eig}}$",
        "h_active_lookback": "$h$",
        "tau_window_refinement": "$\\tau$",
        "r5_diffuse_noise": "$r_5$",
    }

    lines = [
        "# tseda sensitivity analysis",
        "",
        "One-at-a-time perturbation sweep. Real-world and synthetic studies are reported separately.",
        f"Perturbation distance multiplier: {perturbation_multiplier:g}.",
        "",
        "## Real-world sensitivity",
        "",
        "**Real-world decision** counts the 10 benchmark series whose proceed, stop, or qualify result matched baseline.",
        "**Real-world period** counts the six documented-period series whose recovered period matched the reference within 15%.",
        "",
        "| Perturbation | Value | Real-world decision | Real-world period |",
        "|---|---:|---:|---:|",
    ]

    default_decisions, default_periods = real_counts("baseline", 0.0)
    if not real_raw.empty:
        lines.append(f"| **Default** | **All defaults** | **{default_decisions}/10** | **{default_periods}/6** |")
    for parameter, values in sweep_order:
        for value in values:
            decisions, periods = real_counts(parameter, value)
            if real_raw.empty:
                continue
            lines.append(f"| {display_name[parameter]} | {value:g} | {decisions}/10 | {periods}/6 |")

    lines += [
        "",
        "## Synthetic sensitivity",
        "",
        "**AR(1) false suitability** is the fraction accepted for deterministic reconstruction.",
        "**AR(1) false period** is the fraction with a verified period.",
        "**Period identification** is the fraction of known-period synthetic series that match their specified DGP period within 15%.",
        "**Terminal-regime suitability** is the fraction accepted in the short terminal-period DGP.",
        "**Variance-shift CP hit** is the fraction locating the true residual variance shift within 10% of sample length.",
        "",
        "| Perturbation | Value | AR(1) false suitability | AR(1) false period | Period identification | Terminal-regime suitability | Variance-shift CP hit |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]

    ar1_suit, ar1_false = ar1_rates("baseline", "default")
    if not synthetic_summary.empty:
        lines.append(
            f"| **Default** | **All defaults** | **{safe_percent(ar1_suit)}** | **{safe_percent(ar1_false)}** | "
            f"**{safe_percent(period_identification('baseline', 'default'))}** | **{safe_percent(terminal_rate('baseline', 'default'))}** | **{safe_percent(cp_rate('baseline', 'default'))}** |"
        )
    for parameter, values in sweep_order:
        for value in values:
            suit, false_period = ar1_rates(parameter, str(float(value)))
            if synthetic_summary.empty:
                continue
            lines.append(
                f"| {display_name[parameter]} | {value:g} | {safe_percent(suit)} | {safe_percent(false_period)} | "
                f"{safe_percent(period_identification(parameter, str(float(value))))} | "
                f"{safe_percent(terminal_rate(parameter, str(float(value))))} | {safe_percent(cp_rate(parameter, str(float(value))))} |"
            )

    if not real_raw.empty:
        lines += [
            "",
            "## Real-world changes from baseline",
            "",
            "| Dataset | Perturbation | Value | Process | Decision | Recovered period | Baseline process | Baseline decision |",
            "|---|---|---:|---|---|---:|---|---|",
        ]
        for parameter, values in sweep_order:
            for value in values:
                rows = real_raw[
                    (real_raw["parameter"] == parameter)
                    & np.isclose(real_raw["value"].astype(float), value)
                ]
                for row in rows.itertuples(index=False):
                    baseline = baseline_by_dataset[row.dataset]
                    changed = (
                        row.full_series_process_label != baseline.full_series_process_label
                        or row.full_series_decision != baseline.full_series_decision
                        or not period_matches_ground_truth(row)
                    )
                    if changed:
                        period = "—" if math.isnan(float(row.full_series_recovered_period)) else f"{float(row.full_series_recovered_period):g}"
                        lines.append(
                            f"| {row.dataset} | {display_name[parameter]} | {float(value):g} | "
                            f"{row.full_series_process_label} | {row.full_series_decision} | {period} | "
                            f"{baseline.full_series_process_label} | {baseline.full_series_decision} |"
                        )

    try:
        from importlib.metadata import version
        package_version = version("tseda")
    except Exception:
        package_version = "unknown"

    lines += [
        "",
        "## Runtime and environment",
        "",
        f"- Runtime: {elapsed:.1f} seconds",
        f"- tseda: {package_version}",
        f"- Python: {platform.python_version()}",
        f"- NumPy: {np.__version__}",
        f"- pandas: {pd.__version__}",
        f"- Platform: {platform.platform()}",
        "",
    ]
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def wilson_pair(successes: int, total: int) -> tuple[float, float]:
    if total == 0:
        return (math.nan, math.nan)
    z = 1.96
    p = successes / total
    denominator = 1.0 + z * z / total
    center = (p + z * z / (2.0 * total)) / denominator
    radius = z * math.sqrt(p * (1.0 - p) / total + z * z / (4.0 * total * total)) / denominator
    return (max(0.0, center - radius), min(1.0, center + radius))


def persistence_sensitivity_series(dgp: str, seed: int, sample_length: int) -> pd.Series:
    rng = np.random.default_rng(seed)
    n = sample_length
    time = np.arange(n, dtype=float)

    if dgp == "ar1_phi08":
        phi = 0.8
        innovations = rng.standard_normal(n)
        values = np.empty(n, dtype=float)
        values[0] = innovations[0] / math.sqrt(1.0 - phi * phi)
        for position in range(1, n):
            values[position] = phi * values[position - 1] + innovations[position]
    elif dgp == "mixed_trend_seasonality_ar1_phi05":
        trend = 2.0 / (1.0 + np.exp(-np.linspace(-3.0, 3.0, n)))
        seasonality = 3.0 * np.sin(2.0 * np.pi * time / 7.0)
        signal = trend + seasonality
        phi = 0.5
        innovations = rng.standard_normal(n)
        errors = np.empty(n, dtype=float)
        errors[0] = innovations[0] / math.sqrt(1.0 - phi * phi)
        for position in range(1, n):
            errors[position] = phi * errors[position - 1] + innovations[position]
        noise_sd = float(np.std(signal)) / math.sqrt(5.0)
        values = signal + noise_sd * errors
    else:
        raise ValueError(f"Unknown persistence sensitivity DGP: {dgp}")

    return pd.Series(values, index=pd.date_range("2020-01-01", periods=n, freq="D"))


def analyze_persistence_setting(setting: str, cutoff: float, seed_stream: str, replications: int, sample_length: int) -> list[dict]:
    reset_config()
    ConfigurationManager._config["process_classification"]["persistence_score_cutoff"] = float(cutoff)
    seed_base = 20261217 if seed_stream == "validation_seed_stream" else 20261126
    rows = []

    for dgp in ("ar1_phi08", "mixed_trend_seasonality_ar1_phi05"):
        for replication in range(replications):
            seed = seed_base + 100000 * (0 if dgp == "ar1_phi08" else 1) + replication
            series = persistence_sensitivity_series(dgp, seed, sample_length)
            api = NotebookThreeStepAPI(series)
            ssa = api._ensure_ssa()
            analysis = ssa.get_process_analysis(scope="full_series", run_monte_carlo=False)
            route = analysis.process_classification.label
            status = analysis.decomposition_suitability.status
            rows.append({
                "setting": setting,
                "cutoff": cutoff,
                "seed_stream": seed_stream,
                "dgp": dgp,
                "sample_length": sample_length,
                "replication": replication,
                "seed": seed,
                "process_route": route,
                "decomposition_status": status,
                "decision": decision_from_status(status),
                "false_structure": dgp == "ar1_phi08" and route == "structure",
                "mixed_routed_structure": dgp == "mixed_trend_seasonality_ar1_phi05" and route == "structure",
            })
            _PROCESS_CACHE.clear()
            gc.collect()
    return rows


def write_persistence_sensitivity(output_dir: Path, replications: int, sample_length: int) -> Path:
    settings = (("stricter", 6.0), ("default", 5.0), ("looser", 4.0))
    raw_rows = []
    for setting, cutoff in settings:
        raw_rows.extend(analyze_persistence_setting(setting, cutoff, "validation_seed_stream", replications, sample_length))

    raw = pd.DataFrame(raw_rows)
    raw.to_csv(output_dir / "persistence_sensitivity_raw.csv", index=False)

    summary_rows = []
    for setting, cutoff in settings:
        subset = raw[raw["setting"] == setting]
        ar1 = subset[subset["dgp"] == "ar1_phi08"]
        mixed = subset[subset["dgp"] == "mixed_trend_seasonality_ar1_phi05"]

        ar1_false = int(ar1["false_structure"].sum())
        ar1_total = len(ar1)
        ar1_low, ar1_high = wilson_pair(ar1_false, ar1_total)
        mixed_structure = int(mixed["mixed_routed_structure"].sum())
        mixed_total = len(mixed)
        mixed_low, mixed_high = wilson_pair(mixed_structure, mixed_total)
        meets_rule = ar1_false / ar1_total <= 0.05 if ar1_total else False

        summary_rows.append({
            "setting": setting,
            "cutoff": cutoff,
            "ar1_false_structure_count": ar1_false,
            "ar1_total": ar1_total,
            "ar1_false_structure_rate": ar1_false / ar1_total if ar1_total else math.nan,
            "ar1_wilson_lower": ar1_low,
            "ar1_wilson_upper": ar1_high,
            "mixed_routed_structure_count": mixed_structure,
            "mixed_total": mixed_total,
            "mixed_routed_structure_rate": mixed_structure / mixed_total if mixed_total else math.nan,
            "mixed_wilson_lower": mixed_low,
            "mixed_wilson_upper": mixed_high,
            "meets_rule": meets_rule,
        })

    summary = pd.DataFrame(summary_rows)
    summary.to_csv(output_dir / "persistence_sensitivity_summary.csv", index=False)

    qualifiers = summary[summary["meets_rule"]]
    selected_setting = (
        qualifiers.sort_values("mixed_routed_structure_rate", ascending=False).iloc[0]
        if not qualifiers.empty
        else None
    )
    selected_cutoff = 5.0
    selected_label = "default"
    if selected_setting is not None:
        selected_label = str(selected_setting["setting"])
        selected_cutoff = float(selected_setting["cutoff"])

    confirmation_rows = []
    confirmation_stream = "confirmation_seed_stream"
    confirmation_settings = [("default", 5.0)]
    if selected_label != "default":
        confirmation_settings.append((selected_label, selected_cutoff))
    for setting, cutoff in confirmation_settings:
        confirmation_rows.extend(analyze_persistence_setting(setting, cutoff, confirmation_stream, replications, sample_length))

    confirmation = pd.DataFrame(confirmation_rows)
    confirmation.to_csv(output_dir / "persistence_sensitivity_confirmation.csv", index=False)

    confirmation_rows_summary = []
    for setting, _cutoff in confirmation_settings:
        subset = confirmation[confirmation["setting"] == setting]
        ar1 = subset[subset["dgp"] == "ar1_phi08"]
        mixed = subset[subset["dgp"] == "mixed_trend_seasonality_ar1_phi05"]
        ar1_false = int(ar1["false_structure"].sum())
        ar1_low, ar1_high = wilson_pair(ar1_false, len(ar1))
        mixed_structure = int(mixed["mixed_routed_structure"].sum())
        mixed_low, mixed_high = wilson_pair(mixed_structure, len(mixed))
        confirmation_rows_summary.append({
            "setting": setting,
            "ar1_false_structure_count": ar1_false,
            "ar1_total": len(ar1),
            "ar1_false_structure_rate": ar1_false / len(ar1) if len(ar1) else math.nan,
            "ar1_wilson_lower": ar1_low,
            "ar1_wilson_upper": ar1_high,
            "mixed_routed_structure_count": mixed_structure,
            "mixed_total": len(mixed),
            "mixed_routed_structure_rate": mixed_structure / len(mixed) if len(mixed) else math.nan,
            "mixed_wilson_lower": mixed_low,
            "mixed_wilson_upper": mixed_high,
        })
    pd.DataFrame(confirmation_rows_summary).to_csv(output_dir / "persistence_sensitivity_confirmation_summary.csv", index=False)

    lines = [
        "# Persistence cutoff sensitivity",
        "",
        "Predeclared rule: AR(1) false structure must be at or below 5%; among qualifying settings, select the setting with the highest mixed-signal structure rate.",
        "",
        "| Setting | AR(1) routed to structure | Mixed signal routed to structure | Meets rule? |",
        "|---|---:|---:|---|",
    ]
    for row in summary_rows:
        ar1_text = f"{row['ar1_false_structure_count']}/{row['ar1_total']} ({100.0 * row['ar1_false_structure_rate']:.1f}%)"
        mixed_text = f"{row['mixed_routed_structure_count']}/{row['mixed_total']} ({100.0 * row['mixed_routed_structure_rate']:.1f}%)"
        lines.append(f"| {row['setting']} | {ar1_text} | {mixed_text} | {'yes' if row['meets_rule'] else 'no'} |")

    lines.extend([
        "",
        "## Confirmation on fresh seeds",
        "",
        "| Setting | AR(1) routed to structure | Mixed signal routed to structure |",
        "|---|---:|---:|",
    ])
    for row in confirmation_rows_summary:
        ar1_text = f"{row['ar1_false_structure_count']}/{row['ar1_total']}"
        mixed_text = f"{row['mixed_routed_structure_count']}/{row['mixed_total']}"
        lines.append(f"| {row['setting']} | {ar1_text} | {mixed_text} |")

    lines.extend(["", "## Scope", "", f"N={sample_length}, SNR=5 for the mixed signal, {replications}-series paired comparison per DGP."])
    (output_dir / "sensitivity_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output_dir


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replications", type=int, default=200)
    parser.add_argument("--sample-length", type=int, default=200)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results" / "sensitivity")
    parser.add_argument("--smoke", action="store_true", help="Run 1 replication per DGP while retaining all configurations")
    parser.add_argument("--persistence-sensitivity", action="store_true", help="Run only the focused persistence-cutoff calibration study")
    parser.add_argument("--real-world-only", action="store_true", help="Run only the 10 real-world benchmark datasets")
    parser.add_argument("--synthetic-only", action="store_true", help="Run only the four representative synthetic DGPs")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--perturbation-multiplier",
        type=float,
        default=2.0,
        help="Multiply each perturbation distance from the default; 2.0 doubles the sweep width.",
    )
    return parser.parse_args()


def main() -> None:
    global DEFAULT_CONFIG
    args = parse_args()
    if args.smoke:
        args.replications = 1
    if args.replications < 1:
        raise ValueError("--replications must be >= 1")
    if args.sample_length < 2:
        raise ValueError("--sample-length must be >= 2")
    if args.workers < 1:
        raise ValueError("--workers must be >= 1")
    if args.perturbation_multiplier <= 0:
        raise ValueError("--perturbation-multiplier must be > 0")
    if args.real_world_only and args.synthetic_only:
        raise ValueError("Use --real-world-only or --synthetic-only, not both")

    if args.persistence_sensitivity:
        shutil.rmtree(args.output_dir, ignore_errors=True)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        ConfigurationManager.load_config()
        DEFAULT_CONFIG = copy.deepcopy(ConfigurationManager._config)
        started = time.monotonic()
        print(
            f"Starting persistence sensitivity: replications={args.replications}, "
            f"sample_length={args.sample_length}, output_dir={args.output_dir}",
            flush=True,
        )
        write_persistence_sensitivity(args.output_dir, args.replications, args.sample_length)
        elapsed = time.monotonic() - started
        report_path = args.output_dir / "sensitivity_report.md"
        with report_path.open("a", encoding="utf-8") as handle:
            handle.write(f"\n## Runtime and environment\n\n- Runtime: {elapsed:.1f} seconds\n- Python: {platform.python_version()}\n- Platform: {platform.platform()}\n")
        print(f"Wrote persistence-sensitivity artifacts to {args.output_dir} in {elapsed:.1f} seconds")
        return

    shutil.rmtree(args.output_dir, ignore_errors=True)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    real_rows = []
    synthetic_rows = []

    ConfigurationManager.load_config()
    DEFAULT_CONFIG = copy.deepcopy(ConfigurationManager._config)

    data_dir = PACKAGE_SRC.parent / "data"
    started = time.monotonic()

    runs = list(configuration_runs(args.perturbation_multiplier))
    print(
        f"Starting sensitivity rerun: replications={args.replications}, "
        f"workers={args.workers}, perturbation_multiplier={args.perturbation_multiplier:g}, configurations={len(runs)}, "
        f"output_dir={args.output_dir}",
        flush=True,
    )

    for run_index, (parameter, value) in enumerate(runs, start=1):
        setting_label = "baseline defaults" if parameter == "baseline" else f"{parameter}={value:g}"
        print(
            f"[sensitivity {run_index}/{len(runs)}] Starting {setting_label}",
            flush=True,
        )
        reset_config()
        apply_perturbation(None if parameter == "baseline" else parameter, None if parameter == "baseline" else value)

        for dataset_index, (dataset_name, filename, timestamp_col, value_col) in enumerate(BENCHMARKS, start=1):
            print(
                f"[sensitivity {run_index}/{len(runs)}] Real-world {dataset_index}/{len(BENCHMARKS)}: {dataset_name}",
                flush=True,
            )
            if args.synthetic_only:
                continue
            outcome = analyze_real_series(dataset_name, data_dir / filename, timestamp_col, value_col)
            outcome.update({"parameter": parameter, "value": 0.0 if parameter == "baseline" else value})
            real_rows.append(outcome)
            _PROCESS_CACHE.clear()
            gc.collect()

        if args.real_world_only:
            print(
                f"[sensitivity {run_index}/{len(runs)}] Completed {setting_label}",
                flush=True,
            )
            continue

        dgps = (
            "Stationary AR(1)",
            "Trend plus stable seasonality",
            "Short terminal regime",
            "Residual-variance shift",
        )
        tasks = [
            (dgp, replication)
            for dgp in dgps
            for replication in range(args.replications)
        ]
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            futures = {
                executor.submit(
                    analyze_synthetic_parallel,
                    dgp,
                    replication,
                    parameter,
                    0.0 if parameter == "baseline" else value,
                ): (dgp, replication)
                for dgp, replication in tasks
            }
            completed = 0
            for future in as_completed(futures):
                outcome = future.result()
                outcome.update({"parameter": parameter, "value": "default" if parameter == "baseline" else value})
                synthetic_rows.append(outcome)
                completed += 1
                if completed % max(1, args.replications) == 0:
                    print(
                        f"[sensitivity {run_index}/{len(runs)}] Synthetic completed {completed}/{len(tasks)}",
                        flush=True,
                    )
        print(
            f"[sensitivity {run_index}/{len(runs)}] Completed {setting_label}",
            flush=True,
        )

    elapsed = time.monotonic() - started

    real_raw = pd.DataFrame(real_rows)
    if not args.synthetic_only:
        real_raw.to_csv(args.output_dir / "real_world_sensitivity_raw.csv", index=False)

        real_summary = pd.DataFrame()
        real_summary_path = args.output_dir / "real_world_sensitivity_summary.csv"
        write_real_summary(real_raw, real_summary_path)
        real_summary = pd.read_csv(real_summary_path)
    else:
        if (args.output_dir / "real_world_sensitivity_raw.csv").exists():
            real_raw = pd.read_csv(args.output_dir / "real_world_sensitivity_raw.csv")
        else:
            real_raw = pd.DataFrame()

    synthetic_summary_path = args.output_dir / "synthetic_sensitivity_summary.csv"
    if args.real_world_only:
        if synthetic_summary_path.exists():
            synthetic_summary = pd.read_csv(synthetic_summary_path)
        else:
            synthetic_summary = pd.DataFrame()
    else:
        synthetic_raw = pd.DataFrame(synthetic_rows)
        write_synthetic_summary(synthetic_raw, synthetic_summary_path)
        synthetic_summary = pd.read_csv(synthetic_summary_path)

    write_markdown(real_raw, synthetic_summary, args.output_dir / "sensitivity_report.md", elapsed, args.perturbation_multiplier)

    print(f"Wrote sensitivity artifacts to {args.output_dir}")


if __name__ == "__main__":
    main()
