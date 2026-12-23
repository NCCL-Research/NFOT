# C-NFOT-2: Synthetic H3 benchmark protocol

**Status:** computational method-validation protocol; no human observations.
**Theory source:** NFOT v8 claim ledger, H3.
**Implementation:** `src/computational/benchmark.py`.

## Objective

Test whether a leakage-aware evaluation pipeline can distinguish three nested predictive models under controlled synthetic data-generating processes. This validates the analysis machinery and its ability to recover deliberately planted signals. It does not test whether NFOT predicts human learning.

## Models

- **M0:** task difficulty and normalized trial position.
- **M1:** M0 plus the mean of the preceding 12 post-decision delays.
- **M2:** M1 plus the population standard deviation and lag-1 autocorrelation of those preceding delays.

The history window is fixed at 12 trials for the reference configuration. These features are a transparent initial benchmark battery, not a claim that v8 has selected a unique confirmatory H3 feature. Any future primary feature selection must be justified and frozen before outcome analysis on an independent empirical dataset.

## Synthetic worlds

1. **Null:** timing history does not enter the outcome-generating equation.
2. **Mean signal:** participant-level mean delay differs and affects the outcome; M1 should contain relevant information.
3. **Variability signal:** participant groups receive equal-target-mean low- and high-dispersion delay schedules; variability affects the outcome.
4. **Sequence signal:** delays have persistent temporal ordering; lag-1 dependence affects the outcome.

Each synthetic participant has a random intercept and trial-specific task difficulty. The outcome for trial t is generated from timing summaries computed strictly from trials before t. The current trial's delay is never used to predict its own outcome.

## Evaluation

- Participant-grouped cross-validation: all observations from a held-out participant remain in the test fold.
- Identical observations and folds for M0, M1 and M2.
- Standardization parameters are estimated on each training fold only.
- Logistic regression with fixed L2 regularization and deterministic gradient descent.
- Metrics: ROC AUC, Brier score and log loss.
- Ten independent deterministic seeds are run per scenario by default.
- Per-seed metrics and across-seed Monte Carlo summaries are written to the output. The intervals summarize simulation variability across seeds; they are not participant-level confidence intervals.
- No model or feature is selected based on the same held-out test fold.

## Expected method checks (not empirical claims)

- M0 should remain a valid reference under the null.
- M1 should recover the planted mean signal better than M0.
- M2 should recover planted variability and sequence signals better than M1 when the sample size and signal strength are sufficient.
- No model should receive credit for a signal absent from the data-generating process.
- Failure to recover a planted signal triggers debugging and sensitivity analysis; it is not evidence against the human theory.

## Reproducibility

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python -m src.computational.run_benchmark --seed 20261223 --output outputs/nfot_h3_synthetic_results.json
```

The generated JSON contains all per-seed scenario records and across-seed means, standard deviations and Monte Carlo intervals for each metric. Do not overwrite prior runs; archive each run under a unique, configuration-labelled path before publishing.

## Interpretation boundary

Synthetic recovery establishes only that the code can recover specified artificial signals under specified assumptions. It cannot establish:
- an association in human BCI data;
- a causal effect of delay variability;
- improved learning, memory, or neural function;
- a biological mechanism;
- a generally optimal feedback policy.

The synthetic benchmark must be labelled as such in all figures, tables, abstracts and competition materials.
