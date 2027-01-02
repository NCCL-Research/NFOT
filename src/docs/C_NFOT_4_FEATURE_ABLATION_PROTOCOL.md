# C-NFOT-4: Timing-history feature ablation protocol

**Status:** prespecified computational ablation; synthetic data only.  
**Implementation:** `src/computational/ablation.py`.  
**Tests:** `tests/test_computational_ablation.py`.

## Objective

The reference M2 model adds two timing-history summaries at once: the standard deviation of past delays and their lag-one autocorrelation. A full-model improvement cannot show which summary carries the recoverable signal. This ablation separates their contributions.

## Models

| Model | Features beyond task baseline |
|---|---|
| M0 | None |
| M1_MEAN | Past-window mean |
| M2_SD | Past-window mean + past-window standard deviation |
| M2_LAG1 | Past-window mean + lag-one autocorrelation |
| M2_FULL | Past-window mean + standard deviation + lag-one autocorrelation |

All history features use the same fixed, strictly prior 12-trial window in the reference configuration. The current and future delays are excluded. Every model is evaluated on the same observations and participant-grouped folds. Standardization is performed using training-fold statistics only.

## Synthetic scenarios

The four data-generating scenarios are unchanged from C-NFOT-2:

- null;
- mean signal;
- variability signal;
- sequence signal.

Ten deterministic seeds are used by default. The ablation is a diagnostic of feature recovery under the specified simulation, not evidence that these features predict human learning.

## Metrics and contrasts

Report ROC AUC, Brier score and log loss for all five models. Report paired per-seed differences against M1_MEAN for M2_SD, M2_LAG1 and M2_FULL. Interpret AUC increases as improved ranking and decreases in Brier score/log loss as improved probabilistic prediction. Do not rely on AUC alone.

Expected qualitative pattern under the constructed worlds:

- Null: no systematic benefit from timing-history additions.
- Mean signal: M1_MEAN should improve over M0; adding SD or lag-1 should not be required.
- Variability signal: M2_SD should recover the planted signal.
- Sequence signal: M2_LAG1 should recover the planted signal.

These are design checks, not confirmatory hypotheses about humans. Finite-sample variation may produce deviations; report the actual results rather than forcing the expected pattern.

## Reproduction

From the repository root:

```bash
python -m unittest discover -s tests -v
python -m src.computational.ablation --seed 20270102 --replicates 10 --output outputs/nfot_h3_feature_ablation.json
```

Archive the complete JSON output and record the commit SHA and workflow run. Do not overwrite previous outputs.

## Interpretation boundary

A successful ablation shows that the code distinguishes the planted variability and sequence signals under the simulated assumptions. It does not establish a causal timing effect, a memory benefit, a neural mechanism, or an optimal feedback schedule.
