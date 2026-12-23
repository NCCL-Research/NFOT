# C-NFOT-3: Synthetic benchmark sensitivity analysis

**Status:** implementation added; results pending CI execution.
**Evidence class:** synthetic computational robustness analysis only.
**Depends on:** C-NFOT-2 reference benchmark.

## Purpose

C-NFOT-2 demonstrated recovery in four deliberately specified synthetic worlds under one reference configuration. C-NFOT-3 varies three design dimensions to determine how sensitive those recovery patterns are to:

- the number of synthetic participants (30, 60);
- the planted timing-effect magnitude (0.4, 0.8 on the benchmark's log-odds scale);
- the past-delay history window (6, 12 trials).

Each grid cell is evaluated over three deterministic seeds and all four data-generating scenarios (null, mean, variability, sequence). The default grid therefore contains 8 cells × 3 seeds × 4 scenarios = 96 model-evaluation runs. Each run evaluates M0, M1 and M2 on the same participant-grouped folds.

The sensitivity runner uses 400 gradient-descent iterations, rather than the 1,200 used in the reference benchmark, to keep the grid computationally tractable. It is a robustness sweep, not a replacement for the reference analysis.

## Outputs

For every run, the JSON records the configuration, scenario, seed, sample size, and all model metrics. The summary reports within-cell mean and across-seed standard deviation for AUC, Brier score and log loss. It also reports paired metric differences (M1 − M0 and M2 − M0) using identical synthetic runs.

Interpretation:
- AUC differences are positive when the expanded model ranks outcomes better.
- Brier and log-loss differences are negative when the expanded model improves probabilistic prediction.
- A null-world improvement is a warning to investigate finite-sample behaviour and model flexibility; it is not automatically a false-positive rate.
- Variation across three seeds is descriptive and too small to support precise uncertainty claims.

## Reproducibility

Run:

```bash
python -m unittest discover -s tests -v
python -m src.computational.sensitivity --seed 20261240 --replicates 3 --iterations 400 --output outputs/nfot_h3_sensitivity_results.json
```

The run is deterministic for a fixed configuration and seed. The default sensitivity output is archived separately from the C-NFOT-2 reference artifact.

## Limits

All data are simulated. The DGPs are simple and partly aligned with the candidate feature set. This grid does not establish that any timing feature predicts human learning, that the features are uniquely implied by NFOT, or that the models identify a biological mechanism. It does not test event-marker validity, timing measurement error, missing-not-at-random data, session effects, stimulus leakage or external generalization. Those require separate, explicitly designed checks.
