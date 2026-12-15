"""Scenario-based power simulation for NFOT-EXP-001's parallel-group design.

Participants are randomized 1:1 and remain in one schedule group. Trial-level
binary recall outcomes are generated within participants; each participant's
episodes are balanced across the two delay values in their assigned schedule.
The simulated primary analysis is the participant-level randomization test in
prospective_analysis.py, not a paired test.

All data-generating parameters are assumptions, not empirical NFOT parameters.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit


SCHEDULES = {
    "low_spread": (1.9, 2.1),
    "high_spread": (0.5, 3.5),
}


def _calibrate_intercept(
    baseline_recall: float, intercept_sd: float, z: np.ndarray
) -> float:
    """Find a logistic intercept with the requested marginal baseline rate."""
    lo, hi = -20.0, 20.0
    for _ in range(70):
        mid = (lo + hi) / 2
        if float(np.mean(expit(mid + intercept_sd * z))) < baseline_recall:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _calibrate_effect(
    target_risk_difference: float,
    intercept: float,
    intercept_sd: float,
    treatment_sd: float,
    z_intercept: np.ndarray,
    z_treatment: np.ndarray,
) -> float:
    """Calibrate a fixed log-odds shift to a marginal risk difference."""
    p_low = expit(intercept + intercept_sd * z_intercept)

    def marginal_difference(beta: float) -> float:
        p_high = expit(
            intercept + intercept_sd * z_intercept
            + beta + treatment_sd * z_treatment
        )
        return float(np.mean(p_high - p_low))

    lo, hi = -20.0, 20.0
    for _ in range(70):
        mid = (lo + hi) / 2
        if marginal_difference(mid) < target_risk_difference:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _balanced_labels(
    rng: np.random.Generator, n_rows: int, n_participants: int, n_high: int
) -> np.ndarray:
    """Generate rows of 1:1 labels, preserving the exact group sizes."""
    order = np.argsort(rng.random((n_rows, n_participants)), axis=1)
    labels = np.zeros((n_rows, n_participants), dtype=np.int8)
    labels[np.arange(n_rows)[:, None], order[:, :n_high]] = 1
    return labels


def _randomization_p_values(
    participant_rates: np.ndarray,
    observed_labels: np.ndarray,
    permutation_labels: np.ndarray,
    batch_size: int = 128,
) -> np.ndarray:
    """Vectorized two-sided participant-label permutation test.

    Uses the same difference-in-means statistic and +1 Monte Carlo correction
    as prospective_analysis.randomization_test.
    """
    n_simulations, n_participants = participant_rates.shape
    n_high = int(observed_labels[0].sum())
    n_low = n_participants - n_high
    if n_high != n_low:
        raise ValueError("the parallel-group design requires balanced allocation")

    observed_high = (participant_rates * observed_labels).sum(axis=1) / n_high
    observed_low = (participant_rates * (1 - observed_labels)).sum(axis=1) / n_low
    observed = observed_high - observed_low
    total = participant_rates.sum(axis=1)
    p_values = np.empty(n_simulations, dtype=float)

    for start in range(0, n_simulations, batch_size):
        stop = min(start + batch_size, n_simulations)
        outcomes = participant_rates[start:stop]
        high_sums = outcomes @ permutation_labels.T
        null_statistics = (
            high_sums / n_high - (outcomes.sum(axis=1)[:, None] - high_sums) / n_low
        )
        extreme = np.sum(
            np.abs(null_statistics) >= np.abs(observed[start:stop, None]), axis=1
        )
        p_values[start:stop] = (1 + extreme) / (len(permutation_labels) + 1)
    return p_values


def simulate_power(
    n_participants: int,
    trials_per_participant: int,
    baseline_recall: float,
    target_risk_difference: float,
    participant_intercept_sd: float = 0.5,
    participant_treatment_sd: float = 0.0,
    n_simulations: int = 1000,
    n_permutations: int = 499,
    alpha: float = 0.05,
    seed: int = 20261207,
) -> dict:
    """Estimate rejection rate for the protocol-aligned randomization test.

    target_risk_difference is the assumed marginal high-minus-low difference.
    It may be negative, zero (for Type I error), or positive. Participant
    intercept and treatment heterogeneity are logistic-scale assumptions.
    Trials are generated individually, then averaged within participant before
    the group randomization test.
    """
    if n_participants < 4 or n_participants % 2:
        raise ValueError("n_participants must be an even integer >= 4")
    if trials_per_participant < 2 or trials_per_participant % 2:
        raise ValueError("trials_per_participant must be an even integer >= 2")
    if n_simulations < 100 or n_permutations < 99:
        raise ValueError("n_simulations >= 100 and n_permutations >= 99 required")
    if not 0 < baseline_recall < 1:
        raise ValueError("baseline_recall must be between 0 and 1")
    if not -baseline_recall < target_risk_difference < 1 - baseline_recall:
        raise ValueError("risk difference must keep both marginal rates between 0 and 1")
    if participant_intercept_sd < 0 or participant_treatment_sd < 0:
        raise ValueError("participant SD parameters cannot be negative")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between 0 and 1")

    rng = np.random.default_rng(seed)
    n_high = n_participants // 2
    calibration_n = max(100_000, min(500_000, n_simulations * n_participants * 10))
    z0 = rng.normal(size=calibration_n)
    zt = rng.normal(size=calibration_n)
    intercept = _calibrate_intercept(baseline_recall, participant_intercept_sd, z0)
    beta = _calibrate_effect(
        target_risk_difference, intercept, participant_intercept_sd,
        participant_treatment_sd, z0, zt,
    )

    # Randomize participants 1:1 for each synthetic study. Assignment is fixed
    # for every episode belonging to a participant, as in the protocol.
    assignments = _balanced_labels(rng, n_simulations, n_participants, n_high)
    participant_intercepts = rng.normal(
        0, participant_intercept_sd, (n_simulations, n_participants)
    )
    treatment_slopes = rng.normal(
        0, participant_treatment_sd, (n_simulations, n_participants)
    )
    probabilities = expit(
        intercept + participant_intercepts
        + assignments * (beta + treatment_slopes)
    )

    # Explicitly generate each participant's balanced episode-level delay
    # sequence. The simulated treatment effect is a schedule-regimen effect;
    # this initial model does not assign separate effects to individual delays.
    trial_order = np.argsort(
        rng.random((n_simulations, n_participants, trials_per_participant)), axis=2
    )
    delay_codes = np.ones(
        (n_simulations, n_participants, trials_per_participant), dtype=np.int8
    )
    delay_codes[
        np.arange(n_simulations)[:, None, None],
        np.arange(n_participants)[None, :, None],
        trial_order[:, :, :trials_per_participant // 2],
    ] = 0
    delay_counts = np.sum(delay_codes == 0, axis=2)
    if not np.all(delay_counts == trials_per_participant // 2):
        raise RuntimeError("internal error: within-participant delay balance failed")
    low_delays = np.asarray(SCHEDULES["low_spread"])
    high_delays = np.asarray(SCHEDULES["high_spread"])
    trial_delays = np.where(
        assignments[:, :, None] == 1,
        np.where(delay_codes == 0, high_delays[0], high_delays[1]),
        np.where(delay_codes == 0, low_delays[0], low_delays[1]),
    )

    # Trial-level Bernoulli outcomes, then participant-level recall proportions.
    # All trials for a participant share their schedule-regimen probability.
    trial_outcomes = rng.binomial(
        1, probabilities[:, :, None],
        size=(n_simulations, n_participants, trials_per_participant),
    )
    participant_rates = trial_outcomes.mean(axis=2)

    permutation_labels = _balanced_labels(
        rng, n_permutations, n_participants, n_high
    )
    p_values = _randomization_p_values(
        participant_rates, assignments, permutation_labels
    )
    rejected = p_values < alpha
    rejection_rate = float(rejected.mean())
    monte_carlo_se = float(
        np.sqrt(rejection_rate * (1 - rejection_rate) / n_simulations)
    )
    is_null = target_risk_difference == 0
    calibrated_p_low = expit(intercept + participant_intercept_sd * z0)
    calibrated_p_high = expit(
        intercept + participant_intercept_sd * z0 + beta
        + participant_treatment_sd * zt
    )
    achieved_risk_difference = float(np.mean(calibrated_p_high - calibrated_p_low))

    return {
        "design": "participant_randomized_1_to_1_parallel_groups",
        "analysis": "participant_level_two_sided_randomization_test",
        "n_participants": int(n_participants),
        "trials_per_participant": int(trials_per_participant),
        "trials_per_delay_value_per_participant": int(trials_per_participant // 2),
        "within_participant_delay_balance_verified": bool(
            np.all(delay_counts == trials_per_participant // 2)
        ),
        "mean_assigned_delay_s": float(trial_delays.mean()),
        "low_spread_delay_values_s": list(SCHEDULES["low_spread"]),
        "high_spread_delay_values_s": list(SCHEDULES["high_spread"]),
        "baseline_recall_assumption": float(baseline_recall),
        "target_marginal_risk_difference_assumption": float(target_risk_difference),
        "participant_intercept_sd_logit": float(participant_intercept_sd),
        "participant_treatment_sd_logit": float(participant_treatment_sd),
        "achieved_marginal_baseline_recall_in_calibration": float(
            np.mean(expit(intercept + participant_intercept_sd * z0))
        ),
        "calibrated_log_odds_shift": float(beta),
        "achieved_marginal_risk_difference_in_calibration": achieved_risk_difference,
        "n_simulations": int(n_simulations),
        "n_permutations_per_simulation": int(n_permutations),
        "alpha": float(alpha),
        "estimated_rejection_rate": rejection_rate,
        "estimated_type_i_error": rejection_rate if is_null else None,
        "estimated_power": None if is_null else rejection_rate,
        "monte_carlo_se": monte_carlo_se,
        "seed": int(seed),
        "test": "two-sided difference in participant recall proportions; participant labels permuted preserving 1:1 group sizes",
        "assumption_note": (
            "Synthetic trial-level outcomes under a logistic-normal participant model. "
            "Schedule delays are balanced within participant; no block randomization is assumed."
        ),
    }


def run_grid(
    participant_counts: list[int],
    trials_per_participant: int,
    baseline_rates: list[float],
    risk_differences: list[float],
    intercept_sds: list[float],
    treatment_sds: list[float],
    n_simulations: int,
    n_permutations: int,
    seed: int,
) -> pd.DataFrame:
    rows = []
    scenario = 0
    for baseline in baseline_rates:
        for effect in risk_differences:
            if not -baseline < effect < 1 - baseline:
                continue
            for intercept_sd in intercept_sds:
                for treatment_sd in treatment_sds:
                    for n in participant_counts:
                        scenario += 1
                        rows.append(simulate_power(
                            n_participants=n,
                            trials_per_participant=trials_per_participant,
                            baseline_recall=baseline,
                            target_risk_difference=effect,
                            participant_intercept_sd=intercept_sd,
                            participant_treatment_sd=treatment_sd,
                            n_simulations=n_simulations,
                            n_permutations=n_permutations,
                            seed=seed + scenario,
                        ))
    return pd.DataFrame(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--participants", default="12,20,30,40")
    parser.add_argument("--trials-per-participant", type=int, default=20)
    parser.add_argument("--baseline-rates", default="0.70")
    parser.add_argument("--risk-differences", default="-0.05,0.0,0.05,0.10")
    parser.add_argument("--intercept-sds", default="0.5")
    parser.add_argument("--treatment-sds", default="0.0,0.25")
    parser.add_argument("--simulations", type=int, default=500)
    parser.add_argument("--permutations", type=int, default=499)
    parser.add_argument("--seed", type=int, default=20261207)
    parser.add_argument("--output", type=Path, default=Path("nfot_power_scenarios.csv"))
    args = parser.parse_args()

    parse_ints = lambda value: [int(x) for x in value.split(",")]
    parse_floats = lambda value: [float(x) for x in value.split(",")]
    result = run_grid(
        participant_counts=parse_ints(args.participants),
        trials_per_participant=args.trials_per_participant,
        baseline_rates=parse_floats(args.baseline_rates),
        risk_differences=parse_floats(args.risk_differences),
        intercept_sds=parse_floats(args.intercept_sds),
        treatment_sds=parse_floats(args.treatment_sds),
        n_simulations=args.simulations,
        n_permutations=args.permutations,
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
