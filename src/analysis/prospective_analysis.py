"""Intention-to-treat analysis for NFOT-EXP-001 parallel groups.

The participant is the randomization and analysis unit. Each participant must
appear in exactly one assigned schedule. Episodes are nested repeated measures.
The input `feedback_delay_s` is the achieved response-commitment-to-feedback-onset interval on a dataset-declared timebase. This script cannot verify the raw event provenance or whether the onset is a physical measurement rather than a software marker. It refuses missing recall outcomes; missing-data handling and sensitivity analyses must be prespecified before confirmatory use.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

REQUIRED = {
    "participant_id", "episode_id", "assigned_condition",
    "assigned_delay_s", "feedback_delay_s", "feedback_duration_s",
    "recall_correct",
}
CONDITIONS = {"low_spread", "high_spread"}
ALLOWED = {"low_spread": (1.9, 2.1), "high_spread": (0.5, 3.5)}


def load_trials(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df = df.copy()
    for col in ("participant_id", "episode_id", "assigned_condition"):
        if df[col].isna().any():
            raise ValueError(f"{col} contains missing values")
        df[col] = df[col].astype(str)
    if df.duplicated(["participant_id", "episode_id"]).any():
        raise ValueError("episode_id must be unique within participant")
    if not set(df["assigned_condition"]).issubset(CONDITIONS):
        raise ValueError(f"assigned_condition must use only {sorted(CONDITIONS)}")

    for col in ("assigned_delay_s", "feedback_delay_s", "feedback_duration_s"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
        if df[col].isna().any() or not np.isfinite(df[col]).all():
            raise ValueError(f"{col} contains missing or non-finite values")
    if (df[["assigned_delay_s", "feedback_delay_s"]] < 0).any().any():
        raise ValueError("delay values cannot be negative")
    if (df["feedback_duration_s"] <= 0).any():
        raise ValueError("feedback_duration_s must be positive")

    # Missing recall outcomes are retained as missing by the loader but cannot
    # enter the primary estimator until a missing-data plan is specified.
    df["recall_correct"] = pd.to_numeric(df["recall_correct"], errors="coerce")
    observed = df["recall_correct"].dropna()
    if not set(observed.unique()).issubset({0, 1}):
        raise ValueError("observed recall_correct values must be binary 0/1")

    # Parallel allocation: treatment is constant within participant.
    participant_group = df.groupby("participant_id")["assigned_condition"].nunique()
    if (participant_group != 1).any():
        raise ValueError("each participant must remain in exactly one assigned condition")
    group_by_participant = df.groupby("participant_id")["assigned_condition"].first()
    counts = group_by_participant.value_counts()
    if set(counts.index) != CONDITIONS or counts["low_spread"] != counts["high_spread"]:
        raise ValueError("participant allocation must be 1:1 between both conditions")

    for pid, participant in df.groupby("participant_id", sort=False):
        condition = participant["assigned_condition"].iloc[0]
        allowed = ALLOWED[condition]
        assigned = participant["assigned_delay_s"].to_numpy(dtype=float)
        if not np.isin(assigned, np.asarray(allowed, dtype=float)).all():
            raise ValueError(f"assigned_delay_s for {pid} must use only {allowed}")
        delay_counts = participant["assigned_delay_s"].value_counts()
        if any(int(delay_counts.get(value, 0)) == 0 for value in allowed):
            raise ValueError(f"participant {pid} must receive both assigned delays")
        if int(delay_counts.get(allowed[0], 0)) != int(delay_counts.get(allowed[1], 0)):
            raise ValueError(f"assigned delay values must be balanced within participant {pid}")

    return df.sort_values(["participant_id", "episode_id"]).reset_index(drop=True)


def participant_means(df: pd.DataFrame) -> pd.DataFrame:
    if df["recall_correct"].isna().any():
        raise ValueError(
            "primary analysis requires complete recall outcomes; prespecify missing-data "
            "handling and sensitivity analyses before analysing incomplete data"
        )
    return (
        df.groupby(["participant_id", "assigned_condition"], as_index=False)
        .agg(recall_rate=("recall_correct", "mean"),
             n_episodes=("episode_id", "size"))
    )


def randomization_test(
    participants: pd.DataFrame, n_permutations: int = 20000, seed: int = 20261214
) -> dict:
    if n_permutations < 1:
        raise ValueError("n_permutations must be >= 1")
    values = participants["recall_rate"].to_numpy(dtype=float)
    labels = (participants["assigned_condition"] == "high_spread").to_numpy(dtype=int)
    n_high = int(labels.sum())
    observed = float(values[labels == 1].mean() - values[labels == 0].mean())
    rng = np.random.default_rng(seed)
    null = np.empty(n_permutations, dtype=float)
    for i in range(n_permutations):
        permuted = np.zeros(len(labels), dtype=int)
        permuted[rng.choice(len(labels), size=n_high, replace=False)] = 1
        null[i] = values[permuted == 1].mean() - values[permuted == 0].mean()
    p = (1 + int(np.sum(np.abs(null) >= abs(observed)))) / (n_permutations + 1)
    return {
        "estimate_high_minus_low": observed,
        "randomization_p_two_sided": float(p),
        "permutations": int(n_permutations),
        "seed": int(seed),
        "null_mean": float(null.mean()),
        "null_sd": float(null.std(ddof=1)) if n_permutations > 1 else None,
    }


def participant_bootstrap_ci(
    participants: pd.DataFrame, n_bootstrap: int = 10000, seed: int = 20261215
) -> list[float]:
    if n_bootstrap < 1:
        raise ValueError("n_bootstrap must be >= 1")
    low = participants.loc[participants.assigned_condition == "low_spread", "recall_rate"].to_numpy()
    high = participants.loc[participants.assigned_condition == "high_spread", "recall_rate"].to_numpy()
    rng = np.random.default_rng(seed)
    low_draws = rng.choice(low, size=(n_bootstrap, len(low)), replace=True).mean(axis=1)
    high_draws = rng.choice(high, size=(n_bootstrap, len(high)), replace=True).mean(axis=1)
    return [float(x) for x in np.quantile(high_draws - low_draws, [0.025, 0.975])]


def analyze(
    df: pd.DataFrame, n_permutations: int = 20000, seed: int = 20261214,
    n_bootstrap: int = 10000,
) -> dict:
    participants = participant_means(df)
    test = randomization_test(participants, n_permutations=n_permutations, seed=seed)
    summaries = df.groupby("assigned_condition").agg(
        n_episodes=("episode_id", "size"),
        n_participants=("participant_id", "nunique"),
        mean_assigned_delay_s=("assigned_delay_s", "mean"),
        sd_assigned_delay_s=("assigned_delay_s", "std"),
        mean_achieved_delay_s=("feedback_delay_s", "mean"),
        sd_achieved_delay_s=("feedback_delay_s", "std"),
        mean_absolute_assignment_error_s=(
            "feedback_delay_s",
            lambda x: float(np.mean(np.abs(
                x.to_numpy(dtype=float)
                - df.loc[x.index, "assigned_delay_s"].to_numpy(dtype=float)
            ))),
        ),
        mean_feedback_duration_s=("feedback_duration_s", "mean"),
        recall_rate=("recall_correct", "mean"),
    )
    return {
        "analysis": "intention_to_treat_parallel_group_feedback_schedule",
        "design": "participant_randomized_1_to_1_parallel_groups",
        "analysis_unit": "participant",
        "n_participants": int(len(participants)),
        "n_episodes": int(len(df)),
        "manipulated_interval": "response_commitment_to_feedback_presentation_onset",
        "historical_wbg_operationalized": False,
        "achieved_delay_definition": (
            "feedback_delay_s is the achieved response-commitment-to-feedback-onset "
            "interval on the dataset-declared timebase."
        ),
        "timing_provenance_warning": (
            "This analysis does not verify raw event provenance or distinguish validated "
            "physical feedback onset from a software presentation marker."
        ),
        "primary_estimand": (
            "Equal-participant-weighted difference in mean participant recall proportion "
            "(high_spread minus low_spread), by randomized assignment."
        ),
        "estimate": test["estimate_high_minus_low"],
        "participant_bootstrap_ci95": participant_bootstrap_ci(
            participants, n_bootstrap=n_bootstrap, seed=seed + 1
        ),
        "randomization_test": test,
        "participant_outcomes": participants.to_dict(orient="records"),
        "condition_summary": summaries.reset_index().to_dict(orient="records"),
        "missing_recall_outcomes": int(df["recall_correct"].isna().sum()),
        "interpretation_limit": (
            "This is the effect of assignment to the two complete timing schedules under "
            "a fixed 20-second post-feedback recall interval. The manipulated interval is "
            "response commitment to feedback presentation onset, not historical WBG. The "
            "schedules differ in support/range as well as dispersion; this is not an isolated "
            "variance effect or evidence of a neural mechanism. The feedback_delay_s input "
            "must be documented on its declared software or physical timebase."
        ),
        "missing_data_warning": (
            "The primary estimator refuses missing recall outcomes. This script does not "
            "supply a missing-data solution; prespecify one and conduct sensitivity analyses."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--output", type=Path, default=Path("nfot_exp001_results.json"))
    parser.add_argument("--permutations", type=int, default=20000)
    parser.add_argument("--bootstrap", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20261214)
    args = parser.parse_args()
    df = load_trials(args.csv)
    result = analyze(df, args.permutations, args.seed, args.bootstrap)
    result["input_sha256"] = hashlib.sha256(args.csv.read_bytes()).hexdigest()
    result["input_file"] = str(args.csv)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "n_participants": result["n_participants"],
        "n_episodes": result["n_episodes"],
        "estimate_high_minus_low": result["estimate"],
        "ci95": result["participant_bootstrap_ci95"],
        "randomization_p": result["randomization_test"]["randomization_p_two_sided"],
        "output": str(args.output),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
