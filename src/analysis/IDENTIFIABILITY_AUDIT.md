# NFOT feedback-delay identifiability audit

Run against the historical derived trial table:

```bash
python analysis/identifiability_audit.py "data/historical_bigp3bci/pooled_trials_full (1).csv" --output results/identifiability_audit.json
pytest tests/test_identifiability_audit.py
```

This analysis tests whether the historical feedback-delay variable (`L_s`) can
be statistically separated from `n_flashes`. It checks the affine relation
and the rank of the two-predictor design both globally and after
within-participant centring.

A perfect affine alias means the historical table cannot estimate separate
coefficients for delay and flash count in a model that includes an intercept.
The full design matrix `[1, L_s, n_flashes]` is rank-deficient whenever
`L_s = a + b * n_flashes` exactly, including when the intercept `a` is
nonzero. Looking only at the rank of the two predictor columns is insufficient:
those two columns can have rank 2 even though the full model is not identifiable.
The audit therefore uses the full design-matrix rank for global estimability
and the rank of within-participant-centred predictors for within-participant
estimability.

A perfect alias does **not** show that feedback timing has no effect. It means
the dataset does not contain the independent variation needed to distinguish
the two explanations.

The input table is derived data. This audit does not validate the original
event markers, reconstruct EEG, establish causality, or test a neural
mechanism.

## Extraction-code interpretation

The repository's historical extractor, `src/vampirebci/nfot_final.py`, constructs both quantities from the same `StimulusBegin` rising-edge sequence. It counts the edges between the previous feedback marker and the current `DisplayResults` rising edge, sets `t0` to the first counted edge, and computes `L = (tfb - t0) / fs`.

Therefore, the observed exact relation is not merely an external covariate correlation: the duration and flash count share their event source and construction. In this dataset, the 125 ms-per-flash relation leaves no independent variation with which to estimate a feedback-timing contribution separately.

This also means the historical `L_s` interval begins at the first stimulus/flash event and ends at the feedback marker. It is not, on the extractor's own event definitions, a separately measured post-response waiting interval. A future experiment must timestamp the response/commitment event and feedback presentation separately if its target estimand is response-to-feedback delay.

This is a source-code interpretation of the repository's extractor plus an exact check of the derived table. Physical display onset, event-channel sampling semantics, and the biological timing of feedback remain unverified.
