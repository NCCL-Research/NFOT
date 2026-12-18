"""Pool bigP3BCI event-export CSVs using an explicit row-to-time mapping.

The event-export row period must be established from the exact export metadata.
Do not assume that one row equals one second or that every export row is one EEG
sample. This script is a source-data extraction utility, not a reconstruction of
the committed historical derived table.
"""
from __future__ import annotations

import argparse
import glob
from pathlib import Path

import pandas as pd

from extract import ExtractionConfig, extract_trials_from_file

OUTPUT_CSV = "pooled_trials.csv"


def pool_folder(
    folder: str | Path = ".",
    pattern: str = "*.csv",
    *,
    sample_period_s: float,
) -> pd.DataFrame | None:
    config = ExtractionConfig(sample_period_s=sample_period_s)
    files = sorted(glob.glob(str(Path(folder) / pattern)))
    skip = {OUTPUT_CSV, "brain_data.csv"}
    files = [f for f in files if Path(f).name not in skip]

    print(f"Found {len(files)} CSV files in {folder}\n")
    all_trials: list[pd.DataFrame] = []
    for filename in files:
        print(f"Processing {Path(filename).name}...")
        result = extract_trials_from_file(filename, config)
        print(
            f"  -> {len(result)} trials, "
            f"L_s SD={result['L_s'].std():.3f}, "
            f"Y classes={sorted(result['Y'].unique().tolist())}"
        )
        all_trials.append(result)

    if not all_trials:
        print("No usable files found.")
        return None
    return pd.concat(all_trials, ignore_index=True)


def summarize(pooled: pd.DataFrame) -> None:
    print("=" * 60)
    print("POOLED RESULTS")
    print("=" * 60)
    print(f"Total trials: {len(pooled)}")
    print(f"Files pooled: {pooled['source_file'].nunique()}")

    print("\n=== Stored operational interval L_s ===")
    print(pooled["L_s"].describe())

    print("\n=== Outcome Y ===")
    print(pooled["Y"].value_counts())
    print(f"Unique Y values: {sorted(pooled['Y'].unique().tolist())}")

    print("\n=== Per-file summary ===")
    summary = pooled.groupby("source_file").agg(
        n_trials=("L_s", "count"),
        L_mean=("L_s", "mean"),
        L_sd=("L_s", "std"),
        n_correct=("Y", "sum"),
    ).reset_index()
    print(summary.to_string(index=False))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", default=".")
    parser.add_argument("pattern", nargs="?", default="*.csv")
    parser.add_argument("--sample-period-s", type=float, required=True)
    parser.add_argument("--confirm-studyM-export", action="store_true")
    parser.add_argument("--output", type=Path, default=Path(OUTPUT_CSV))
    args = parser.parse_args()

    if not args.confirm_studyM_export:
        parser.error(
            "Pass --confirm-studyM-export only after auditing the exact "
            "source export and its row-to-time mapping."
        )
    try:
        pooled = pool_folder(
            args.folder, args.pattern, sample_period_s=args.sample_period_s
        )
        if pooled is None:
            return 0
        summarize(pooled)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        pooled.to_csv(args.output, index=False)
        print(f"\nSaved pooled trials to {args.output}")
        return 0
    except (OSError, ValueError) as exc:
        parser.exit(2, f"ERROR: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
