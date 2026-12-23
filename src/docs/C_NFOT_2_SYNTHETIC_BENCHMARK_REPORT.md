# C-NFOT-2: Synthetic benchmark report

**Status:** awaiting completed CI and reproducible benchmark execution.
**Evidence class:** synthetic computational method validation only.

## Run record

| Field | Value |
|---|---|
| Code branch | `computational-nfot-foundation` |
| Reference seed | 20261223 |
| Participants | 60 synthetic participants |
| Trials per participant | 120 |
| Past-delay window | 12 trials |
| Cross-validation | 5-fold participant-grouped |
| Models | M0, M1, M2 |
| Scenarios | Null, mean, variability, sequence |
| Outcomes | Synthetic binary outcomes |
| Human data | None |

## Results

No numerical results are entered here until the benchmark has been run successfully and the exact output artifact has been inspected. Do not fill this table with expected or illustrative values.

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

## Interpretation

This report will describe only whether the implementation recovered known synthetic data-generating signals under the specified evaluation. It will not be presented as human-subject evidence or as validation of NFOT's causal or biological claims.

## Required before an empirical NFOT claim

- A clearly specified and independently sourced human dataset with appropriate permissions.
- A complete event dictionary and defensible event provenance.
- Verified timing-layer and clock-synchronization information.
- A prespecified outcome horizon and feature window.
- A leakage analysis covering participants, sessions, trials, stimuli and any repeated records.
- An analysis plan frozen before inspecting held-out outcomes.
- Qualified adult supervision and applicable ethics, consent/assent, privacy and safeguarding approvals for any new participant research.
