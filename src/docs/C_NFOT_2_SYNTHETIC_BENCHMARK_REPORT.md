# C-NFOT-2: Synthetic benchmark report

**Status:** ten-seed synthetic benchmark completed successfully.
**Evidence class:** synthetic computational method validation only.
**Workflow run:** [51397589243](https://github.com/NCCL-Research/NFOT/actions/runs/51397589243)
**Artifact:** `nfot-h3-synthetic-results` (10 seeds × 4 scenarios; archived by GitHub Actions).

## Run record

| Field | Value |
|---|---|
| Code commit | `6da2794989cdad38e01594b6a349b5020181a7d2` |
| Seeds | 20261223–20261232 (10) |
| Synthetic participants per seed | 60 |
| Trials per participant | 120 |
| Past-delay window | 12 trials |
| Cross-validation | 5-fold participant-grouped |
| Models | M0, M1, M2 |
| Scenarios | Null, mean, variability, sequence |
| Outcomes | Synthetic binary outcomes |
| Human data | None |

Each seed contributes 6,480 observations per scenario. Across 10 seeds and four separate scenarios, the benchmark evaluates 259,200 synthetic trial-outcome rows (64,800 per scenario). Monte Carlo intervals below describe variation across ten synthetic seeds. They are not participant-level confidence intervals and do not quantify uncertainty in a human effect.

## Results across ten seeds

Values are across-seed means. AUC intervals are 95% Monte Carlo intervals across seeds. Lower Brier and log loss are better.

| Scenario | Model | Mean AUC | AUC Monte Carlo 95% interval | Brier | Log loss |
|---|---|---:|---:|---:|---:|
| Null | M0 | 0.6311 | 0.6283–0.6340 | 0.2368 | 0.6661 |
| Null | M1 | 0.6312 | 0.6283–0.6340 | 0.2367 | 0.6660 |
| Null | M2 | 0.6292 | 0.6253–0.6331 | 0.2370 | 0.6666 |
| Mean signal | M0 | 0.6227 | 0.6188–0.6266 | 0.2382 | 0.6690 |
| Mean signal | M1 | 0.6585 | 0.6554–0.6617 | 0.2309 | 0.6538 |
| Mean signal | M2 | 0.6583 | 0.6551–0.6616 | 0.2310 | 0.6539 |
| Variability signal | M0 | 0.6189 | 0.6131–0.6248 | 0.2267 | 0.6449 |
| Variability signal | M1 | 0.6189 | 0.6133–0.6246 | 0.2267 | 0.6448 |
| Variability signal | M2 | 0.6825 | 0.6757–0.6894 | 0.2143 | 0.6176 |
| Sequence signal | M0 | 0.6311 | 0.6251–0.6370 | 0.2329 | 0.6579 |
| Sequence signal | M1 | 0.6307 | 0.6248–0.6367 | 0.2329 | 0.6580 |
| Sequence signal | M2 | 0.6477 | 0.6430–0.6523 | 0.2296 | 0.6508 |

## Interpretation

1. **Null behaviour:** M1 is essentially indistinguishable from M0 in this synthetic null. M2 is slightly worse on average, consistent with the cost of adding features that carry no outcome signal. This is a useful guard against assuming that more timing features must improve prediction.
2. **Mean signal:** M1 improves substantially over M0. M2 does not improve over M1. The benchmark therefore distinguishes a mean-delay signal from an incremental distributional signal.
3. **Variability signal:** M2 improves over M0 and M1 when the synthetic outcome-generating process explicitly depends on past-delay variability.
4. **Sequence signal:** M2 improves over M0 and M1 when the synthetic outcome-generating process explicitly depends on temporal autocorrelation.
5. The expected recovery pattern is present in these specified artificial worlds. This validates a narrow property of the software/evaluation pipeline, not the correctness of NFOT's human-level claims.

## Limitations

- Ten seeds are a modest computational replication count; the intervals quantify seed-to-seed variation only.
- The data-generating processes were authored to contain the signals that the models are expected to recover. This is not an independent test of whether those signals exist in real tasks.
- The feature set and logistic learner are a reference benchmark, not a unique model derived by v8.
- The simulation does not model all sources of real BCI timing error, missingness, participant heterogeneity, nonstationarity, task-specific confounding or measurement failure.
- No human data, neural data, causal intervention or biological mechanism is represented.
- M2 is a predictive feature-bundle comparison; the present results do not identify which individual M2 feature carries the gain.

## Required before an empirical NFOT claim

- A clearly specified and independently sourced dataset with appropriate permissions.
- A complete event dictionary and defensible event provenance.
- Verified timing-layer and clock-synchronization information.
- A prespecified outcome horizon and feature window.
- A leakage analysis covering participants, sessions, trials, stimuli and repeated records.
- An analysis plan frozen before inspecting held-out outcomes.
- Qualified adult supervision and applicable ethics, consent/assent, privacy and safeguarding approvals for any new participant research.
