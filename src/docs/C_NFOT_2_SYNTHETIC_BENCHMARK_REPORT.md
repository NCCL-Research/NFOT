# C-NFOT-2: Synthetic benchmark report

**Status:** initial single-seed pilot completed; ten-seed run pending after repeated-seed extension.
**Evidence class:** synthetic computational method validation only.
**Evidence class:** synthetic computational method validation only.

## Run record

| Field | Value |
|---|---|
| Code branch | `computational-nfot-foundation` |
| Seed schedule | 20261223–20261232 (10 seeds) |
| Participants | 60 synthetic participants |
| Trials per participant | 120 |
| Past-delay window | 12 trials |
| Cross-validation | 5-fold participant-grouped |
| Models | M0, M1, M2 |
| Scenarios | Null, mean, variability, sequence |
| Outcomes | Synthetic binary outcomes |
| Human data | None |

## Initial single-seed pilot

The first CI pilot (seed 20261223; 60 synthetic participants; 5 participant-grouped folds) completed successfully. It is retained as a debugging pilot, not the final multi-seed analysis. Results from one seed are too unstable to support conclusions about general recovery.

| Scenario | Model | ROC AUC | Brier score | Log loss |
|---|---|---:|---:|---:|
| Null | M0 | 0.6325 | 0.2366 | 0.6657 |
| Null | M1 | 0.6322 | 0.2366 | 0.6656 |
| Null | M2 | 0.6268 | 0.2375 | 0.6676 |
| Mean signal | M0 | 0.6239 | 0.2380 | 0.6685 |
| Mean signal | M1 | 0.6616 | 0.2303 | 0.6524 |
| Mean signal | M2 | 0.6621 | 0.2301 | 0.6518 |
| Variability signal | M0 | 0.6226 | 0.2280 | 0.6474 |
| Variability signal | M1 | 0.6230 | 0.2279 | 0.6472 |
| Variability signal | M2 | 0.6783 | 0.2167 | 0.6229 |
| Sequence signal | M0 | 0.6430 | 0.2306 | 0.6532 |
| Sequence signal | M1 | 0.6429 | 0.2306 | 0.6532 |
| Sequence signal | M2 | 0.6519 | 0.2286 | 0.6487 |

These are point estimates from one synthetic seed only. They are not final inferential results. The ten-seed rerun is required before interpreting recovery patterns.

| Scenario | Model | ROC AUC | Brier score | Log loss |
|---|---|---:|---:|---:|
| Null | M0 | pending | pending | pending |
| Null | M1 | pending | pending | pending |
| Null | M2 | pending | pending | pending |
| Mean signal | M0 | pending | pending | pending |
| Mean signal | M1 | pending | pending | pending |
| Mean signal | M2 | pending | pending | pending |
| Variability signal | M0 | pending | pending | pending |
| Variability signal | M1 | pending | pending | pending |
| Variability signal | M2 | pending | pending | pending |
| Sequence signal | M0 | pending | pending | pending |
| Sequence signal | M1 | pending | pending | pending |
| Sequence signal | M2 | pending | pending | pending |

## Repeated-seed results

Pending CI artifact from the ten-seed implementation. Report the across-seed mean, standard deviation and Monte Carlo interval for each metric; retain the per-seed records for audit.

## Interpretation

This report describes only whether the implementation recovered known synthetic data-generating signals under the specified evaluation. It will not be presented as human-subject evidence or as validation of NFOT's causal or biological claims.

## Required before an empirical NFOT claim

- A clearly specified and independently sourced human dataset with appropriate permissions.
- A complete event dictionary and defensible event provenance.
- Verified timing-layer and clock-synchronization information.
- A prespecified outcome horizon and feature window.
- A leakage analysis covering participants, sessions, trials, stimuli and any repeated records.
- An analysis plan frozen before inspecting held-out outcomes.
- Qualified adult supervision and applicable ethics, consent/assent, privacy and safeguarding approvals for any new participant research.
