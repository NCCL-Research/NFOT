"""Feature ablation for the synthetic NFOT timing-history benchmark.

Compares mean-only, mean+variability, mean+sequence, and combined histories.
This is synthetic method-validation only; it is not evidence of a human effect.
"""
from __future__ import annotations

from dataclasses import replace
from typing import Iterable

import numpy as np

from .benchmark import (
    BenchmarkConfig,
    _fit_logistic,
    _metrics,
    _predict,
    simulate_dataset,
)

ABLATION_FEATURES = {
    "M0": ("difficulty", "trial_position"),
    "M1_MEAN": ("difficulty", "trial_position", "history_mean"),
    "M2_SD": (
        "difficulty", "trial_position", "history_mean", "history_sd",
    ),
    "M2_LAG1": (
        "difficulty", "trial_position", "history_mean", "history_lag1",
    ),
    "M2_FULL": (
        "difficulty", "trial_position", "history_mean",
        "history_sd", "history_lag1",
    ),
}


def _ablation_matrices(features: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Build nested ablation matrices from the canonical benchmark features."""
    m0 = features["M0"]
    m1 = features["M1"]
    m2 = features["M2"]
    # Canonical columns: difficulty, position, mean, SD, lag-1.
    return {
        "M0": m0,
        "M1_MEAN": m1,
        "M2_SD": m2[:, :4],
        "M2_LAG1": m2[:, [0, 1, 2, 4]],
        "M2_FULL": m2,
    }


def evaluate_ablation(
    config: BenchmarkConfig,
    scenario: str,
) -> dict:
    """Evaluate feature ablations using identical participant-grouped folds."""
    features, y, groups = simulate_dataset(config, scenario)
    matrices = _ablation_matrices(features)
    rng = np.random.default_rng(config.seed + 17)
    shuffled = rng.permutation(np.unique(groups))
    folds = np.array_split(shuffled, config.folds)
    predictions = {name: np.full(len(y), np.nan) for name in ABLATION_FEATURES}

    for held_groups in folds:
        test = np.isin(groups, held_groups)
        train = ~test
        for model, x in matrices.items():
            fitted = _fit_logistic(
                x[train], y[train], config.l2,
                config.iterations, config.learning_rate,
            )
            predictions[model][test] = _predict(x[test], fitted)

    results = {}
    for model, predicted in predictions.items():
        if np.isnan(predicted).any():
            raise RuntimeError(f"cross-validation left rows without predictions for {model}")
        results[model] = _metrics(y, predicted)

    return {
        "scenario": scenario,
        "seed": config.seed,
        "participants": config.participants,
        "trials_per_participant": config.trials_per_participant,
        "history_window": config.history_window,
        "folds": config.folds,
        "models": ABLATION_FEATURES,
        "metrics": results,
        "n_observations": int(len(y)),
        "split_unit": "participant",
        "interpretation": "synthetic feature ablation only; not human or biological evidence",
    }


def run_ablation_suite(
    config: BenchmarkConfig | None = None,
    replicates: int = 10,
) -> list[dict]:
    """Run all four synthetic scenarios across deterministic seed replicates."""
    config = config or BenchmarkConfig()
    if replicates < 1:
        raise ValueError("replicates must be at least one")
    records = []
    for replicate in range(replicates):
        replicate_config = replace(config, seed=config.seed + replicate)
        for scenario in ("null", "mean", "variability", "sequence"):
            record = evaluate_ablation(replicate_config, scenario)
            record["replicate"] = replicate
            records.append(record)
    return records


def summarize_ablation(records: Iterable[dict]) -> dict:
    """Summarize metrics and paired differences against the mean-only model."""
    records = list(records)
    grouped: dict[tuple[str, str], list[dict]] = {}
    for record in records:
        for model, metrics in record["metrics"].items():
            grouped.setdefault((record["scenario"], model), []).append(metrics)

    summary = {}
    for scenario in ("null", "mean", "variability", "sequence"):
        summary[scenario] = {}
        for model in ABLATION_FEATURES:
            runs = grouped.get((scenario, model), [])
            summary[scenario][model] = {}
            for metric in ("auc", "brier", "log_loss"):
                values = np.asarray([run[metric] for run in runs], dtype=float)
                mean = float(np.mean(values))
                sd = float(np.std(values, ddof=1)) if len(values) > 1 else 0.0
                half_width = 1.96 * sd / np.sqrt(len(values)) if len(values) > 1 else 0.0
                summary[scenario][model][metric] = {
                    "mean": mean,
                    "sd_across_seeds": sd,
                    "monte_carlo_95_interval": [mean - half_width, mean + half_width],
                    "n_seeds": int(len(values)),
                }

        summary[scenario]["paired_deltas_vs_M1_MEAN"] = {}
        for model in ("M2_SD", "M2_LAG1", "M2_FULL"):
            model_records = [
                record for record in records if record["scenario"] == scenario
            ]
            deltas = {}
            for metric in ("auc", "brier", "log_loss"):
                values = np.asarray([
                    record["metrics"][model][metric]
                    - record["metrics"]["M1_MEAN"][metric]
                    for record in model_records
                ], dtype=float)
                deltas[metric] = {
                    "mean": float(np.mean(values)),
                    "sd_across_seeds": float(np.std(values, ddof=1)) if len(values) > 1 else 0.0,
                }
            summary[scenario]["paired_deltas_vs_M1_MEAN"][model] = deltas

    return {
        "evidence_class": "synthetic feature ablation only",
        "n_runs": len(records),
        "summary": summary,
    }


def write_ablation(records: list[dict], output_path: str) -> None:
    import json
    from pathlib import Path

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"run_records": records, "summary": summarize_ablation(records)}
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20270102)
    parser.add_argument("--replicates", type=int, default=10)
    parser.add_argument("--output", default="outputs/nfot_h3_feature_ablation.json")
    args = parser.parse_args()
    config = BenchmarkConfig(seed=args.seed)
    records = run_ablation_suite(config, replicates=args.replicates)
    write_ablation(records, args.output)
    print(f"Wrote {len(records)} synthetic ablation runs to {args.output}")


if __name__ == "__main__":
    main()
