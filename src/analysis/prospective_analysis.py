"""Intention-to-treat analysis for the prospective NFOT timing-dispersion study.

The treatment is randomized feedback-delay dispersion (high vs low) at a
matched planned mean delay. The outcome is a downstream binary recall measure.
This script does not analyze the historical bigP3BCI table.

Input columns:
    participant_id, block_id, episode_id, assigned_condition,
    assigned_delay_s, feedback_delay_s, feedback_duration_s, recall_correct

Randomization is assumed balanced within participant x block. The primary
estimate gives each participant equal weight. The randomization test permutes
condition labels within the original randomization blocks.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

REQUIRED = {
    "participant_id",
    "block_id",
    "episode_id",
    "assigned_condition",
    "assigned_delay_s",
    "feedback_delay_s",
    "feedback_duration_s",
    "recall_correct",
}
CONDITIONS = {"low_spread", "high_spread"}


def load_trials(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df = df.copy()
    for col in ("participant_id", "block_id", "episode_id", "assigned_condition"):
        if df[col].isna().any():
            raise ValueError(f"{col} contains missing values")
        df[col] = df[col].astype(str)
    if not set(df["assigned_condition"]).issubset(CONDITIONS):
        raise ValueError(f"assigned_condition must use only {sorted(CONDITIONS)}")
    if df.duplicated(["participant_id", "episode_id"]).any():
        raise ValueError("episode_id must be unique within participant")
    for col in ("assigned_delay_s", "feedback_delay_s", "feedback_duration_s", "recall_correct"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
        if df[col].isna().any() or not np.isfinite(df[col]).all():
            raise ValueError(f"{col} contains missing or non-finite values")
    if (df["assigned_delay_s"] < 0).any():
        raise ValueError("assigned_delay_s cannot be negative")
    if (df["feedback_delay_s"] < 0).any():
        raise ValueError("feedback_delay_s cannot be negative")

    allowed_delays = {
        "low_spread": (1.9, 2.1),
        "high_spread": (0.5, 3.5),
    }
    for condition, allowed in allowed_delays.items():
        mask = df["assigned_condition"] == condition
        assigned = df.loc[mask, "assigned_delay_s"].to_numpy(dtype=float)
        if not np.isin(assigned, np.asarray(allowed, dtype=float)).all():
            raise ValueError(
                f"assigned_delay_s for {condition} must use only {allowed}"
            )
    if (df["feedback_duration_s"] <= 0).any():
        raise ValueError("feedback_duration_s must be positive")
    if not set(df["recall_correct"].unique()).issubset({0, 1}):
        raise ValueError("recall_correct must be binary 0/1")
    df["recall_correct"] = df["recall_correct"].astype(int)

    for key, block in df.groupby(["participant_id", "block_id"], sort=False):
        counts = block["assigned_condition"].value_counts()
        if set(counts.index) != CONDITIONS:
            raise ValueError(f"Randomization block {key} must contain both conditions")
        if counts["low_spread"] != counts["high_spread"]:
            raise ValueError(f"Randomization block {key} is not balanced")
        for condition, allowed in allowed_delays.items():
            assigned = block.loc[
                block["assigned_condition"] == condition, "assigned_delay_s"
            ]
            delay_counts = assigned.value_counts()
            if any(int(delay_counts.get(value, 0)) == 0 for value in allowed):
                raise ValueError(
                    f"Randomization block {key} must use both assigned delays in {condition}"
                )
            if int(delay_counts.get(allowed[0], 0)) != int(delay_counts.get(allowed[1], 0)):
                raise ValueError(
                    f"Assigned delay values must be balanced within {condition} in block {key}"
                )
    return df.sort_values(["participant_id", "block_id", "episode_id"]).reset_index(drop=True)


def participant_effects(df: pd.DataFrame, labels: np.ndarray) -> pd.Series:
    work = pd.DataFrame({
        "participant_id": df["participant_id"].to_numpy(),
        "high": labels,
        "outcome": df["recall_correct"].to_numpy(),
    })
    means = work.groupby(["participant_id", "high"])["outcome"].mean().unstack()
    if 0 not in means.columns or 1 not in means.columns or means[[0, 1]].isna().any().any():
        raise ValueError("Every participant must contribute observations to both conditions")
    effects = means[1] - means[0]
    effects.name = "high_minus_low_recall"
    return effects


def randomization_test(
    df: pd.DataFrame, n_permutations: int = 20000, seed: int = 20261205
) -> dict:
    if n_permutations < 1:
        raise ValueError("n_permutations must be >= 1")
    observed_labels = (df["assigned_condition"] == "high_spread").to_numpy(dtype=int)
    observed_effects = participant_effects(df, observed_labels)
    observed = float(observed_effects.mean())

    rng = np.random.default_rng(seed)
    # GroupBy.indices returns positional row indices, unlike group.index,
    # which may contain arbitrary DataFrame index labels.
    block_indices = list(
        df.groupby(["participant_id", "block_id"], sort=False).indices.values()
    )
    null = np.empty(n_permutations, dtype=float)
    for i in range(n_permutations):
        permuted = observed_labels.copy()
        for indices in block_indices:
            permuted[indices] = rng.permutation(permuted[indices])
        null[i] = participant_effects(df, permuted).mean()

    p_value = (1 + int(np.sum(np.abs(null) >= abs(observed)))) / (n_permutations + 1)
    return {
        "estimate_high_minus_low": observed,
        "participant_effects": {
            str(k): float(v) for k, v in observed_effects.items()
        },
        "randomization_p_two_sided": float(p_value),
        "permutations": int(n_permutations),
        "seed": int(seed),
        "null_mean": float(null.mean()),
        "null_sd": float(null.std(ddof=1)) if n_permutations > 1 else None,
    }


def participant_bootstrap_ci(
    effects: pd.Series, n_bootstrap: int = 10000, seed: int = 20261206
) -> list[float]:
    if n_bootstrap < 1:
        raise ValueError("n_bootstrap must be >= 1")
    values = effects.to_numpy(dtype=float)
    rng = np.random.default_rng(seed)
    draws = rng.choice(values, size=(n_bootstrap, len(values)), replace=True).mean(axis=1)
    return [float(x) for x in np.quantile(draws, [0.025, 0.975])]


def analyze(
    df: pd.DataFrame,
    n_permutations: int = 20000,
    seed: int = 20261205,
    n_bootstrap: int = 10000,
) -> dict:
    labels = (df["assigned_condition"] == "high_spread").to_numpy(dtype=int)
    effects = participant_effects(df, labels)
    test = randomization_test(df, n_permutations=n_permutations, seed=seed)

    by_condition = df.groupby("assigned_condition").agg(
        n_episodes=("episode_id", "size"),
        mean_assigned_delay_s=("assigned_delay_s", "mean"),
        sd_assigned_delay_s=("assigned_delay_s", "std"),
        mean_achieved_delay_s=("feedback_delay_s", "mean"),
        sd_achieved_delay_s=("feedback_delay_s", "std"),
        mean_absolute_assignment_error_s=(
            "feedback_delay_s",
            lambda values: float(np.mean(np.abs(
                values.to_numpy(dtype=float)
                - df.loc[values.index, "assigned_delay_s"].to_numpy(dtype=float)
            ))),
        ),
        mean_feedback_duration_s=("feedback_duration_s", "mean"),
        recall_rate=("recall_correct", "mean"),
    )
    return {
        "analysis": "intention_to_treat_feedback_delay_dispersion",
        "n_episodes": int(len(df)),
        "n_participants": int(df["participant_id"].nunique()),
        "n_randomization_blocks": int(df[["participant_id", "block_id"]].drop_duplicates().shape[0]),
        "primary_estimand": (
            "Equal-participant-weighted difference in downstream recall probability "
            "(high_spread minus low_spread), by randomized assignment."
        ),
        "estimate": test["estimate_high_minus_low"],
        "participant_bootstrap_ci95": participant_bootstrap_ci(
            effects, n_bootstrap=n_bootstrap, seed=seed + 1
        ),
        "randomization_test": test,
        "condition_summary": by_condition.reset_index().to_dict(orient="records"),
        "interpretation_limit": (
            "The estimate is the effect of assignment to the feedback-delay dispersion "
            "schedule under this protocol. It is not evidence of a neural mechanism. "
            "Achieved delay is a manipulation check, not the randomized treatment."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--output", type=Path, default=Path("nfot_prospective_results.json"))
    parser.add_argument("--permutations", type=int, default=20000)
    parser.add_argument("--bootstrap", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20261205)
    args = parser.parse_args()

    df = load_trials(args.csv)
    result = analyze(
        df,
        n_permutations=args.permutations,
        seed=args.seed,
        n_bootstrap=args.bootstrap,
    )
    result["input_sha256"] = hashlib.sha256(args.csv.read_bytes()).hexdigest()
    result["input_file"] = str(args.csv)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "n_episodes": result["n_episodes"],
        "n_participants": result["n_participants"],
        "estimate_high_minus_low": result["estimate"],
        "ci95": result["participant_bootstrap_ci95"],
        "randomization_p": result["randomization_test"]["randomization_p_two_sided"],
        "output": str(args.output),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
