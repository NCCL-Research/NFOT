# Analysis guide

The repository separates exploratory analysis of the historical derived table from the prospective randomized timing study. The latter is the forward research direction; historical scripts are retained for reference and should not be rerun as routine filler.

## NFOT-IND-001 individual-differences simulation

- `ind001_individual_differences_simulation.py` — initial synthetic design-recovery simulator for a candidate within-participant, item-randomized four-delay design. It generates two independent item-set halves and reports true/estimated slope variance, true-versus-estimated slope correlation, split-half correlation, and estimability. Its per-person linear-probability slope is a diagnostic estimator, not a final hierarchical confirmatory analysis.
- The simulator includes null and baseline-only heterogeneity, heterogeneous slopes, nonlinear response curvature, practice/fatigue, timing measurement error, and missing outcomes. CI runs a 100-repetition seven-scenario execution check and stores its synthetic JSON artifact. Its variance deattenuation is rough and not calibrated for Type I error. Do not use its defaults as a sample-size recommendation or its output as human evidence.

Run focused tests:

```bash
python -m unittest discover -s tests -p 'test_ind001_individual_differences_simulation.py' -v
```

Run a reproducible synthetic design diagnostic:

```bash
python src/analysis/ind001_individual_differences_simulation.py --n-participants 60 --items-per-delay-per-half 8 --repetitions 200 --seed 20261228
```

See [IND-001 research question](../docs/NFOT_IND_001_RESEARCH_QUESTION.md) and [computational design-recovery plan](../docs/NFOT_IND_001_COMPUTATIONAL_PLAN.md). EXP-001 remains a separate participant-randomized parallel-group experiment and is not modified by IND-001.

## Prospective experiment analysis

- `prospective_analysis.py` — intention-to-treat analysis for the participant-randomized 1:1 parallel-group feedback-delay experiment. It validates one assigned condition per participant, equal participant counts, and within-participant balance of assigned delay values. It estimates the equal-participant-weighted recall difference, calculates a participant bootstrap interval, and performs a participant-level randomization test preserving group sizes. It refuses incomplete recall outcomes; a missing-data strategy is not yet implemented.
- `exp001_design_comparison.py` — synthetic Monte Carlo operating-characteristic simulator for the selected parallel-group candidate. Its randomization test and participant bootstrap interval now mirror the current primary analysis procedures. It reports analysis availability under missing-outcome scenarios and does not silently substitute an available-case estimator. It remains a simplified model, not evidence about human memory or a confirmatory sample-size recommendation.
- `power_sensitivity.py` — trial-level scenario simulator for the selected participant-randomized 1:1 parallel-group design. It aggregates trial outcomes to participant recall proportions and applies participant-label randomization inference preserving group sizes. It reports null rejection rates or alternative-effect power with Monte Carlo SE. Assumptions are hypothetical; item effects, practice/fatigue, non-adherence, timing error, and missingness are not yet modelled.

See [the prospective protocol](../docs/PROSPECTIVE_TIMING_EXPERIMENT.md) and [primary design decision](../docs/NFOT_EXP_001_DESIGN_DECISION.md) for the current design, clock definition, estimand, and remaining protocol requirements.

## Primary analysis

Run only on a dataset collected under an appropriately approved and frozen protocol:

```bash
python src/analysis/prospective_analysis.py path/to/prospective_trials.csv
python -m unittest discover -s tests -v
```

The primary analysis currently refuses a dataset if any recall outcome is missing. This is a deliberate limitation pending a prespecified missing-data strategy, not evidence that missing observations can be ignored.

## NFOT-EXP-001 simulation

The simulator uses synthetic data only. Its default missingness rate is zero so the inference procedures can be evaluated when the current complete-outcome analysis is applicable. Missingness scenarios quantify how often the current analysis becomes unavailable; they do not estimate power under an unapproved missing-data remedy.

Run the focused tests:

```bash
python -m unittest discover -s tests -p 'test_exp001_design_comparison.py' -v
```

Run a reproducible, explicitly hypothetical no-missingness scenario:

```bash
python src/analysis/exp001_design_comparison.py --n-participants 40 --episodes 40 --risk-difference 0.05 --repetitions 2000 --randomization-permutations 999 --bootstrap-repetitions 1000 --seed 20261210
```

Probe analysis availability under 1% episode-level missingness:

```bash
python src/analysis/exp001_design_comparison.py --n-participants 40 --episodes 40 --episode-missing-rate 0.01 --repetitions 2000 --seed 20261210
```

Probe differential missingness by assigned group (a stress-test assumption):

```bash
python src/analysis/exp001_design_comparison.py --n-participants 40 --episodes 40 --episode-missing-rate 0.01 --differential-missingness 0.01 --repetitions 2000 --seed 20261210
```

The simulator still needs wider validation of baseline recall, participant/item heterogeneity, practice, adherence, timing error, and participant counts. It currently covers only the parallel-group candidate; episode-randomized and block-crossover comparison engines remain to be implemented. Do not select a sample size from one scenario.

## Historical-table scripts

The committed table is `src/data/bigp3bci/pooled_trials_full (1).csv`. It contains 444 derived observations, not raw EEG. All 444 rows satisfy `L_s = 0.125 × n_flashes` exactly at stored precision. Therefore WBG and flash count cannot be separated in this table. Preserve it as a baseline; do not interpret more complex regressions as solving this identifiability limit.

Retained historical scripts:

- `two_clock_schedule.py` — descriptive summaries and `L_s = tfb_s - t0_s` consistency check.
- `identifiability_audit.py` — historical-table identifiability checks.
- `statistical_audit.py` — exploratory within-/between-participant and held-out-participant analyses.
- `cross_paradigm.py` — grouped comparisons; inspect assumptions before use.
- `audit_v5.py` — generic table-integrity checks; column names do not validate event meaning.
- `nfot_dataset_audit.py` — structural screening, not scientific validation.
- `extract.py` and `pool.py` — legacy source-export workflow. Do not use for source reconstruction until row-index-to-time conversion is based on verified sample-rate/timebase metadata and the pooling interface is repaired.
- `analyze.py` — generic pipeline for a different input schema; it does not directly accept the committed historical table without an explicit schema conversion.

## Evidence limits

- The historical CSV is derived data, not a raw source export.
- Event markers are not automatically physical display-onset measurements.
- A deterministic relationship between WBG and flash count prevents separate effect estimation in this dataset.
- An association with correctness cannot show that post-response feedback delay caused correctness of the response already completed.
- A prospective causal question needs randomized timing after commitment and a downstream outcome.

For any future analysis, preserve raw inputs, document the timebase and event semantics, record input checksums and software versions, and report exclusions and missingness. Do not commit identifiable or unapproved participant data.
