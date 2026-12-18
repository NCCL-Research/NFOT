"""Monte Carlo operating-characteristic simulation for NFOT-EXP-001.

SYNTHETIC DATA ONLY. This simulator evaluates the participant-randomized
parallel-group candidate. It does not estimate effects in real learners.

The participant is the randomization and analysis unit. Repeated episodes
improve the precision of each participant's recall proportion; they do not
increase the randomized sample size.

Inference mirrors the current primary analysis: participant-level difference
in mean recall proportions, participant-label randomization test, and
participant bootstrap percentile interval. The current primary analysis
refuses any missing recall outcomes. Accordingly, simulated studies with any
missing recall outcome are marked non-estimable; no missing-data strategy is
silently assumed here.
"""
from __future__ import annotations

import argparse
import json
import math
from numbers import Integral, Real
from collections import Counter
from itertools import combinations
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class Scenario:
    n_participants: int = 40
    episodes_per_participant: int = 40
    baseline_recall: float = 0.65
    treatment_risk_difference: float = 0.05
    participant_sd_logit: float = 0.70
    item_sd_logit: float = 0.25
    practice_logit_per_episode: float = 0.005
    episode_missing_rate: float = 0.0
    differential_missingness: float = 0.0
    adherence: float = 1.0
    alpha: float = 0.05
    repetitions: int = 2000
    randomization_permutations: int = 999
    bootstrap_repetitions: int = 1000
    seed: int = 20261210


def _logit(p: float) -> float:
    return float(np.log(p / (1.0 - p)))


def _expit(x: np.ndarray) -> np.ndarray:
    out = np.empty_like(x, dtype=float)
    positive = x >= 0
    out[positive] = 1.0 / (1.0 + np.exp(-x[positive]))
    ex = np.exp(x[~positive])
    out[~positive] = ex / (1.0 + ex)
    return out


def _validate(s: Scenario) -> None:
    integer_fields = (
        "n_participants", "episodes_per_participant", "repetitions",
        "randomization_permutations", "bootstrap_repetitions", "seed",
    )
    for name in integer_fields:
        value = getattr(s, name)
        if isinstance(value, bool) or not isinstance(value, Integral):
            raise ValueError(f"{name} must be an integer")
        if value < 0:
            raise ValueError(f"{name} must be non-negative")

    numeric_fields = (
        "baseline_recall", "treatment_risk_difference",
        "participant_sd_logit", "item_sd_logit",
        "practice_logit_per_episode", "episode_missing_rate",
        "differential_missingness", "adherence", "alpha",
    )
    for name in numeric_fields:
        value = getattr(s, name)
        if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(float(value)):
            raise ValueError(f"{name} must be a finite number")

    if s.n_participants < 4 or s.n_participants % 2:
        raise ValueError("n_participants must be even and >= 4")
    if s.episodes_per_participant < 2:
        raise ValueError("episodes_per_participant must be >= 2")
    if s.repetitions < 1:
        raise ValueError("repetitions must be >= 1")
    if s.randomization_permutations < 1 or s.bootstrap_repetitions < 1:
        raise ValueError("inference repetitions must be >= 1")
    if not 0 < s.baseline_recall < 1:
        raise ValueError("baseline_recall must be between 0 and 1")
    if s.participant_sd_logit < 0 or s.item_sd_logit < 0:
        raise ValueError("heterogeneity SDs cannot be negative")
    if not 0 <= s.episode_missing_rate < 1:
        raise ValueError("episode_missing_rate must be in [0, 1)")
    if not 0 <= s.differential_missingness < 1:
        raise ValueError("differential_missingness must be in [0, 1)")
    if s.episode_missing_rate + s.differential_missingness >= 1:
        raise ValueError("high-group missingness probability must be below 1")
    if not 0 <= s.adherence <= 1:
        raise ValueError("adherence must be in [0, 1]")
    if not 0 < s.alpha < 1:
        raise ValueError("alpha must be in (0, 1)")
    if not 0 < s.baseline_recall + s.treatment_risk_difference < 1:
        raise ValueError("baseline + treatment risk difference must be in (0, 1)")


def _participant_randomization_p(
    values: np.ndarray, labels: np.ndarray, permutations: int, rng: np.random.Generator
) -> tuple[float, float]:
    """Two-sided participant-label randomization p-value, preserving group sizes."""
    n_high = int(labels.sum())
    observed = float(values[labels == 1].mean() - values[labels == 0].mean())
    null = np.empty(permutations, dtype=float)
    n = len(values)
    for i in range(permutations):
        permuted = np.zeros(n, dtype=bool)
        permuted[rng.choice(n, size=n_high, replace=False)] = True
        null[i] = values[permuted].mean() - values[~permuted].mean()
    p_value = (1 + int(np.sum(np.abs(null) >= abs(observed)))) / (permutations + 1)
    return float(p_value), observed



def exact_participant_randomization_p(
    values: np.ndarray,
    labels: np.ndarray,
    max_assignments: int = 1_000_000,
) -> tuple[float, float]:
    """Enumerate every fixed-size participant assignment for a reference p-value.

    This is intended for small-sample validation of the Monte Carlo
    randomization test, not routine analysis of large studies. The sharp-null
    reference distribution preserves the observed number assigned to each
    group. The returned p-value is the proportion of all allowed assignments
    at least as extreme as the observed absolute difference.
    """
    values = np.asarray(values, dtype=float)
    labels = np.asarray(labels)
    if values.ndim != 1 or labels.ndim != 1 or len(values) != len(labels):
        raise ValueError("values and labels must be one-dimensional arrays of equal length")
    if len(values) < 2 or not np.all(np.isfinite(values)):
        raise ValueError("values must contain at least two finite observations")
    if not np.all(np.isin(labels, (0, 1))):
        raise ValueError("labels must contain only 0 and 1")
    n_high = int(np.sum(labels == 1))
    if n_high == 0 or n_high == len(labels):
        raise ValueError("both assignment groups must be non-empty")
    if isinstance(max_assignments, bool) or not isinstance(max_assignments, Integral) or max_assignments < 1:
        raise ValueError("max_assignments must be a positive integer")

    n = len(values)
    n_assignments = math.comb(n, n_high)
    if n_assignments > max_assignments:
        raise ValueError(
            f"exact enumeration requires {n_assignments} assignments, "
            f"exceeding max_assignments={max_assignments}"
        )

    observed = float(values[labels == 1].mean() - values[labels == 0].mean())
    extreme = 0
    all_indices = np.arange(n)
    for high_indices in combinations(range(n), n_high):
        high_mask = np.zeros(n, dtype=bool)
        high_mask[list(high_indices)] = True
        statistic = float(values[high_mask].mean() - values[~high_mask].mean())
        if abs(statistic) >= abs(observed) - 1e-12:
            extreme += 1
    return float(extreme / n_assignments), observed


def _participant_bootstrap_ci(
    values: np.ndarray, labels: np.ndarray, repetitions: int, alpha: float,
    rng: np.random.Generator,
) -> tuple[float, float]:
    """Percentile bootstrap CI resampling participants separately by assigned group."""
    low = values[labels == 0]
    high = values[labels == 1]
    low_draws = rng.choice(low, size=(repetitions, len(low)), replace=True).mean(axis=1)
    high_draws = rng.choice(high, size=(repetitions, len(high)), replace=True).mean(axis=1)
    differences = high_draws - low_draws
    return (
        float(np.quantile(differences, alpha / 2)),
        float(np.quantile(differences, 1 - alpha / 2)),
    )


def simulate_study(s: Scenario, seed: int | None = None) -> dict:
    """Generate one synthetic study and apply the current primary analysis rules."""
    _validate(s)
    rng = np.random.default_rng(s.seed if seed is None else seed)
    n, m = s.n_participants, s.episodes_per_participant

    # Exactly balanced participant-level allocation; assignment is fixed.
    group = np.zeros(n, dtype=int)
    group[rng.permutation(n)[: n // 2]] = 1  # 1 = high dispersion

    intercepts = rng.normal(0.0, s.participant_sd_logit, size=n)
    item_pool = rng.normal(0.0, s.item_sd_logit, size=m)
    item_difficulty = np.vstack([rng.permutation(item_pool) for _ in range(n)])
    baseline_logit = _logit(s.baseline_recall)
    target = s.baseline_recall + s.treatment_risk_difference
    beta = (_logit(target) - baseline_logit) * s.adherence

    episode_index = np.arange(m, dtype=float)
    trend = s.practice_logit_per_episode * episode_index
    logits = (
        baseline_logit + intercepts[:, None] + trend[None, :]
        + item_difficulty + beta * group[:, None]
    )
    probabilities = _expit(logits)
    # Finite-sample causal contrast for this generated participant/item set.
    untreated_logits = logits - beta * group[:, None]
    true_contrast = float(np.mean(_expit(untreated_logits + beta) - _expit(untreated_logits)))
    outcomes = (rng.random((n, m)) < probabilities).astype(float)

    # Missingness stress test. The additive group component represents
    # differential missingness by randomized group (an observed predictor).
    miss_p = np.full((n, 1), s.episode_missing_rate)
    miss_p += group[:, None] * s.differential_missingness
    missing = rng.random((n, m)) < miss_p
    outcomes[missing] = np.nan
    missing_count = int(missing.sum())
    missing_rate = float(missing.mean())

    # This is the actual current primary-analysis gate: any missing recall
    # outcome causes the analysis to refuse the dataset. Do not quietly switch
    # to available-case participant means inside a power simulation.
    if missing_count:
        return {
            "estimable": False,
            "reason": "missing_recall_outcomes_refused_by_current_primary_analysis",
            "true_effect": true_contrast,
            "missing_episode_rate": missing_rate,
            "participants_with_missing": int(np.any(missing, axis=1).sum()),
            "n_missing": missing_count,
        }

    participant_means = outcomes.mean(axis=1)
    p_value, estimate = _participant_randomization_p(
        participant_means, group, s.randomization_permutations, rng
    )
    ci_low, ci_high = _participant_bootstrap_ci(
        participant_means, group, s.bootstrap_repetitions, s.alpha, rng
    )
    return {
        "estimable": True,
        "reason": None,
        "estimate": estimate,
        "p_value": p_value,
        "true_effect": true_contrast,
        "ci_low": ci_low,
        "ci_high": ci_high,
        "n_low": int(np.sum(group == 0)),
        "n_high": int(np.sum(group == 1)),
        "missing_episode_rate": 0.0,
        "participants_with_missing": 0,
        "n_missing": 0,
    }


def evaluate(s: Scenario) -> dict:
    """Estimate inference performance and the probability analysis is possible."""
    _validate(s)
    rng = np.random.default_rng(s.seed)
    estimates, true_effects, p_values, covered, widths = [], [], [], [], []
    failures: Counter[str] = Counter()
    missing_rates, missing_participants = [], []

    for _ in range(s.repetitions):
        result = simulate_study(s, seed=int(rng.integers(0, 2**32 - 1)))
        missing_rates.append(result["missing_episode_rate"])
        missing_participants.append(result["participants_with_missing"])
        if not result["estimable"]:
            failures[result["reason"]] += 1
            continue
        estimates.append(result["estimate"])
        true_effects.append(result["true_effect"])
        p_values.append(result["p_value"])
        covered.append(result["ci_low"] <= result["true_effect"] <= result["ci_high"])
        widths.append(result["ci_high"] - result["ci_low"])

    valid = len(estimates)
    availability = valid / s.repetitions
    result = {
        "scenario": asdict(s),
        "design": "participant_randomized_parallel_groups",
        "analysis_unit": "participant",
        "estimand": "high-minus-low difference in mean participant recall proportion (ITT regimen effect)",
        "inference": {
            "test": "two-sided participant-label randomization test preserving assigned group sizes",
            "interval": "participant bootstrap percentile interval, resampling participants within assigned group",
            "matches_current_primary_analysis": True,
        },
        "analysis_availability_rate": availability,
        "analysis_availability_mcse": float(
            np.sqrt(availability * (1 - availability) / s.repetitions)
        ),
        "estimable_simulations": valid,
        "non_estimable_simulations": s.repetitions - valid,
        "non_estimable_reasons": dict(failures),
        "mean_simulated_episode_missing_rate": float(np.mean(missing_rates)),
        "mean_participants_with_any_missing": float(np.mean(missing_participants)),
        "status": "SYNTHETIC_SIMULATION_NOT_OBSERVED_DATA",
        "limitations": [
            "This is a simplified logistic data-generating model, not a validated model of human memory.",
            "The item and practice structures are illustrative and require sensitivity analysis.",
            "The current primary analysis refuses any missing recall outcome; scenarios with missingness therefore report analysis availability, not power under an assumed missing-data remedy.",
            "Differential missingness by assigned group is a stress-test assumption, not a proposed data-collection mechanism.",
            "The risk-difference input calibrates a logit shift at baseline; heterogeneity means the marginal effect differs.",
            "The adherence parameter attenuates the assigned treatment contrast by assumption.",
            "No confirmatory sample size is recommended from an uncalibrated scenario.",
        ],
    }
    if valid:
        rejection_rate = float(np.mean(np.asarray(p_values) < s.alpha))
        estimation_errors = np.asarray(estimates) - np.asarray(true_effects)
        mean_estimate = float(np.mean(estimates))
        mean_true_effect = float(np.mean(true_effects))
        mean_ci_width = float(np.mean(widths))
        result.update({
            "rejection_rate_among_estimable": rejection_rate,
            "rejection_rate_mcse": float(np.sqrt(rejection_rate * (1 - rejection_rate) / valid)),
            "nominal_alpha": float(s.alpha),
            "bootstrap_ci_nominal_coverage": float(1 - s.alpha),
            "bootstrap_ci_coverage_mcse": float(
                np.sqrt(float(np.mean(covered)) * (1 - float(np.mean(covered))) / valid)
            ),
            "power_or_type1_error_among_estimable": rejection_rate,
            "mean_estimate": mean_estimate,
            "mean_estimate_mcse": (
                float(np.std(estimates, ddof=1) / np.sqrt(valid)) if valid > 1 else None
            ),
            "mean_finite_sample_true_effect": mean_true_effect,
            "bias_vs_finite_sample_true_effect": float(np.mean(estimation_errors)),
            "bias_mcse": (
                float(np.std(estimation_errors, ddof=1) / np.sqrt(valid)) if valid > 1 else None
            ),
            "root_mean_squared_error": float(np.sqrt(np.mean(estimation_errors ** 2))),
            "bootstrap_ci_coverage_among_estimable": float(np.mean(covered)),
            "mean_bootstrap_ci_width": mean_ci_width,
            "mean_bootstrap_ci_width_mcse": (
                float(np.std(widths, ddof=1) / np.sqrt(valid)) if valid > 1 else None
            ),
        })
    else:
        result.update({
            "rejection_rate_among_estimable": None,
            "rejection_rate_mcse": None,
            "nominal_alpha": float(s.alpha),
            "bootstrap_ci_nominal_coverage": float(1 - s.alpha),
            "bootstrap_ci_coverage_mcse": None,
            "power_or_type1_error_among_estimable": None,
            "mean_estimate": None,
            "mean_estimate_mcse": None,
            "mean_finite_sample_true_effect": None,
            "bias_vs_finite_sample_true_effect": None,
            "bias_mcse": None,
            "root_mean_squared_error": None,
            "bootstrap_ci_coverage_among_estimable": None,
            "mean_bootstrap_ci_width": None,
            "mean_bootstrap_ci_width_mcse": None,
        })
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-participants", type=int, default=40)
    parser.add_argument("--episodes", type=int, default=40)
    parser.add_argument("--risk-difference", type=float, default=0.05)
    parser.add_argument("--episode-missing-rate", type=float, default=0.0)
    parser.add_argument("--differential-missingness", type=float, default=0.0)
    parser.add_argument("--repetitions", type=int, default=2000)
    parser.add_argument("--randomization-permutations", type=int, default=999)
    parser.add_argument("--bootstrap-repetitions", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--output", type=Path, default=Path("exp001_parallel_sensitivity.json"))
    args = parser.parse_args()
    scenario = Scenario(
        n_participants=args.n_participants,
        episodes_per_participant=args.episodes,
        treatment_risk_difference=args.risk_difference,
        episode_missing_rate=args.episode_missing_rate,
        differential_missingness=args.differential_missingness,
        repetitions=args.repetitions,
        randomization_permutations=args.randomization_permutations,
        bootstrap_repetitions=args.bootstrap_repetitions,
        seed=args.seed,
    )
    result = evaluate(scenario)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "design": result["design"],
        "participants": scenario.n_participants,
        "episodes_per_participant": scenario.episodes_per_participant,
        "risk_difference_assumed": scenario.treatment_risk_difference,
        "analysis_availability_rate": result["analysis_availability_rate"],
        "analysis_availability_mcse": result["analysis_availability_mcse"],
        "rejection_rate_among_estimable": result["rejection_rate_among_estimable"],
        "rejection_rate_mcse": result["rejection_rate_mcse"],
        "bootstrap_ci_coverage_among_estimable": result["bootstrap_ci_coverage_among_estimable"],
        "bootstrap_ci_coverage_mcse": result["bootstrap_ci_coverage_mcse"],
        "bias_vs_finite_sample_true_effect": result["bias_vs_finite_sample_true_effect"],
        "bias_mcse": result["bias_mcse"],
        "root_mean_squared_error": result["root_mean_squared_error"],
        "mean_bootstrap_ci_width": result["mean_bootstrap_ci_width"],
        "mean_bootstrap_ci_width_mcse": result["mean_bootstrap_ci_width_mcse"],
        "output": str(args.output),
        "status": result["status"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
