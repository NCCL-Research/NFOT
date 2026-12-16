"""Stress-test participant-level randomization inference under weak nulls.

The primary estimand is an average participant-level treatment effect. A
permutation test based on the unstudentized difference in means is exact for
the sharp null, but that is stronger than a zero average effect when treatment
effects vary across participants. This simulation compares unstudentized and
studentized permutation statistics under both null structures.

All generated data are synthetic. This is a diagnostic, not empirical evidence
or a sample-size recommendation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def _welch_statistic(values: np.ndarray, labels: np.ndarray) -> np.ndarray:
    """Welch-studentized high-minus-low difference; labels may be 1D or 2D."""
    labels = np.asarray(labels, dtype=np.int8)
    n_high = labels.sum(axis=-1)
    n_total = values.shape[-1]
    n_low = n_total - n_high
    high_sum = labels @ values
    low_sum = values.sum() - high_sum
    high_mean = high_sum / n_high
    low_mean = low_sum / n_low
    high_sq = labels @ np.square(values)
    low_sq = np.square(values).sum() - high_sq
    high_var = np.maximum((high_sq - high_sum**2 / n_high) / (n_high - 1), 0)
    low_var = np.maximum((low_sq - low_sum**2 / n_low) / (n_low - 1), 0)
    se = np.sqrt(high_var / n_high + low_var / n_low)
    difference = high_mean - low_mean
    return np.divide(difference, se, out=np.zeros_like(difference), where=se > 0)


def _permutation_p(
    values: np.ndarray,
    observed_labels: np.ndarray,
    permutation_labels: np.ndarray,
    studentized: bool,
) -> float:
    observed = (
        _welch_statistic(values, observed_labels)
        if studentized
        else values[observed_labels == 1].mean() - values[observed_labels == 0].mean()
    )
    if studentized:
        null = _welch_statistic(values, permutation_labels)
    else:
        n_high = int(observed_labels.sum())
        high_sum = permutation_labels @ values
        null = high_sum / n_high - (values.sum() - high_sum) / (len(values) - n_high)
    return float((1 + np.sum(np.abs(null) >= abs(observed))) / (len(null) + 1))


def simulate_null_calibration(
    n_participants: int = 24,
    trials_per_participant: int = 20,
    n_simulations: int = 1000,
    n_permutations: int = 999,
    heterogeneity: float = 0.0,
    alpha: float = 0.05,
    seed: int = 20261216,
) -> dict:
    """Estimate rejection rates under a sharp or mean-zero heterogeneous null.

    heterogeneity=0 gives the sharp null. Values in (0, 1] create participant-
    varying probability-scale treatment effects whose mean is exactly zero
    within each synthetic study. Baseline probabilities stay in [0.25, 0.75],
    and the maximum absolute individual effect is at most 0.20.
    """
    if n_participants < 8 or n_participants % 2:
        raise ValueError("n_participants must be even and >= 8")
    if trials_per_participant < 2:
        raise ValueError("trials_per_participant must be >= 2")
    if n_simulations < 100 or n_permutations < 99:
        raise ValueError("n_simulations >= 100 and n_permutations >= 99 required")
    if not 0 <= heterogeneity <= 1:
        raise ValueError("heterogeneity must be between 0 and 1")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be between 0 and 1")

    rng = np.random.default_rng(seed)
    n_high = n_participants // 2
    permutations = np.zeros((n_permutations, n_participants), dtype=np.int8)
    for row in range(n_permutations):
        permutations[row, rng.choice(n_participants, n_high, replace=False)] = 1

    reject_raw = 0
    reject_studentized = 0
    for _ in range(n_simulations):
        baseline = 0.25 + 0.5 * rng.beta(4, 4, size=n_participants)
        raw_effect = rng.normal(size=n_participants)
        raw_effect -= raw_effect.mean()
        scale = np.max(np.abs(raw_effect))
        effects = (
            np.zeros(n_participants)
            if heterogeneity == 0 or scale == 0
            else heterogeneity * 0.20 * raw_effect / scale
        )
        labels = np.zeros(n_participants, dtype=np.int8)
        labels[rng.choice(n_participants, n_high, replace=False)] = 1
        probabilities = baseline + labels * effects
        outcomes = rng.binomial(trials_per_participant, probabilities) / trials_per_participant

        p_raw = _permutation_p(outcomes, labels, permutations, studentized=False)
        p_studentized = _permutation_p(outcomes, labels, permutations, studentized=True)
        reject_raw += p_raw < alpha
        reject_studentized += p_studentized < alpha

    raw_rate = reject_raw / n_simulations
    studentized_rate = reject_studentized / n_simulations
    return {
        "design": "participant_randomized_1_to_1_parallel_groups",
        "null_structure": "sharp_null" if heterogeneity == 0 else "zero_average_effect_with_heterogeneity",
        "n_participants": n_participants,
        "trials_per_participant": trials_per_participant,
        "n_simulations": n_simulations,
        "n_permutations": n_permutations,
        "heterogeneity_parameter": heterogeneity,
        "mean_individual_treatment_effect_within_each_study": 0.0,
        "alpha": alpha,
        "unstudentized_difference_rejection_rate": raw_rate,
        "unstudentized_monte_carlo_se": float(np.sqrt(raw_rate * (1 - raw_rate) / n_simulations)),
        "studentized_welch_statistic_rejection_rate": studentized_rate,
        "studentized_monte_carlo_se": float(np.sqrt(studentized_rate * (1 - studentized_rate) / n_simulations)),
        "seed": seed,
        "interpretation": (
            "Synthetic operating-characteristic diagnostic only. Compare both "
            "statistics across repeated scenarios; do not infer real-world effects."
        ),
    }


def simulate_heterogeneity_grid(
    heterogeneity_levels: tuple[float, ...] = (0.0, 0.25, 0.5, 0.75, 1.0),
    *,
    n_participants: int = 24,
    trials_per_participant: int = 20,
    n_simulations: int = 1000,
    n_permutations: int = 999,
    alpha: float = 0.05,
    seed: int = 20261216,
) -> dict:
    """Run the same calibration design across a prespecified heterogeneity grid.

    Each level receives a deterministic, distinct seed. Results remain
    synthetic operating-characteristic diagnostics, not empirical findings.
    """
    if not heterogeneity_levels:
        raise ValueError("heterogeneity_levels must not be empty")
    if len(set(heterogeneity_levels)) != len(heterogeneity_levels):
        raise ValueError("heterogeneity_levels must be unique")

    scenarios = [
        simulate_null_calibration(
            n_participants=n_participants,
            trials_per_participant=trials_per_participant,
            n_simulations=n_simulations,
            n_permutations=n_permutations,
            heterogeneity=level,
            alpha=alpha,
            seed=seed + index,
        )
        for index, level in enumerate(heterogeneity_levels)
    ]
    return {
        "diagnostic": "weak_null_heterogeneity_grid",
        "synthetic_only": True,
        "scenario_count": len(scenarios),
        "scenarios": scenarios,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--participants", type=int, default=24)
    parser.add_argument("--trials-per-participant", type=int, default=20)
    parser.add_argument("--simulations", type=int, default=1000)
    parser.add_argument("--permutations", type=int, default=999)
    parser.add_argument("--heterogeneity", type=float, default=0.0)
    parser.add_argument(
        "--heterogeneity-grid",
        action="store_true",
        help="Run heterogeneity levels 0, .25, .5, .75, and 1 in one report.",
    )
    parser.add_argument("--seed", type=int, default=20261216)
    parser.add_argument("--output", type=Path, default=Path("nfot_null_calibration.json"))
    args = parser.parse_args()

    common = dict(
        n_participants=args.participants,
        trials_per_participant=args.trials_per_participant,
        n_simulations=args.simulations,
        n_permutations=args.permutations,
        seed=args.seed,
    )
    result = (
        simulate_heterogeneity_grid(**common)
        if args.heterogeneity_grid
        else simulate_null_calibration(heterogeneity=args.heterogeneity, **common)
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
