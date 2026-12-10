"""Monte Carlo operating-characteristic simulation for NFOT-EXP-001.

SYNTHETIC DATA ONLY. This script evaluates a participant-randomized
parallel-group candidate. It does not estimate effects in real learners.

The participant is the randomization and analysis unit. Repeated episodes
improve the precision of each participant's recall proportion; they do not
increase the randomized sample size.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from scipy import stats


@dataclass(frozen=True)
class Scenario:
    n_participants: int = 40
    episodes_per_participant: int = 40
    baseline_recall: float = 0.65
    treatment_risk_difference: float = 0.05
    participant_sd_logit: float = 0.70
    item_sd_logit: float = 0.25
    practice_logit_per_episode: float = 0.005
    episode_missing_rate: float = 0.02
    differential_missingness: float = 0.0
    adherence: float = 1.0
    alpha: float = 0.05
    repetitions: int = 2000
    seed: int = 20261210


def _logit(p: float) -> float:
    return float(np.log(p / (1.0 - p)))


def _expit(x: np.ndarray) -> np.ndarray:
    # Numerically stable logistic transform.
    out = np.empty_like(x, dtype=float)
    positive = x >= 0
    out[positive] = 1.0 / (1.0 + np.exp(-x[positive]))
    ex = np.exp(x[~positive])
    out[~positive] = ex / (1.0 + ex)
    return out


def _validate(s: Scenario) -> None:
    if s.n_participants < 4 or s.n_participants % 2:
        raise ValueError("n_participants must be even and >= 4")
    if s.episodes_per_participant < 2:
        raise ValueError("episodes_per_participant must be >= 2")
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
    if not 0 < s.alpha < 1 or s.repetitions < 1:
        raise ValueError("alpha must be in (0, 1) and repetitions >= 1")
    if not 0 < s.baseline_recall + s.treatment_risk_difference < 1:
        raise ValueError("baseline + treatment risk difference must be in (0, 1)")


def simulate_study(s: Scenario, seed: int | None = None) -> dict:
    """Generate one synthetic parallel-group study and analyse at participant level."""
    _validate(s)
    rng = np.random.default_rng(s.seed if seed is None else seed)
    n, m = s.n_participants, s.episodes_per_participant

    # Exactly balanced participant-level allocation; assignment is fixed.
    group = np.zeros(n, dtype=int)
    group[rng.permutation(n)[: n // 2]] = 1  # 1 = high dispersion

    intercepts = rng.normal(0.0, s.participant_sd_logit, size=n)
    # Each participant encounters an independently randomized order of the same
    # synthetic item pool, preventing item difficulty from being locked to position.
    item_pool = rng.normal(0.0, s.item_sd_logit, size=m)
    item_difficulty = np.vstack([rng.permutation(item_pool) for _ in range(n)])
    baseline_logit = _logit(s.baseline_recall)
    # Convert a target absolute risk difference to a log-odds shift at baseline.
    target = s.baseline_recall + s.treatment_risk_difference
    beta = _logit(target) - baseline_logit
    beta *= s.adherence

    episode_index = np.arange(m, dtype=float)
    trend = s.practice_logit_per_episode * episode_index
    logits = (
        baseline_logit
        + intercepts[:, None]
        + trend[None, :]
        + item_difficulty
        + beta * group[:, None]
    )
    probabilities = _expit(logits)
    # Finite-sample causal contrast for these simulated participant/item effects.
    # This is the correct target for coverage/bias checks in this generated study.
    true_contrast = float(np.mean(
        _expit(logits - beta * group[:, None] + beta)
        - _expit(logits - beta * group[:, None])
    ))
    outcomes = (rng.random((n, m)) < probabilities).astype(float)

    # Missingness is generated at the episode level. The differential component
    # is an explicit stress-test assumption, not a recommended real-world model.
    miss_p = np.full((n, 1), s.episode_missing_rate)
    miss_p += group[:, None] * s.differential_missingness
    missing = rng.random((n, m)) < miss_p
    outcomes[missing] = np.nan

    observed_counts = np.sum(np.isfinite(outcomes), axis=1)
    keep = observed_counts > 0
    participant_means = np.nanmean(outcomes[keep], axis=1)
    kept_groups = group[keep]
    low = participant_means[kept_groups == 0]
    high = participant_means[kept_groups == 1]
    if len(low) < 2 or len(high) < 2:
        return {"estimable": False}

    estimate = float(high.mean() - low.mean())
    # Welch interval/test for the high-minus-low difference.
    v1, v0 = high.var(ddof=1) / len(high), low.var(ddof=1) / len(low)
    se = float(np.sqrt(v1 + v0))
    if se == 0:
        ci = (estimate, estimate)
        p_value = 1.0 if estimate == 0 else 0.0
    else:
        df = (v1 + v0) ** 2 / (
            (v1 ** 2) / (len(high) - 1) + (v0 ** 2) / (len(low) - 1)
        )
        critical = float(stats.t.ppf(1 - s.alpha / 2, df))
        ci = (estimate - critical * se, estimate + critical * se)
        p_value = float(2 * stats.t.sf(abs(estimate / se), df))

    return {
        "estimable": True,
        "estimate": estimate,
        "p_value": p_value,
        "true_effect": true_contrast,
        "ci_low": float(ci[0]),
        "ci_high": float(ci[1]),
        "n_low": int(len(low)),
        "n_high": int(len(high)),
        "missing_episode_rate": float(np.mean(missing)),
    }


def evaluate(s: Scenario) -> dict:
    """Estimate power/Type I error, bias, coverage and Monte Carlo uncertainty."""
    _validate(s)
    rng = np.random.default_rng(s.seed)
    estimates, true_effects, p_values, covered, widths, missing_rates = [], [], [], [], [], []
    failures = 0
    for _ in range(s.repetitions):
        result = simulate_study(s, seed=int(rng.integers(0, 2**32 - 1)))
        if not result["estimable"]:
            failures += 1
            continue
        estimates.append(result["estimate"])
        true_effects.append(result["true_effect"])
        p_values.append(result["p_value"])
        covered.append(result["ci_low"] <= result["true_effect"] <= result["ci_high"])
        widths.append(result["ci_high"] - result["ci_low"])
        missing_rates.append(result["missing_episode_rate"])

    valid = len(estimates)
    if valid == 0:
        raise RuntimeError("No simulated studies were estimable")
    rejection_rate = float(np.mean(np.asarray(p_values) < s.alpha))
    mcse = float(np.sqrt(rejection_rate * (1 - rejection_rate) / valid))
    return {
        "scenario": asdict(s),
        "design": "participant_randomized_parallel_groups",
        "analysis_unit": "participant",
        "estimand": "high-minus-low difference in mean participant recall proportion (ITT regimen effect)",
        "rejection_rate": rejection_rate,
        "rejection_rate_mcse": mcse,
        "power_or_type1_error": rejection_rate,
        "mean_estimate": float(np.mean(estimates)),
        "mean_finite_sample_true_effect": float(np.mean(true_effects)),
        "bias_vs_finite_sample_true_effect": float(np.mean(np.asarray(estimates) - np.asarray(true_effects))),
        "ci_coverage": float(np.mean(covered)),
        "mean_ci_width": float(np.mean(widths)),
        "mean_missing_episode_rate": float(np.mean(missing_rates)),
        "valid_simulations": valid,
        "non_estimable_simulations": failures,
        "status": "SYNTHETIC_SIMULATION_NOT_OBSERVED_DATA",
        "limitations": [
            "This is a simplified logistic data-generating model, not a validated model of human memory.",
            "The item and practice structures are illustrative and require sensitivity analysis.",
            "Differential missingness can bias complete-case participant means.",
            "The risk-difference input calibrates a logit shift at the baseline probability; heterogeneity means the marginal effect differs. Bias and coverage are therefore checked against each simulated study’s finite-sample true effect.",
            "The adherence parameter attenuates the assigned treatment contrast by assumption.",
            "No confirmatory sample size is recommended from an uncalibrated scenario.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-participants", type=int, default=40)
    parser.add_argument("--episodes", type=int, default=40)
    parser.add_argument("--risk-difference", type=float, default=0.05)
    parser.add_argument("--repetitions", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--output", type=Path, default=Path("exp001_parallel_sensitivity.json"))
    args = parser.parse_args()
    scenario = Scenario(
        n_participants=args.n_participants,
        episodes_per_participant=args.episodes,
        treatment_risk_difference=args.risk_difference,
        repetitions=args.repetitions,
        seed=args.seed,
    )
    result = evaluate(scenario)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "design": result["design"],
        "participants": scenario.n_participants,
        "episodes_per_participant": scenario.episodes_per_participant,
        "risk_difference_assumed": scenario.treatment_risk_difference,
        "power_or_type1_error": result["power_or_type1_error"],
        "mcse": result["rejection_rate_mcse"],
        "ci_coverage": result["ci_coverage"],
        "output": str(args.output),
        "status": result["status"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
