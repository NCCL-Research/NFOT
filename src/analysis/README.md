# Analysis guide

The repository separates exploratory analysis of the historical derived table from the prospective randomized timing study. The latter is the forward research direction; historical scripts are retained for reference and should not be rerun as routine filler.

## Prospective experiment analysis

- `prospective_analysis.py` — intention-to-treat analysis for the participant-randomized 1:1 parallel-group feedback-delay experiment. It validates that each participant has exactly one assigned condition, checks equal participant counts across conditions, verifies within-participant balance of the two assigned delay values, estimates the equal-participant-weighted recall difference, calculates a participant bootstrap interval, and performs a participant-level randomization test preserving the observed group sizes. Achieved delay is a manipulation check, not the randomized treatment. The implementation refuses incomplete recall outcomes; it does not provide a missing-data solution.
- `exp001_design_comparison.py` — initial Monte Carlo operating-characteristic simulator for the selected parallel-group candidate. It treats participants as the independent randomized/analysis units and episodes as repeated measurements. It reports rejection rate, Monte Carlo standard error, bias relative to each simulated study's finite-sample true effect, interval coverage, and interval width. It is a simplified synthetic model, not evidence about human memory and not a confirmatory sample-size recommendation.
- `power_sensitivity.py` — **legacy paired within-participant scenario simulator**. It uses a paired t test on within-participant condition differences and does not simulate the selected parallel-group allocation or estimand. Retained for historical comparison only; do not use its power outputs to plan or justify NFOT-EXP-001.

See [the prospective protocol](../docs/PROSPECTIVE_TIMING_EXPERIMENT.md) and [primary design decision](../docs/NFOT_EXP_001_DESIGN_DECISION.md) for the current design, clock definition, estimand, and remaining protocol requirements.

Run the primary analysis on a suitably structured dataset only after the protocol and data dictionary are frozen:

```bash
python src/analysis/prospective_analysis.py path/to/prospective_trials.csv
python -m unittest discover -s tests -v
```

The legacy paired sensitivity script can still be reproduced, but its outputs are not primary-design evidence:

```bash
python src/analysis/power_sensitivity.py --simulations 5000 --output legacy_paired_scenarios.csv
```

## NFOT-EXP-001 design simulation

The current simulator is only an initial parallel-group model. Its defaults are illustrative assumptions, not calibrated properties of human memory.

Run a small reproducibility check:

```bash
python -m unittest discover -s tests -p 'test_exp001_design_comparison.py' -v
```

Run an explicitly hypothetical sensitivity scenario:

```bash
python src/analysis/exp001_design_comparison.py --n-participants 40 --episodes 40 --risk-difference 0.05 --repetitions 2000 --seed 20261210
```

Before interpreting power, vary baseline recall, participant/item heterogeneity, practice, adherence, missingness (including differential missingness), timing error, and participant count. Do not select a sample size from one scenario. The simulator currently covers only the parallel-group candidate; episode-randomized and block-crossover comparison engines remain to be implemented. Design comparisons must use design-appropriate estimands and analyses rather than treating power values as directly comparable when the estimands differ.

## Historical-table scripts

The committed table is `src/data/bigp3bci/pooled_trials_full (1).csv`. It contains 444 derived observations, not raw EEG. All 444 rows satisfy `L_s = 0.125 × n_flashes` exactly at stored precision. Therefore WBG and flash count cannot be separated in this table. Preserve it as a baseline; do not interpret more complex regressions as solving this identifiability limit.

Retained historical scripts:

- `two_clock_schedule.py` — descriptive summaries and `L_s = tfb_s - t0_s` consistency check.
- `identifiability_audit.py` — historical-table identifiability checks.
- `statistical_audit.py` — exploratory within-/between-participant and held-out-participant analyses.
- `cross_paradigm.py` — grouped comparisons; inspect assumptions before use.
- `audit_v5.py` — generic table-integrity checks; column names do not validate event meaning.
- `nfot_dataset_audit.py` — structural screening, not scientific validation.
- `ptsp_power.py` — older simulation-based planning utility; outputs depend on its assumed data-generating model.
- `extract.py` and `pool.py` — legacy source-export workflow. Do not use for source reconstruction until row-index-to-time conversion is based on verified sample-rate/timebase metadata and the pooling interface is repaired.
- `analyze.py` — generic pipeline for a different input schema; it does not directly accept the committed historical table without an explicit schema conversion.

## Evidence limits

- The historical CSV is derived data, not a raw source export.
- Event markers are not automatically physical display-onset measurements.
- A deterministic relationship between WBG and flash count prevents separate effect estimation in this dataset.
- An association with correctness cannot show that post-response feedback delay caused correctness of the response already completed.
- A prospective causal question needs randomized timing after commitment and a downstream outcome.

For any future analysis, preserve raw inputs, document the timebase and event semantics, record input checksums and software versions, and report exclusions and missingness. Do not commit identifiable or unapproved participant data.
