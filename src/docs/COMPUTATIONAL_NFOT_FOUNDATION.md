# Computational NFOT: Theory Formalization Plan

**Status:** research-development specification aligned to the NFOT v8 theoretical specification. The v8 claim structure is now mapped in `C_NFOT_0_V8_CLAIM_LEDGER.md`. No unique mechanistic state-transition equation is specified by v8.

## Purpose

This workstream formalizes and tests Neural Feedback Optimization Theory itself. It is not an EXP-001 power-analysis extension and not merely a generic feedback-delay simulator.

The v8 central concern is whether event-defined feedback timing—especially the distribution of post-decision delays—contains task-specific information about subsequent performance beyond mean delay and conventional task variables in a specified closed-loop BCI setting. The framework separates measurement (H1), observational association (H2), incremental prediction (H3), causal downstream effects (H4), generalization/mechanism (H5), and conditional optimization. Do not silently narrow all outcomes to memory.

No biological mechanism is assumed here. Encoding, retention, updating, consolidation, reward processing, and attentional allocation are candidate explanatory levels, not interchangeable labels or established NFOT mechanisms.

## 1. Construct discipline

Keep these quantities distinct:

- Learning-event anchor (t0), as defined by the relevant NFOT operational specification.
- Feedback event (tfb), as defined by that same specification.
- Historical Write-Back Gap (WBG): L = tfb - t0, using the historical event-marker definition and its provenance.
- EXP-001 manipulated interval: response commitment to feedback-presentation onset. This is a related prospective operational test, not a direct manipulation or validation of historical WBG.
- Assigned delay: the planned or randomized value.
- Achieved delay: the interval measured from task event records.
- Physical presentation time: claimable only when supported by an appropriate display/timing measurement method. Software command or callback timestamps are not automatically physical onset measurements.
- Memory outcome: a separately defined downstream outcome, not an implicit synonym for immediate response accuracy.

No module may silently substitute one interval for another. Preserve raw timestamps and provenance separately from derived intervals.

## 2. Questions before equations

1. What is the minimal mathematical statement of NFOT already supported by its v8 theoretical specification?
2. Which variables are state variables, inputs, parameters, observable outputs, and latent quantities?
3. What does NFOT predict that a mean-delay-only account does not?
4. Under what conditions should two schedules with the same mean produce different predictions, if at all?
5. Does NFOT make predictions about individual event timing, schedule distributions, event history, or some combination?
6. What downstream task-performance outcome is predicted, at what time horizon, and under what task conditions?
7. Which predictions are invariant to task scale, parameterization, or timing units?
8. Which predictions can be tested computationally, and which require human data?

These questions are not permission to add claims to NFOT. Proposed extensions must be labelled as extensions until explicitly adopted.

## 3. Model hierarchy

Build a family of explicit models rather than one opaque model.

- M0 — Null timing model: memory outcome does not depend on feedback timing, conditional on declared covariates.
- M1 — Mean-delay model: timing contribution depends on a declared summary such as mean delay, but not dispersion or higher-order distributional properties.
- M2 — Event-level timing model: represents the sequence of learning and feedback events, specifying whether timing acts on individual episodes, accumulates across episodes, or both.
- M3 — NFOT formal model: equations derived from the existing theory, with explicit mechanism and state variables. Implement only after the theory-to-equation mapping has been reviewed.
- M4 — Alternative-mechanism models: clearly labelled alternatives where multiple explanations remain plausible. Do not merge these into NFOT by default.

Extend the model family only when a new model answers a defined theoretical question and has predictions distinguishable from existing models.

## 4. Target architecture

src/computational/
- README.md
- constructs/: events, intervals, schedules
- models/: base model, null model, mean-delay model, event-level model; NFOT model only after equations are specified
- simulation/: episodes, populations, experiments
- evaluation/: predictions, model comparison, parameter recovery, robustness, diagnostics

This is a target architecture, not a claim that these modules already exist. Reuse existing utilities where appropriate; do not duplicate EXP-001 allocation, analysis, or timing code.

### Construct layer
Represent events and intervals with explicit names, units, source, clock identity, and provenance. Reject invalid ordering and ambiguous event definitions. Keep assigned and achieved intervals separate.

### Model layer
Each model must expose its theoretical status (reference, proposed, or adopted NFOT), versioned parameters and valid ranges, equations, required inputs, predicted outputs, assumptions, limitations, and deterministic behavior under a supplied seed where stochasticity is used.

### Simulation layer
Generate synthetic event sequences and outcomes under declared assumptions. Synthetic data must be visibly labelled and never mixed with empirical records.

### Evaluation layer
Evaluate predictive distinction, parameter recovery, identifiability, robustness, calibration where applicable, and failure modes. Report uncertainty and Monte Carlo error. Successful recovery from data generated by a model is not evidence that the model is true.

## 5. Core computational experiments

1. Construct verification: event anchors and interval calculations match the relevant operational definitions.
2. Mean-matched schedule comparison: compare predictions for schedules with equal means but different distributions. This is discriminating only if the candidate theory predicts a difference.
3. Distribution-shape comparison: compare support, skew, tails, or temporal ordering only where theoretically justified.
4. Sequence/history comparison: compare shuffled and ordered schedules with the same marginal delay distribution to test whether order matters under a candidate model.
5. Parameter recovery: generate synthetic data from known parameter values and test recovery.
6. Identifiability: determine whether different parameter combinations produce indistinguishable observable predictions.
7. Model recovery: generate data from each candidate family and test whether comparison procedures identify the generating family.
8. Robustness: vary noise, baseline memory performance, event measurement error, model misspecification, and parameter ranges.
9. Ablation: remove one proposed mechanism or term at a time and quantify which predictions change.

Every experiment needs a written question, prespecified simulation assumptions, output metrics, and interpretation limits before results are inspected.

## 6. Model comparison standards

Compare NFOT against simpler and plausible alternatives. Depending on the eventual observation model, metrics may include held-out log score, predictive error, calibration, and information criteria. Choose metrics to match the data structure and specify them before final comparison.

Use held-out participants, sequences, or design configurations, as appropriate. Do not split repeated rows in a way that leaks participant identity or shared simulation conditions across partitions.

A more complex NFOT model is not supported merely because it fits its own synthetic data. Require distinguishable predictions against M0 and M1, parameter recovery, model recovery against alternatives, robustness to plausible misspecification, transparent complexity accounting, and explicit failure conditions.

## 7. Relationship to existing NFOT work

- Historical WBG analysis remains a bounded derived-data/provenance audit, not a causal validation dataset.
- The existing timeline simulator is deterministic schedule arithmetic, not a cognitive model.
- The EXP-001 design-comparison simulator evaluates synthetic operating characteristics of a proposed experiment. It is not a model of NFOT's cognitive mechanism.
- EXP-001 remains a related prospective empirical operational test. Its response-commitment-to-feedback-onset manipulation must not be relabelled historical WBG.
- Existing formal definitions and Lean proofs should be reused where they genuinely formalize shared mathematical constructs. A proof of arithmetic or distributional properties does not prove a cognitive mechanism.
- NFOT-CL, if developed, may be a surrogate for computationally expensive simulation outputs. It predicts the reference simulator's outputs; it is not independent evidence for a human memory theory.

## 8. Evidence labels

Label every output and manuscript claim as one of:
- Definition: stipulated construct or operational rule.
- Mathematical result: follows from stated assumptions and derivation.
- Simulation result: generated under an explicit synthetic process.
- Empirical result: estimated from observed data with documented provenance.
- Hypothesis: proposed claim awaiting discrimination or empirical testing.

Never describe simulation as biological validation, evidence of a neural mechanism, or an observed human effect.

## 9. Milestones

### C-NFOT-0 — Theory-to-computation map
Create a claim ledger mapping each central NFOT claim to its source, formal variables, mathematical status, predicted observable, and unresolved ambiguity. Acceptance: no central equation is introduced without a traceable theoretical claim.

### C-NFOT-1 — Construct and event layer
Implement validated event, interval, and schedule representations with provenance and tests. Acceptance: historical WBG and EXP-001's manipulated interval cannot be conflated; assigned and achieved intervals remain distinct.

### C-NFOT-2 — Reference models
Implement M0 and M1, then an event-level reference model only where assumptions are fully stated. Acceptance: documented equations, deterministic tests, synthetic-data labels, and distinguishable expected behavior.

### C-NFOT-3 — NFOT model specification
Translate the claim ledger into candidate equations and review the mechanism, state variables, and predictions before implementation. Acceptance: each equation maps to an adopted claim or is labelled a proposed extension.

### C-NFOT-4 — Computational validation
Complete parameter recovery, identifiability, model recovery, ablations, robustness, and held-out model comparison. Acceptance: uncertainty and failure modes are reported without unsupported biological interpretation.

### C-NFOT-5 — Empirical bridge
Map computational predictions to a feasible prospective protocol and identify which predictions EXP-001 can and cannot test. Acceptance: estimand, operational interval, timing measurement, and predicted outcome correspond without construct substitution.

## Immediate next task

Do not begin by coding an arbitrary memory-update equation. First produce the C-NFOT-0 claim ledger from existing NFOT theory documents and formal definitions. That review determines what the actual NFOT model must compute.

No human data collection is required for these computational milestones. Any later human-participant research requires qualified adult supervision and all applicable ethics review, guardian permission, consent/assent, safeguarding, and privacy arrangements.
