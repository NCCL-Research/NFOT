"""Leakage-aware synthetic benchmark for NFOT v8 H3.

This module evaluates whether prespecified summaries of *past* post-decision
feedback delays add predictive information in controlled synthetic worlds.
It is a software/method benchmark, not evidence of a human NFOT effect.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
import math
from pathlib import Path
from typing import Iterable

import numpy as np


FEATURE_NAMES = {
    "M0": ("difficulty", "trial_position"),
    "M1": ("difficulty", "trial_position", "history_mean"),
    "M2": (
        "difficulty", "trial_position", "history_mean",
        "history_sd", "history_lag1",
    ),
}


@dataclass(frozen=True)
class BenchmarkConfig:
    seed: int = 20261223
    participants: int = 60
    trials_per_participant: int = 120
    history_window: int = 12
    folds: int = 5
    target_mean_delay: float = 2.0
    low_delay: float = 1.9
    high_delay: float = 2.1
    high_variability_low: float = 0.5
    high_variability_high: float = 3.5
    effect_size: float = 0.8
    l2: float = 0.05
    iterations: int = 1200
    learning_rate: float = 0.08

    def validate(self) -> None:
        if self.participants < self.folds or self.folds < 2:
            raise ValueError("participants must be >= folds >= 2")
        if self.trials_per_participant <= self.history_window:
            raise ValueError("trials_per_participant must exceed history_window")
        if self.history_window < 3:
            raise ValueError("history_window must be at least 3")

        delay_values = (
            self.target_mean_delay,
            self.low_delay,
            self.high_delay,
            self.high_variability_low,
            self.high_variability_high,
        )
        if not all(math.isfinite(value) for value in delay_values):
            raise ValueError("all delay parameters must be finite")
        if any(value <= 0 for value in delay_values):
            raise ValueError("all delay parameters must be positive")
        if self.low_delay >= self.high_delay:
            raise ValueError("low_delay must be less than high_delay")
        if self.high_variability_low >= self.high_variability_high:
            raise ValueError(
                "high_variability_low must be less than high_variability_high"
            )

        # The variability contrast is intended to change dispersion, not mean.
        # Keep both low- and high-variability schedules centered on the same
        # prespecified target; otherwise a custom config silently confounds them.
        for label, low, high in (
            ("low-variability", self.low_delay, self.high_delay),
            (
                "high-variability",
                self.high_variability_low,
                self.high_variability_high,
            ),
        ):
            schedule_mean = (low + high) / 2.0
            if not math.isclose(
                schedule_mean, self.target_mean_delay, rel_tol=0.0, abs_tol=1e-9
            ):
                raise ValueError(
                    f"{label} delays must be centered on target_mean_delay"
                )

        if not math.isfinite(self.effect_size):
            raise ValueError("effect_size must be finite")
        if not math.isfinite(self.l2) or self.l2 < 0:
            raise ValueError("L2 must be finite and non-negative")
        if not math.isfinite(self.learning_rate) or self.learning_rate <= 0:
            raise ValueError("learning_rate must be finite and positive")
        if self.iterations < 1:
            raise ValueError("iterations must be positive")


def _past_delay_features(delays: np.ndarray, current_index: int, window: int) -> tuple[float, float, float]:
    """Summarize only delays strictly before the outcome's trial index."""
    if current_index < window or current_index > len(delays):
        raise ValueError("current_index must have at least window prior delays")
    history = np.asarray(delays[current_index - window:current_index], dtype=float)
    if history.size != window:
        raise ValueError("insufficient history")
    sd = float(np.std(history, ddof=0))
    if sd == 0.0:
        lag1 = 0.0
    else:
        left, right = history[:-1], history[1:]
        if np.std(left) == 0.0 or np.std(right) == 0.0:
            lag1 = 0.0
        else:
            lag1 = float(np.corrcoef(left, right)[0, 1])
            if not math.isfinite(lag1):
                lag1 = 0.0
    return float(np.mean(history)), sd, lag1


def simulate_dataset(config: BenchmarkConfig, scenario: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return X by model, labels, and participant IDs for one synthetic world.

    Scenarios: null, mean, variability, sequence. The outcome for trial t
    depends on delays from trials strictly before t, never the current delay.
    """
    config.validate()
    if scenario not in {"null", "mean", "variability", "sequence"}:
        raise ValueError("unknown scenario")
    rng = np.random.default_rng(config.seed)
    rows: dict[str, list[list[float]]] = {name: [] for name in FEATURE_NAMES}
    labels: list[int] = []
    groups: list[int] = []

    for participant in range(config.participants):
        participant_intercept = rng.normal(0.0, 0.45)
        difficulty = rng.normal(0.0, 0.8, config.trials_per_participant)
        # Construct controlled timing histories. Mean and variability scenarios
        # vary across participants so held-out-participant prediction is possible.
        if scenario == "mean":
            participant_shift = rng.choice([-0.45, 0.45])
            delays = rng.choice(
                [config.low_delay, config.high_delay],
                config.trials_per_participant,
            ).astype(float) + participant_shift
        elif scenario == "sequence":
            state = int(rng.integers(0, 2))
            states = []
            for _ in range(config.trials_per_participant):
                if rng.random() > 0.85:
                    state = 1 - state
                states.append(state)
            delays = np.where(
                np.asarray(states) == 0,
                config.high_variability_low,
                config.high_variability_high,
            ).astype(float)
        else:
            high_variability_group = (participant % 2 == 1)
            if high_variability_group:
                delays = rng.choice(
                    [config.high_variability_low, config.high_variability_high],
                    config.trials_per_participant,
                ).astype(float)
            else:
                delays = rng.choice(
                    [config.low_delay, config.high_delay],
                    config.trials_per_participant,
                ).astype(float)

        for trial in range(config.history_window, config.trials_per_participant):
            mean_d, sd_d, lag1_d = _past_delay_features(delays, trial, config.history_window)
            position = trial / max(1, config.trials_per_participant - 1)
            # Baseline task effects are present in every synthetic world.
            eta = -0.15 + participant_intercept - 0.65 * difficulty[trial] + 0.25 * position
            if scenario == "mean":
                eta += config.effect_size * (mean_d - config.target_mean_delay)
            elif scenario == "variability":
                eta += config.effect_size * (sd_d - 0.1)
            elif scenario == "sequence":
                eta += config.effect_size * lag1_d
            probability = 1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, eta))))
            outcome = int(rng.random() < probability)

            features = {
                "M0": [float(difficulty[trial]), position],
                "M1": [float(difficulty[trial]), position, mean_d],
                "M2": [float(difficulty[trial]), position, mean_d, sd_d, lag1_d],
            }
            for model, values in features.items():
                rows[model].append(values)
            labels.append(outcome)
            groups.append(participant)

    return (
        {key: np.asarray(value, dtype=float) for key, value in rows.items()},
        np.asarray(labels, dtype=int),
        np.asarray(groups, dtype=int),
    )


def _fit_logistic(x: np.ndarray, y: np.ndarray, l2: float, iterations: int, learning_rate: float):
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    scale[scale < 1e-10] = 1.0
    z = (x - mean) / scale
    z = np.column_stack([np.ones(len(z)), z])
    beta = np.zeros(z.shape[1], dtype=float)
    penalty = np.ones_like(beta)
    penalty[0] = 0.0
    for _ in range(iterations):
        logits = np.clip(z @ beta, -30, 30)
        p = 1.0 / (1.0 + np.exp(-logits))
        gradient = (z.T @ (p - y)) / len(y) + l2 * penalty * beta
        beta -= learning_rate * gradient
    return beta, mean, scale


def _predict(x: np.ndarray, fitted) -> np.ndarray:
    beta, mean, scale = fitted
    z = (x - mean) / scale
    z = np.column_stack([np.ones(len(z)), z])
    logits = np.clip(z @ beta, -30, 30)
    return 1.0 / (1.0 + np.exp(-logits))


def _metrics(y: np.ndarray, p: np.ndarray) -> dict[str, float]:
    eps = 1e-12
    p = np.clip(p, eps, 1 - eps)
    brier = float(np.mean((p - y) ** 2))
    log_loss = float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))
    # Rank-based AUC; average ranks handle ties.
    order = np.argsort(p)
    ranks = np.empty(len(p), dtype=float)
    sorted_p = p[order]
    i = 0
    while i < len(p):
        j = i + 1
        while j < len(p) and sorted_p[j] == sorted_p[i]:
            j += 1
        ranks[order[i:j]] = (i + 1 + j) / 2.0
        i = j
    positives = int(y.sum())
    negatives = len(y) - positives
    auc = float("nan") if positives == 0 or negatives == 0 else float(
        (ranks[y == 1].sum() - positives * (positives + 1) / 2) / (positives * negatives)
    )
    return {"auc": auc, "brier": brier, "log_loss": log_loss}


def evaluate_benchmark(config: BenchmarkConfig, scenario: str) -> dict:
    """Evaluate M0/M1/M2 with deterministic participant-grouped cross-validation."""
    features, y, groups = simulate_dataset(config, scenario)
    unique_groups = np.unique(groups)
    rng = np.random.default_rng(config.seed + 17)
    shuffled = rng.permutation(unique_groups)
    fold_groups = np.array_split(shuffled, config.folds)
    predictions = {name: np.full(len(y), np.nan) for name in FEATURE_NAMES}
    fold_ids = np.full(len(y), -1, dtype=int)

    for fold, held_groups in enumerate(fold_groups):
        test = np.isin(groups, held_groups)
        train = ~test
        fold_ids[test] = fold
        for model in FEATURE_NAMES:
            fitted = _fit_logistic(
                features[model][train], y[train], config.l2,
                config.iterations, config.learning_rate,
            )
            predictions[model][test] = _predict(features[model][test], fitted)

    results = {}
    for model in FEATURE_NAMES:
        if np.isnan(predictions[model]).any():
            raise RuntimeError("cross-validation left rows without predictions")
        results[model] = _metrics(y, predictions[model])
    return {
        "scenario": scenario,
        "seed": config.seed,
        "participants": config.participants,
        "trials_per_participant": config.trials_per_participant,
        "history_window": config.history_window,
        "folds": config.folds,
        "features": {key: list(value) for key, value in FEATURE_NAMES.items()},
        "metrics": results,
        "n_observations": int(len(y)),
        "n_positive": int(y.sum()),
        "n_negative": int((1 - y).sum()),
        "split_unit": "participant",
        "interpretation": "synthetic method-validation only; not human or biological evidence",
    }


def run_benchmark_suite(config: BenchmarkConfig | None = None, replicates: int = 10) -> list[dict]:
    """Run all synthetic worlds over independent deterministic seed replicates."""
    config = config or BenchmarkConfig()
    if replicates < 1:
        raise ValueError("replicates must be at least one")
    results = []
    for replicate in range(replicates):
        replicate_config = BenchmarkConfig(
            seed=config.seed + replicate,
            participants=config.participants,
            trials_per_participant=config.trials_per_participant,
            history_window=config.history_window,
            folds=config.folds,
            target_mean_delay=config.target_mean_delay,
            low_delay=config.low_delay,
            high_delay=config.high_delay,
            high_variability_low=config.high_variability_low,
            high_variability_high=config.high_variability_high,
            effect_size=config.effect_size,
            l2=config.l2,
            iterations=config.iterations,
            learning_rate=config.learning_rate,
        )
        for scenario in ("null", "mean", "variability", "sequence"):
            result = evaluate_benchmark(replicate_config, scenario)
            result["replicate"] = replicate
            results.append(result)
    return results


def summarize_replicates(results: Iterable[dict]) -> dict:
    """Summarize Monte Carlo variation across independent synthetic seeds."""
    grouped: dict[tuple[str, str], list[dict[str, float]]] = {}
    for result in results:
        for model, metrics in result["metrics"].items():
            grouped.setdefault((result["scenario"], model), []).append(metrics)
    summary = {}
    for (scenario, model), records in sorted(grouped.items()):
        summary.setdefault(scenario, {})[model] = {}
        for metric in ("auc", "brier", "log_loss"):
            values = np.asarray([record[metric] for record in records], dtype=float)
            mean = float(np.mean(values))
            sd = float(np.std(values, ddof=1)) if len(values) > 1 else 0.0
            half_width = 1.96 * sd / math.sqrt(len(values)) if len(values) > 1 else 0.0
            summary[scenario][model][metric] = {
                "mean": mean,
                "sd_across_seeds": sd,
                "monte_carlo_95_interval": [mean - half_width, mean + half_width],
                "n_seeds": int(len(values)),
            }
    return summary


def write_results(results: Iterable[dict], output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(list(results), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path
