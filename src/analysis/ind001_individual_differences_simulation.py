"""Synthetic design-recovery simulator for NFOT-IND-001.

Evaluates whether person-specific feedback-delay/recall slopes can be
recovered from repeated synthetic associative-learning observations. This is
a design diagnostic, not a model of human memory or a sample-size calculator.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Iterable

import numpy as np

DEFAULT_DELAYS_S = (0.5, 1.0, 2.0, 3.5)


@dataclass(frozen=True)
class Scenario:
    name: str
    slope_sd: float
    nonlinear_curvature: float = 0.0
    practice_effect: float = 0.0
    fatigue_effect: float = 0.0
    item_sd: float = 0.0
    timing_error_sd: float = 0.0
    missing_rate: float = 0.0


SCENARIOS = (
    Scenario("null_no_heterogeneity", slope_sd=0.0),
    Scenario("baseline_only_heterogeneity", slope_sd=0.0, item_sd=0.7),
    Scenario("heterogeneous_linear_slopes", slope_sd=0.7, item_sd=0.35),
    Scenario("heterogeneous_nonlinear_slopes", slope_sd=0.7, nonlinear_curvature=0.35, item_sd=0.35),
    Scenario("heterogeneity_with_order_effects", slope_sd=0.7, practice_effect=0.12, fatigue_effect=-0.12, item_sd=0.35),
    Scenario("heterogeneity_with_timing_error", slope_sd=0.7, timing_error_sd=0.12, item_sd=0.35),
    Scenario("heterogeneity_with_missingness", slope_sd=0.7, missing_rate=0.10, item_sd=0.35),
)


def _sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(x, -30.0, 30.0)))


def _ols_slope(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Return a linear-probability slope and its conventional standard error."""
    design = np.column_stack((np.ones(len(x)), x))
    beta, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    if rank < 2 or len(y) <= 2:
        return float("nan"), float("nan")
    residual = y - design @ beta
    variance = float(residual @ residual) / (len(y) - 2)
    covariance = variance * np.linalg.pinv(design.T @ design)
    return float(beta[1]), float(np.sqrt(max(covariance[1, 1], 0.0)))


def _corr(a: Iterable[float], b: Iterable[float]) -> float:
    x, y = np.asarray(list(a), dtype=float), np.asarray(list(b), dtype=float)
    valid = np.isfinite(x) & np.isfinite(y)
    if valid.sum() < 3 or np.std(x[valid]) == 0 or np.std(y[valid]) == 0:
        return float("nan")
    return float(np.corrcoef(x[valid], y[valid])[0, 1])


def simulate_once(
    *,
    n_participants: int = 60,
    items_per_delay_per_half: int = 8,
    scenario: Scenario = SCENARIOS[2],
    seed: int = 20261228,
    delays_s: tuple[float, ...] = DEFAULT_DELAYS_S,
) -> dict:
    """Generate two independent item-set halves and estimate person slopes.

    Every participant receives every delay equally often within each half.
    Person baselines and item difficulty vary independently of delay.
    The timing-error scenario separates actual delay from its noisy recorded
    measurement: outcomes depend on assigned/actual delay; estimation uses
    the recorded value.
    """
    if n_participants < 8:
        raise ValueError("n_participants must be at least 8 for this diagnostic.")
    if items_per_delay_per_half < 2:
        raise ValueError("At least two items per delay per half are required.")
    delay_array = np.asarray(delays_s, dtype=float)
    if delay_array.ndim != 1 or len(delay_array) < 3:
        raise ValueError("Use at least three delay levels.")
    if not np.isfinite(delay_array).all() or np.any(delay_array <= 0):
        raise ValueError("Delay levels must be finite and strictly positive.")
    if len(set(delay_array.tolist())) != len(delay_array):
        raise ValueError("Delay levels must be unique.")
    scenario_values = (
        scenario.slope_sd, scenario.nonlinear_curvature, scenario.practice_effect,
        scenario.fatigue_effect, scenario.item_sd, scenario.timing_error_sd,
        scenario.missing_rate,
    )
    if not scenario.name.strip() or not np.isfinite(scenario_values).all():
        raise ValueError("Scenario name and parameters must be finite and non-empty.")
    if scenario.slope_sd < 0 or scenario.item_sd < 0:
        raise ValueError("Standard deviations must be non-negative.")
    if not 0 <= scenario.missing_rate < 1:
        raise ValueError("missing_rate must be in [0, 1).")
    if scenario.timing_error_sd < 0:
        raise ValueError("timing_error_sd must be non-negative.")

    rng = np.random.default_rng(seed)
    log_delays = np.log(np.asarray(delays_s, dtype=float))
    x_center = log_delays - log_delays.mean()
    true_intercepts = rng.normal(0.0, 0.8, n_participants)
    true_slopes = rng.normal(0.0, scenario.slope_sd, n_participants)
    estimates = np.full((n_participants, 2), np.nan)
    standard_errors = np.full((n_participants, 2), np.nan)
    observed_counts = np.zeros((n_participants, 2), dtype=int)

    for person in range(n_participants):
        for half in range(2):
            measured_x, outcomes = [], []
            schedule = np.repeat(np.arange(len(delays_s)), items_per_delay_per_half)
            rng.shuffle(schedule)
            total = len(schedule)
            for position, delay_index in enumerate(schedule):
                actual_delay = float(delays_s[delay_index])
                recorded_delay = max(
                    0.05, actual_delay + rng.normal(0.0, scenario.timing_error_sd)
                )
                x_actual = np.log(actual_delay) - log_delays.mean()
                x_recorded = np.log(recorded_delay) - log_delays.mean()
                item_effect = rng.normal(0.0, scenario.item_sd)
                normalized_position = position / max(total - 1, 1)
                order_effect = (
                    scenario.practice_effect * (1.0 - normalized_position)
                    + scenario.fatigue_effect * normalized_position
                )
                linear_predictor = (
                    -0.2
                    + true_intercepts[person]
                    + true_slopes[person] * x_actual
                    + scenario.nonlinear_curvature
                    * (x_actual ** 2 - np.mean(x_center ** 2))
                    + item_effect
                    + order_effect
                )
                outcome = int(rng.random() < _sigmoid(np.asarray(linear_predictor)))
                if rng.random() < scenario.missing_rate:
                    continue
                measured_x.append(x_recorded)
                outcomes.append(outcome)

            observed_counts[person, half] = len(outcomes)
            if len(outcomes) >= 5 and len(set(np.round(measured_x, 5))) >= 3:
                estimates[person, half], standard_errors[person, half] = _ols_slope(
                    np.asarray(measured_x), np.asarray(outcomes, dtype=float)
                )

    pooled = np.full(n_participants, np.nan)
    for person in range(n_participants):
        finite_halves = estimates[person, np.isfinite(estimates[person])]
        if finite_halves.size:
            pooled[person] = float(finite_halves.mean())

    finite_sampling_variances = standard_errors[np.isfinite(standard_errors)] ** 2
    mean_sampling_variance = (
        float(finite_sampling_variances.mean())
        if finite_sampling_variances.size else float("nan")
    )
    finite_pooled = pooled[np.isfinite(pooled)]
    observed_variance = (
        float(np.var(finite_pooled, ddof=1))
        if finite_pooled.size >= 2 else float("nan")
    )
    deattenuated_variance = (
        max(0.0, observed_variance - mean_sampling_variance)
        if np.isfinite(observed_variance) and np.isfinite(mean_sampling_variance)
        else float("nan")
    )
    return {
        "scenario": scenario.name,
        "n_participants": n_participants,
        "items_per_delay_per_half": items_per_delay_per_half,
        "delay_levels_s": list(delays_s),
        "true_slope_variance": float(np.var(true_slopes, ddof=1)),
        "observed_slope_variance": observed_variance,
        "mean_estimated_sampling_variance": mean_sampling_variance,
        "deattenuated_slope_variance": deattenuated_variance,
        "true_vs_estimated_slope_correlation": _corr(true_slopes, pooled),
        "independent_half_slope_correlation": _corr(estimates[:, 0], estimates[:, 1]),
        "mean_observed_items_per_half": float(observed_counts.mean()),
        "participants_with_both_halves_estimable": int(np.isfinite(estimates).all(axis=1).sum()),
        "interpretation": (
            "Synthetic design diagnostic only; not human evidence or a "
            "sample-size recommendation."
        ),
    }



def _wilson_interval(successes: int, total: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Return a two-sided 95% Wilson score interval for a binomial rate."""
    if total < 1 or successes < 0 or successes > total:
        raise ValueError("Require 0 <= successes <= total and total >= 1.")
    proportion = successes / total
    z_squared = z * z
    denominator = 1.0 + z_squared / total
    center = (proportion + z_squared / (2.0 * total)) / denominator
    margin = (
        z
        * np.sqrt(
            proportion * (1.0 - proportion) / total
            + z_squared / (4.0 * total * total)
        )
        / denominator
    )
    return (float(max(0.0, center - margin)), float(min(1.0, center + margin)))


def calibrate_null_threshold(
    *,
    n_participants: int,
    items_per_delay_per_half: int,
    calibration_repetitions: int = 200,
    evaluation_repetitions: int = 200,
    seed: int = 20261229,
    alpha: float = 0.05,
    null_scenario: Scenario = Scenario(
        "calibration_null_baseline_and_item_heterogeneity",
        slope_sd=0.0,
        item_sd=0.35,
    ),
    alternative_scenario: Scenario = Scenario(
        "calibration_alternative_heterogeneous_slopes",
        slope_sd=0.7,
        item_sd=0.35,
    ),
) -> dict:
    """Calibrate and independently evaluate a variance-statistic threshold.

    The statistic is the across-person variance of the pooled diagnostic
    slopes. Calibration and evaluation use disjoint random-seed streams.
    This is an empirical Monte Carlo threshold for this exact synthetic
    generator and design, not a validated inferential test or a substitute
    for a hierarchical variance-component model.
    """
    if calibration_repetitions < 20 or evaluation_repetitions < 20:
        raise ValueError("Use at least 20 repetitions for each calibration phase.")
    if not 0.0 < alpha < 0.5:
        raise ValueError("alpha must be between 0 and 0.5.")
    if null_scenario.slope_sd != 0:
        raise ValueError("The calibration scenario must have zero slope SD.")
    if alternative_scenario.slope_sd <= 0:
        raise ValueError("The alternative scenario must have positive slope SD.")

    def collect_statistics(scenario: Scenario, offset: int, repetitions: int):
        statistics = []
        for repetition in range(repetitions):
            result = simulate_once(
                n_participants=n_participants,
                items_per_delay_per_half=items_per_delay_per_half,
                scenario=scenario,
                seed=seed + offset + repetition,
            )
            statistic = result["observed_slope_variance"]
            if np.isfinite(statistic):
                statistics.append(float(statistic))
        if len(statistics) < max(10, int(0.9 * repetitions)):
            raise RuntimeError(
                "Too many replicates lacked an estimable slope-variance statistic."
            )
        return np.asarray(statistics, dtype=float)

    calibration_stats = collect_statistics(
        null_scenario, 0, calibration_repetitions
    )
    null_evaluation_stats = collect_statistics(
        null_scenario, 10_000_000, evaluation_repetitions
    )
    alternative_stats = collect_statistics(
        alternative_scenario, 20_000_000, evaluation_repetitions
    )
    threshold = float(np.quantile(calibration_stats, 1.0 - alpha, method="higher"))
    null_rejections = int(np.sum(null_evaluation_stats > threshold))
    alternative_rejections = int(np.sum(alternative_stats > threshold))
    null_rate_interval = _wilson_interval(null_rejections, int(null_evaluation_stats.size))
    alternative_rate_interval = _wilson_interval(
        alternative_rejections, int(alternative_stats.size)
    )
    return {
        "statistic": "across-person variance of pooled per-person diagnostic slopes",
        "alpha_target": alpha,
        "threshold": threshold,
        "calibration_repetitions": int(calibration_stats.size),
        "null_evaluation_repetitions": int(null_evaluation_stats.size),
        "alternative_evaluation_repetitions": int(alternative_stats.size),
        "null_false_positive_rate": null_rejections / null_evaluation_stats.size,
        "null_false_positive_rate_wilson_95_ci": list(null_rate_interval),
        "null_false_positives": null_rejections,
        "alternative_rejection_rate": alternative_rejections / alternative_stats.size,
        "alternative_rejection_rate_wilson_95_ci": list(alternative_rate_interval),
        "alternative_rejections": alternative_rejections,
        "null_scenario": asdict(null_scenario),
        "alternative_scenario": asdict(alternative_scenario),
        "seed": seed,
        "interpretation": (
            "Exploratory empirical calibration for this simulator and design "
            "only; independent null evaluation is not proof of nominal Type I "
            "error control, and the statistic is not a final inferential test."
        ),
    }


def run_grid(
    *,
    n_participants: int,
    items_per_delay_per_half: int,
    repetitions: int,
    seed: int,
    scenarios: tuple[Scenario, ...] = SCENARIOS,
) -> list[dict]:
    if repetitions < 1:
        raise ValueError("repetitions must be positive.")
    results = []
    for scenario_index, scenario in enumerate(scenarios):
        runs = [
            simulate_once(
                n_participants=n_participants,
                items_per_delay_per_half=items_per_delay_per_half,
                scenario=scenario,
                seed=seed + scenario_index * 1_000_000 + rep,
            )
            for rep in range(repetitions)
        ]
        keys = (
            "true_slope_variance", "observed_slope_variance",
            "mean_estimated_sampling_variance", "deattenuated_slope_variance",
            "true_vs_estimated_slope_correlation",
            "independent_half_slope_correlation",
            "mean_observed_items_per_half",
            "participants_with_both_halves_estimable",
        )
        summary = {"scenario": scenario.name, "repetitions": repetitions}
        for key in keys:
            values = np.asarray([run[key] for run in runs], dtype=float)
            finite_values = values[np.isfinite(values)]
            summary[key + "_mean"] = (
                float(finite_values.mean()) if finite_values.size else None
            )
            summary[key + "_sd"] = (
                float(finite_values.std(ddof=1))
                if repetitions > 1 and finite_values.size > 1
                else (0.0 if repetitions == 1 and finite_values.size == 1 else None)
            )
        results.append(summary)
    return results


def run_slope_recovery_grid(
    *,
    participant_counts: tuple[int, ...] = (30, 60),
    items_per_delay_values: tuple[int, ...] = (4, 8),
    slope_sds: tuple[float, ...] = (0.0, 0.2, 0.5, 0.8),
    repetitions: int = 50,
    seed: int = 20261230,
) -> list[dict]:
    """Summarize diagnostic slope recovery across a small design grid.

    This is a sensitivity map for the current per-person OLS diagnostic,
    not power analysis, a sample-size recommendation, or validation of a
    confirmatory variance-component test.
    """
    if repetitions < 2:
        raise ValueError("At least two repetitions are required.")
    if not participant_counts or not items_per_delay_values or not slope_sds:
        raise ValueError("All recovery-grid dimensions must be non-empty.")
    if any(count < 8 for count in participant_counts):
        raise ValueError("All participant counts must be at least 8.")
    if any(items < 2 for items in items_per_delay_values):
        raise ValueError("All item counts must be at least 2.")
    if any(not np.isfinite(sd) or sd < 0 for sd in slope_sds):
        raise ValueError("Slope SDs must be finite and non-negative.")

    summaries = []
    cell_index = 0
    for n_people in participant_counts:
        for items in items_per_delay_values:
            for slope_sd in slope_sds:
                scenario = Scenario(
                    name=f"slope_sd_{slope_sd:g}",
                    slope_sd=float(slope_sd),
                    item_sd=0.35,
                )
                runs = [
                    simulate_once(
                        n_participants=n_people,
                        items_per_delay_per_half=items,
                        scenario=scenario,
                        seed=seed + cell_index * 1_000_000 + rep,
                    )
                    for rep in range(repetitions)
                ]
                metrics = (
                    "true_vs_estimated_slope_correlation",
                    "independent_half_slope_correlation",
                    "observed_slope_variance",
                    "deattenuated_slope_variance",
                    "participants_with_both_halves_estimable",
                )
                summary = {
                    "n_participants": int(n_people),
                    "items_per_delay_per_half": int(items),
                    "true_slope_sd": float(slope_sd),
                    "true_slope_variance": float(slope_sd ** 2),
                    "repetitions": int(repetitions),
                }
                for metric in metrics:
                    values = np.asarray([run[metric] for run in runs], dtype=float)
                    values = values[np.isfinite(values)]
                    summary[metric + "_mean"] = (
                        float(values.mean()) if values.size else None
                    )
                    summary[metric + "_sd"] = (
                        float(values.std(ddof=1)) if values.size > 1 else None
                    )
                    summary[metric + "_valid_repetitions"] = int(values.size)
                summaries.append(summary)
                cell_index += 1
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-participants", type=int, default=60)
    parser.add_argument("--items-per-delay-per-half", type=int, default=8)
    parser.add_argument("--repetitions", type=int, default=200)
    parser.add_argument("--seed", type=int, default=20261228)
    parser.add_argument("--null-calibration-repetitions", type=int, default=200)
    parser.add_argument("--null-evaluation-repetitions", type=int, default=200)
    parser.add_argument("--recovery-grid-repetitions", type=int, default=50)
    parser.add_argument("--output", type=str, default="")
    args = parser.parse_args()
    results = run_grid(
        n_participants=args.n_participants,
        items_per_delay_per_half=args.items_per_delay_per_half,
        repetitions=args.repetitions,
        seed=args.seed,
    )
    recovery_grid = run_slope_recovery_grid(
        repetitions=args.recovery_grid_repetitions,
        seed=args.seed + 40_000_000,
    )
    calibration = calibrate_null_threshold(
        n_participants=args.n_participants,
        items_per_delay_per_half=args.items_per_delay_per_half,
        calibration_repetitions=args.null_calibration_repetitions,
        evaluation_repetitions=args.null_evaluation_repetitions,
        seed=args.seed + 30_000_000,
    )
    rendered = json.dumps(
        {
            "configuration": {
                "n_participants": args.n_participants,
                "items_per_delay_per_half": args.items_per_delay_per_half,
                "repetitions": args.repetitions,
                "seed": args.seed,
                "null_calibration_repetitions": args.null_calibration_repetitions,
                "null_evaluation_repetitions": args.null_evaluation_repetitions,
                "recovery_grid_repetitions": args.recovery_grid_repetitions,
                "scenarios": [asdict(s) for s in SCENARIOS],
            },
            "results": results,
            "slope_recovery_grid": recovery_grid,
            "null_calibration": calibration,
            "status": "synthetic design diagnostic; not empirical evidence or a sample-size recommendation",
        },
        indent=2,
    )
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(rendered + "\n")
    print(rendered)


if __name__ == "__main__":
    main()
