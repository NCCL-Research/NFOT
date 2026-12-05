#!/usr/bin/env python3
"""Test whether historical NFOT feedback delay is identifiable separately from flash count.

The input is a DERIVED trial table, not raw EEG. This audit checks algebraic
identifiability only; it does not estimate a causal effect or validate event
semantics.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


def audit_identifiability(
    frame: pd.DataFrame,
    delay_col: str = "L_s",
    flash_col: str = "n_flashes",
    subject_col: str = "subject",
    tolerance: float = 1e-10,
) -> dict:
    required = {delay_col, flash_col, subject_col}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    data = frame[[delay_col, flash_col, subject_col]].copy()
    data[delay_col] = pd.to_numeric(data[delay_col], errors="coerce")
    data[flash_col] = pd.to_numeric(data[flash_col], errors="coerce")
    if data.isna().any().any():
        raise ValueError("Delay, flash count, and subject must be non-missing.")
    if not np.isfinite(data[[delay_col, flash_col]].to_numpy(float)).all():
        raise ValueError("Delay and flash count must be finite.")
    if data[subject_col].nunique() < 2:
        raise ValueError("At least two participants are required.")

    delay = data[delay_col].to_numpy(float)
    flashes = data[flash_col].to_numpy(float)
    design = np.column_stack([np.ones(len(data)), delay, flashes])
    global_rank = int(np.linalg.matrix_rank(design, tol=tolerance))
    predictor_rank = int(np.linalg.matrix_rank(design[:, 1:], tol=tolerance))

    # Fit delay = intercept + slope * flash count.
    affine = np.column_stack([np.ones(len(data)), flashes])
    intercept, slope = np.linalg.lstsq(affine, delay, rcond=None)[0]
    residual = delay - affine @ np.array([intercept, slope])
    total_ss = float(np.sum((delay - delay.mean()) ** 2))
    residual_ss = float(np.sum(residual ** 2))
    r_squared = 1.0 - residual_ss / total_ss if total_ss > 0 else None

    within_rows = []
    within_x = []
    within_y = []
    for subject, group in data.groupby(subject_col, sort=True):
        x = group[flash_col].to_numpy(float)
        y = group[delay_col].to_numpy(float)
        xc = x - x.mean()
        yc = y - y.mean()
        within_x.extend(xc.tolist())
        within_y.extend(yc.tolist())
        if np.dot(xc, xc) <= tolerance:
            subject_slope = None
            subject_max_residual = None
        else:
            subject_slope = float(np.dot(xc, yc) / np.dot(xc, xc))
            subject_intercept = float(y.mean() - subject_slope * x.mean())
            subject_max_residual = float(
                np.max(np.abs(y - (subject_intercept + subject_slope * x)))
            )
        within_rows.append({
            "subject": str(subject),
            "n_trials": int(len(group)),
            "slope_delay_per_flash": subject_slope,
            "max_abs_affine_residual": subject_max_residual,
        })

    within_design = np.column_stack([within_y, within_x])
    within_rank = int(np.linalg.matrix_rank(within_design, tol=tolerance))
    max_abs_residual = float(np.max(np.abs(residual)))

    # With an intercept in the model, an affine relation delay = a + b*flashes
    # makes [1, delay, flashes] rank-deficient even when delay and flashes
    # themselves are not proportional (a != 0).
    exact_affine_alias = max_abs_residual <= tolerance and global_rank < 3
    within_slopes = [
        row["slope_delay_per_flash"]
        for row in within_rows
        if row["slope_delay_per_flash"] is not None
    ]

    status = (
        "PERFECT_LINEAR_ALIASING"
        if exact_affine_alias
        else "NO_EXACT_LINEAR_ALIASING_DETECTED"
    )
    return {
        "audit": "NFOT feedback-delay / flash-count identifiability",
        "status": status,
        "n_trials": int(len(data)),
        "n_participants": int(data[subject_col].nunique()),
        "n_unique_delay_values": int(data[delay_col].nunique()),
        "n_unique_flash_counts": int(data[flash_col].nunique()),
        "affine_relation": {
            "equation": f"{delay_col} = intercept + slope * {flash_col}",
            "intercept": float(intercept),
            "slope": float(slope),
            "max_abs_residual": max_abs_residual,
            "r_squared": r_squared,
        },
        "design_identifiability": {
            "rank_of_[intercept_delay_flash_count]": global_rank,
            "expected_full_rank": 3,
            "rank_of_[delay_flash_count]": predictor_rank,
            "expected_predictor_rank": 2,
            "within_participant_predictor_rank": within_rank,
            "expected_within_participant_rank": 2,
            "separate_delay_and_flash_coefficients_estimable": bool(
                global_rank == 3 and within_rank == 2
            ),
        },
        "within_participant": {
            "n_participants_with_estimable_slope": len(within_slopes),
            "slope_min": min(within_slopes) if within_slopes else None,
            "slope_max": max(within_slopes) if within_slopes else None,
            "max_subject_residual": max(
                (r["max_abs_affine_residual"] or 0.0 for r in within_rows),
                default=None,
            ),
            "participants": within_rows,
        },
        "interpretation": (
            "The historical table cannot estimate separate associations for "
            "feedback delay and flash count because the predictors are "
            "algebraically aliased. This does not show that feedback timing has "
            "no effect; it shows that this dataset cannot distinguish that "
            "effect from flash-count variation."
            if exact_affine_alias
            else
            "No exact linear alias was detected. This is not evidence of causal "
            "identification; event provenance, confounding, and model assumptions "
            "still require review."
        ),
        "scope": (
            "Derived-table identifiability audit only. Not raw-EEG validation, "
            "not a causal estimate, and not evidence for or against a neural "
            "mechanism."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trials_csv", type=Path)
    parser.add_argument("--output", type=Path, default=Path("nfot_identifiability_audit.json"))
    args = parser.parse_args()

    frame = pd.read_csv(args.trials_csv)
    report = audit_identifiability(frame)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "n_trials": report["n_trials"],
        "n_participants": report["n_participants"],
        "equation": report["affine_relation"],
        "design_identifiability": report["design_identifiability"],
        "output": str(args.output),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
