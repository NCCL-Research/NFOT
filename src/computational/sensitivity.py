"""Sensitivity grid for the synthetic NFOT H3 reference benchmark.

This is a stress-test of the evaluation pipeline under selected sample sizes,
effect magnitudes, and history windows. It is not an empirical NFOT test.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable

import numpy as np

from .benchmark import BenchmarkConfig, evaluate_benchmark


def run_sensitivity_grid(
    *,
    base_seed: int = 20261240,
    participant_counts: tuple[int, ...] = (30, 60),
    effect_sizes: tuple[float, ...] = (0.4, 0.8),
    history_windows: tuple[int, ...] = (6, 12),
    replicates: int = 3,
    iterations: int = 400,
) -> list[dict]:
    """Run a prespecified factorial sensitivity grid over synthetic worlds."""
    if not isinstance(base_seed, int):
        raise ValueError("base_seed must be an integer")
    if not isinstance(replicates, int) or replicates < 1:
        raise ValueError("replicates must be a positive integer")
    if not isinstance(iterations, int) or iterations < 1:
        raise ValueError("iterations must be a positive integer")
    if not participant_counts or not effect_sizes or not history_windows:
        raise ValueError("sensitivity dimensions must be non-empty")
    if any(n < 5 for n in participant_counts):
        raise ValueError("participant counts must be at least five")
    if any(not np.isfinite(effect) for effect in effect_sizes):
        raise ValueError("effect sizes must be finite")
    if any(effect < 0 for effect in effect_sizes):
        raise ValueError("effect sizes must be non-negative")
    if any(window < 3 for window in history_windows):
        raise ValueError("history windows must be at least three")
    if iterations < 1:
        raise ValueError("iterations must be positive")

    records: list[dict] = []
    config_index = 0
    for participants in participant_counts:
        for effect_size in effect_sizes:
            for window in history_windows:
                config_index += 1
                trials = max(72, window * 6)
                for replicate in range(replicates):
                    config = BenchmarkConfig(
                        seed=base_seed + replicate,
                        participants=participants,
                        trials_per_participant=trials,
                        history_window=window,
                        folds=5 if participants >= 5 else participants,
                        effect_size=effect_size,
                        iterations=iterations,
                    )
                    for scenario in ("null", "mean", "variability", "sequence"):
                        result = evaluate_benchmark(config, scenario)
                        result["sensitivity"] = {
                            "config_index": config_index,
                            "participants": participants,
                            "trials_per_participant": trials,
                            "effect_size": effect_size,
                            "history_window": window,
                            "replicate": replicate,
                            "base_seed": base_seed,
                            "iterations": iterations,
                        }
                        records.append(result)
    return records


def summarize_sensitivity(records: Iterable[dict]) -> dict:
    """Summarize performance and paired model deltas within each grid cell."""
    grouped: dict[tuple, list[dict]] = {}
    for record in records:
        s = record["sensitivity"]
        key = (
            record["scenario"], s["participants"], s["effect_size"],
            s["history_window"], s["trials_per_participant"],
        )
        grouped.setdefault(key, []).append(record)

    summary: list[dict] = []
    for key, runs in sorted(grouped.items()):
        scenario, participants, effect_size, window, trials = key
        cell = {
            "scenario": scenario,
            "participants": participants,
            "effect_size": effect_size,
            "history_window": window,
            "trials_per_participant": trials,
            "replicates": len(runs),
            "models": {},
            "paired_deltas": {},
        }
        for model in ("M0", "M1", "M2"):
            cell["models"][model] = {}
            for metric in ("auc", "brier", "log_loss"):
                values = np.asarray(
                    [run["metrics"][model][metric] for run in runs], dtype=float
                )
                cell["models"][model][metric] = {
                    "mean": float(np.mean(values)),
                    "sd_across_seeds": float(np.std(values, ddof=1)) if len(values) > 1 else 0.0,
                }
        for model in ("M1", "M2"):
            cell["paired_deltas"][f"{model}_minus_M0"] = {}
            for metric in ("auc", "brier", "log_loss"):
                deltas = np.asarray([
                    run["metrics"][model][metric] - run["metrics"]["M0"][metric]
                    for run in runs
                ], dtype=float)
                cell["paired_deltas"][f"{model}_minus_M0"][metric] = {
                    "mean": float(np.mean(deltas)),
                    "sd_across_seeds": float(np.std(deltas, ddof=1)) if len(deltas) > 1 else 0.0,
                }
        summary.append(cell)
    return {
        "evidence_class": "synthetic sensitivity analysis only",
        "n_runs": sum(len(v) for v in grouped.values()),
        "n_grid_cells": len(summary),
        "summary": summary,
    }


def write_sensitivity(records: list[dict], output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "run_records": records,
        "summary": summarize_sensitivity(records),
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261240)
    parser.add_argument("--replicates", type=int, default=3)
    parser.add_argument("--iterations", type=int, default=400)
    parser.add_argument(
        "--output", type=Path,
        default=Path("outputs/nfot_h3_sensitivity_results.json"),
    )
    args = parser.parse_args()
    records = run_sensitivity_grid(
        base_seed=args.seed,
        replicates=args.replicates,
        iterations=args.iterations,
    )
    path = write_sensitivity(records, args.output)
    print(f"Wrote {len(records)} synthetic sensitivity runs to {path}")


if __name__ == "__main__":
    main()
