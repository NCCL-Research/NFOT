"""Command-line entry point for the NFOT synthetic H3 benchmark."""
from __future__ import annotations

import argparse
from pathlib import Path

from .benchmark import BenchmarkConfig, run_benchmark_suite, summarize_replicates, write_results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261223)
    parser.add_argument("--participants", type=int, default=60)
    parser.add_argument("--trials", type=int, default=120)
    parser.add_argument("--output", type=Path, default=Path("outputs/nfot_h3_synthetic_results.json"))
    args = parser.parse_args()
    config = BenchmarkConfig(
        seed=args.seed,
        participants=args.participants,
        trials_per_participant=args.trials,
    )
    results = run_benchmark_suite(config, replicates=10)
    payload = [{"run_records": results, "monte_carlo_summary": summarize_replicates(results)}]
    path = write_results(payload, args.output)
    print(f"Wrote {len(results)} synthetic benchmark scenarios to {path}")


if __name__ == "__main__":
    main()
