# Computational NFOT

This directory is the computational-theory workstream for Neural Feedback Optimization Theory.

Its purpose is to formalize NFOT's actual claims as executable, falsifiable models—not merely to simulate EXP-001's experimental schedule or statistical power.

**Status:** C-NFOT-0 theory mapping completed against the v8 framework; C-NFOT-1 construct implementation is next. v8 does not define a unique neural or learner-state update equation.

Start with ../docs/C_NFOT_0_V8_CLAIM_LEDGER.md for the source-to-computation mapping, then ../docs/COMPUTATIONAL_NFOT_FOUNDATION.md for architecture, validation standards, and milestones.

## Guardrails

- v8 distinguishes WBG `L = tfb - t0`, pre-decision interval `C = td - t0`, and post-decision delay `D = tfb - td`; where valid, `L = C + D`.
- Historical event-marker WBG and prospective post-decision delay remain distinct.
- Assigned delays are not achieved delays; software timestamps are not automatically physical display-onset measurements.
- Simulations are synthetic and cannot establish a human memory effect or biological mechanism.
- H1 measurement, H2 observational association, H3 incremental prediction, H4 causal downstream effect, H5 generalization/mechanism, and conditional policy optimization are separate claim levels.
- No arbitrary eligibility-trace or memory-update equation may be labelled NFOT; mechanistic models remain explicit alternatives until independently justified.
