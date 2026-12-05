"""Scenario-based power simulation for the prospective NFOT paired design.

This is a planning sensitivity analysis, not a source of empirical parameter
estimates. It simulates participant-specific baseline recall probabilities and
optional participant-specific treatment effects, then binomial trial counts
within each condition. The paired participant-level difference is tested with
a two-sided paired t test.

The grid is deliberately explicit: users must inspect the assumptions and
replace them with pilot or defensible external estimates before selecting a
confirmatory sample size.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit, logit
from scipy.stats import t


def simulate_power(
    n_participants: int,
    trials_per_condition: int,
    baseline_recall: float,
    target_risk_difference: float,
    participant_intercept_sd: float = 0.5,
    participant_treatment_sd: float = 0.0,
    n_simulations: int = 5000,
    alpha: float = 0.05,
    seed: int = 20261207,
) -> dict:
    """Estimate paired-test power under a logistic-normal participant model.

    target_risk_difference is the target *marginal* high-minus-low probability
    difference, approximately calibrated over the simulated participant
    distribution. participant_treatment_sd is heterogeneity on the log-odds
    scale. Both are assumptions, not measured NFOT parameters.
    """
    if n_participants < 3:
        raise ValueError("n_participants must be at least 3")
    if trials_per_condition < 1 or n_simulations < 100:
        raise ValueError("trials_per_condition >= 1 and n_simulations >= 100 required")
    if not 0 < baseline_recall < 1:
        raise ValueError("baseline_recall must be between 0 and 1")
    if not 0 < target_risk_difference < 1 - baseline_recall:
        raise ValueError("target_risk_difference must be positive and leave probabilities below 1")
    if participant_intercept_sd < 0 or participant_treatment_sd < 0:
        raise ValueError("participant SD parameters cannot be negative")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between 0 and 1")

    rng = np.random.default_rng(seed)
    # Use common random numbers to calibrate a marginal log-odds shift to the
    # requested absolute risk difference under the assumed random-effects model.
    calibration_n = max(100_000, n_simulations * n_participants)
    z0 = rng.normal(0, participant_intercept_sd, calibration_n)
    zt = rng.normal(0, participant_treatment_sd, calibration_n)
    # Calibrate the fixed intercept so baseline_recall denotes the marginal
    # population mean, not the probability for a hypothetical average-logit
    # participant.
    lo0, hi0 = -20.0, 20.0
    for _ in range(80):
        mid0 = (lo0 + hi0) / 2
        if float(np.mean(expit(mid0 + z0))) < baseline_recall:
            lo0 = mid0
        else:
            hi0 = mid0
    intercept = (lo0 + hi0) / 2
    p_low_cal = expit(intercept + z0)

    def marginal_difference(beta: float) -> float:
        p_high = expit(intercept + z0 + beta + zt)
        return float(np.mean(p_high - p_low_cal))

    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if marginal_difference(mid) < target_risk_difference:
            lo = mid
        else:
            hi = mid
    beta = (lo + hi) / 2

    # Generate independent simulated studies. A participant random intercept
    # induces correlated outcomes across their two conditions.
    intercept = rng.normal(0, participant_intercept_sd, (n_simulations, n_participants))
    slope = rng.normal(0, participant_treatment_sd, (n_simulations, n_participants))
    p_low = expit((logit(baseline_recall) + (intercept - logit(baseline_recall))) + intercept)
    p_high = expit((logit(baseline_recall) + (intercept - logit(baseline_recall))) + intercept + beta + slope)
    low_success = rng.binomial(trials_per_condition, p_low)
    high_success = rng.binomial(trials_per_condition, p_high)
    differences = high_success / trials_per_condition - low_success / trials_per_condition

    means = differences.mean(axis=1)
    sds = differences.std(axis=1, ddof=1)
    se = sds / np.sqrt(n_participants)
    with np.errstate(divide="ignore", invalid="ignore"):
        statistic = means / se
    p_values = 2 * t.sf(np.abs(statistic), df=n_participants - 1)
    p_values = np.where((se == 0) & (means != 0), 0.0, p_values)
    p_values = np.where((se == 0) & (means == 0), 1.0, p_values)
    power = float(np.mean(p_values < alpha))
    return {
        "n_participants": int(n_participants),
        "trials_per_condition": int(trials_per_condition),
        "baseline_recall_assumption": float(baseline_recall),
        "target_marginal_risk_difference_assumption": float(target_risk_difference),
        "participant_intercept_sd_logit": float(participant_intercept_sd),
        "participant_treatment_sd_logit": float(participant_treatment_sd),
        "achieved_marginal_baseline_recall_in_calibration": float(np.mean(p_low_cal)),
        "calibrated_log_odds_shift": float(beta),
        "achieved_marginal_risk_difference_in_calibration": marginal_difference(beta),
        "n_simulations": int(n_simulations),
        "alpha": float(alpha),
        "estimated_power": power,
        "monte_carlo_se": float(np.sqrt(power * (1 - power) / n_simulations)),
        "seed": int(seed),
        "test": "two-sided paired t test on participant-level recall-rate differences",
    }


def run_grid(
    participant_counts: list[int],
    trials_per_condition: int,
    baseline_rates: list[float],
    risk_differences: list[float],
    intercept_sds: list[float],
    treatment_sds: list[float],
    n_simulations: int,
    seed: int,
) -> pd.DataFrame:
    rows = []
    scenario = 0
    for baseline in baseline_rates:
        for effect in risk_differences:
            if effect >= 1 - baseline:
                continue
            for intercept_sd in intercept_sds:
                for treatment_sd in treatment_sds:
                    for n in participant_counts:
                        scenario += 1
                        rows.append(simulate_power(
                            n_participants=n,
                            trials_per_condition=trials_per_condition,
                            baseline_recall=baseline,
                            target_risk_difference=effect,
                            participant_intercept_sd=intercept_sd,
                            participant_treatment_sd=treatment_sd,
                            n_simulations=n_simulations,
                            seed=seed + scenario,
                        ))
    return pd.DataFrame(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--participants", default="12,16,20,24,30,40,50,60")
    parser.add_argument("--trials-per-condition", type=int, default=20)
    parser.add_argument("--baseline-rates", default="0.50,0.70,0.85")
    parser.add_argument("--risk-differences", default="0.05,0.10")
    parser.add_argument("--intercept-sds", default="0.0,0.5")
    parser.add_argument("--treatment-sds", default="0.0,0.5")
    parser.add_argument("--simulations", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=20261207)
    parser.add_argument("--output", type=Path, default=Path("nfot_power_scenarios.csv"))
    args = parser.parse_args()

    parse_ints = lambda value: [int(x) for x in value.split(",")]
    parse_floats = lambda value: [float(x) for x in value.split(",")]
    result = run_grid(
        participant_counts=parse_ints(args.participants),
        trials_per_condition=args.trials_per_condition,
        baseline_rates=parse_floats(args.baseline_rates),
        risk_differences=parse_floats(args.risk_differences),
        intercept_sds=parse_floats(args.intercept_sds),
        treatment_sds=parse_floats(args.treatment_sds),
        n_simulations=args.simulations,
        seed=args.seed,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False)
    print(json.dumps({
        "scenarios": int(len(result)),
        "output": str(args.output),
        "warning": "Scenario assumptions are not empirical estimates or a sample-size recommendation.",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
