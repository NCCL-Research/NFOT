# Computational NFOT

This directory is the computational-theory workstream for Neural Feedback Optimization Theory.

Its purpose is to formalize and test NFOT's actual v8 claims as executable, falsifiable constructs and models—not merely to simulate an experimental schedule or statistical power.

**Current status:** C-NFOT-0 theory mapping and C-NFOT-1 event/interval constructs are implemented. C-NFOT-2's ten-seed synthetic benchmark completed successfully with unit tests and an archived CI artifact (workflow 51397589243). The results are method-validation evidence only.

## Start here

- ../docs/C_NFOT_0_V8_CLAIM_LEDGER.md — maps v8 claims, variables, equations, evidence status and under-specified elements.
- ../docs/COMPUTATIONAL_NFOT_FOUNDATION.md — architecture, validation standards and milestones.

## Construct layer

- events.py defines EventTime and explicit software-recorded, achieved-presentation and physical-display measurement layers.
- intervals.py defines measured intervals, a distinct AssignedDelay type, the v8 L/C/D decomposition, and checks L = C + D.
- distributions.py summarizes finite non-negative delay schedules and checks the v8 equal-mean / unequal-population-variance contrast. This is schedule arithmetic only, not an outcome model.
- Interval derivation rejects cross-trial pairing, mismatched units, mismatched clocks, mismatched measurement layers and negative durations.
- Assigned delays are not represented as measured intervals and cannot be silently substituted for achieved timing.

## Scientific guardrails

- v8 distinguishes WBG L = tfb - t0, pre-decision interval C = td - t0, and post-decision delay D = tfb - td; where valid, L = C + D.
- Historical event-marker WBG and prospective post-decision delay remain distinct.
- H1 measurement, H2 observational association, H3 incremental prediction, H4 causal downstream effect, H5 generalization/mechanism, and conditional policy optimization are separate claim levels.
- No arbitrary eligibility-trace or memory-update equation may be labelled NFOT; mechanistic models remain explicit alternatives until independently justified.
- Simulations are synthetic and cannot establish a human performance effect or biological mechanism.

## Synthetic H3 benchmark

- benchmark.py builds controlled null, mean-signal, variability-signal and sequence-signal synthetic worlds.
- M0/M1/M2 are evaluated on identical participant-grouped folds.
- Timing-history features are strictly past-only; current-trial and future delays are excluded.
- Standardization is fit on training folds only.
- Metrics include ROC AUC, Brier score and log loss.
- run_benchmark.py runs ten deterministic seed replicates and writes per-seed records plus across-seed Monte Carlo summaries.
- Ten-seed results and interpretation: ../docs/C_NFOT_2_SYNTHETIC_BENCHMARK_REPORT.md.

Protocol: ../docs/C_NFOT_2_SYNTHETIC_BENCHMARK_PROTOCOL.md
Results template: ../docs/C_NFOT_2_SYNTHETIC_BENCHMARK_REPORT.md

This is synthetic method validation only. No human outcome data or biological mechanism is represented.
