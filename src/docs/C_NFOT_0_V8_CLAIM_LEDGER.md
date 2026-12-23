# C-NFOT-0: Version 8 theory-to-computation claim ledger

**Source:** *Neural Feedback Optimization Theory (NFOT), Version 8 — Final theoretical specification: temporal structure in closed-loop learning systems*, retrieved from the user's Library.
**Workstream:** computational-nfot-foundation
**Status:** theory mapping; no new mechanism or fitted human-effect model is adopted here.

This ledger distinguishes what v8 defines, what it hypothesizes, what can be implemented directly, and what remains under-specified for a mechanistic computational model.

## 1. Core constructs

| Symbol | v8 definition | Computational representation | Constraint |
|---|---|---|---|
| t0_i | Protocol-defined onset of first stimulus in trial i | Event timestamp with event identity, clock, units, source and provenance | Protocol-specific |
| td_i | Time the system commits and freezes its decision before post-decision delay | Decision-commit event timestamp | Must precede randomized delay |
| tfb_i | Protocol-defined feedback-onset event | Feedback-onset timestamp; preserve software and physical measurement layers | Software marker is not physical pixel onset |
| L_i | Write-Back Gap: tfb_i - t0_i | Derived interval with validated event linkage | Composite interval |
| C_i | Pre-decision interval: td_i - t0_i | Derived interval | Includes evidence acquisition / decision time |
| D_i | Post-decision feedback delay: tfb_i - td_i | Derived interval | Key prospective manipulation |
| A_i | Assigned delay or assigned distribution condition | Randomization/protocol record | Not interchangeable with achieved delay |
| D_sw | Software-recorded delay | Difference between specified logged events | Measurement layer only |
| D_ach | Achieved presentation delay | Instrumented presentation event interval | State measurement method |
| D_phys | Physical display timing | Independently instrumented visible onset, if needed | Cannot be inferred from callbacks alone |
| Y_i | Task outcome; for causal H4, a downstream outcome | Outcome with explicit trial/block horizon | Current-trial correctness cannot be caused by a post-decision intervention |

Where event order and clock mapping are valid: **L = C + D**. This is an algebraic identity, not a cognitive mechanism. The construct layer must test it and reject invalid ordering rather than silently repair it.

## 2. Claim ledger

| ID | Claim in v8 | Formal / computational status | Observable prediction or test | Evidence status |
|---|---|---|---|---|
| C0 / scope | Timing profiles, especially distributions of post-decision delays, may contain task-specific information about subsequent performance beyond mean delay and conventional task variables. | Conditional proposition, not a universal law. | Compare distribution-aware models and interventions against mean-delay and conventional-task baselines. | Hypothesis |
| H1 | Operational timing variables can be extracted reliably and correspond to intended events. | Measurement-validity claim. | Event-linkage accuracy, ordering, clock reconciliation, timing error, missing/ambiguous event rates; validate physical onset if claimed. | Testable; not established across protocols |
| H2 | WBG may associate with same-trial performance after verified covariate adjustment; examine C and D separately when available. | v8 gives a within/between participant logistic mixed model: logit(P(Y_ij=1)) = alpha + u_j + beta_W*(L_ij - mean_L_j) + beta_B*mean_L_j + gamma'X_ij. | Source-verified, participant-aware estimation; sensitivity to task difficulty, trial order, participant/session structure, and event provenance. | Historical report only; inferential results not source-reproduced |
| H3 | A prespecified distribution/history feature may improve prediction beyond mean timing and conventional task variables. | Predictive claim; v8 does not prescribe one universal feature or complete learner architecture. | Same participants/outcomes/splits; grouped held-out participants or time-ordered future trials; proper scores, calibration and discrimination against baseline. | Hypothesis; feature and evaluation design must be prespecified |
| H4 | At a fixed target mean, assigned delay-distribution variability may affect a prespecified subsequent outcome. | Causal claim; intention-to-treat contrast is primary. Randomize after decision freeze. | Matched-mean low/high-variability intervention; future-trial or fixed-block outcome; manipulation checks for achieved distributions and technical failures. | PTSP not run |
| H5 | A result in one BCI task does not establish generality or mechanism. | Generalization/mechanism boundary. | Independent tasks/data; mechanism-specific model plus suitable physiological evidence for biological claims. | Guardrail |
| OPT | If reliable causal effects are established, choose a task-specific timing policy to maximize a declared downstream objective. | Future policy objective: pi* = argmax_pi E_pi[J(Y_future)], subject to engineering, measurement and task constraints. | Estimate response surface on training data; evaluate policy on independent held-out data; include constraints and uncertainty. | No validated optimizer exists |

## 3. What v8 specifies mathematically

1. Event-time definitions for t0, td and tfb, and interval identities L, C and D.
2. The decomposition L = C + D, conditional on valid event order and reconciled clocks.
3. The prospective equal-target-mean / unequal-variance contrast:
   - E[D | A=lowVar] = E[D | A=highVar]
   - Var(D | A=lowVar) < Var(D | A=highVar)
4. A candidate observational mixed-effects logistic specification for H2.
5. High-level predictive comparison for H3 and intention-to-treat causal contrast for H4.
6. A future task-specific policy objective for optimization.

## 4. What v8 does not specify sufficiently for a unique mechanistic model

- No state-transition equation describes how a timing event changes an internal learner, memory trace, or system state.
- No functional form maps an individual D, its distribution, or its history to a future outcome.
- No universal sign or monotonicity is predicted for variability, skew, tails, or delay order.
- No unique primary distributional feature is selected for H3.
- No canonical baseline covariate set, outcome family, policy class, or objective is fixed for all tasks.
- No biological mechanism is specified or established; D is not an eligibility trace.

Therefore, implementing an arbitrary decay rule, memory update, eligibility trace, or neural state equation and naming it “NFOT” would exceed the source theory. Such models may be developed as explicitly labelled candidate mechanisms or alternatives, but must not be silently promoted to the theory itself.

## 5. Computational model family justified by v8

| Model | Role | Minimum formulation | What it tests |
|---|---|---|---|
| M0 | Null/reference | Outcome model with prespecified conventional task covariates, no timing contribution | Whether timing adds anything |
| M1 | Mean-delay baseline | M0 plus prespecified mean/level of D; use L only for clearly specified observational H2 | Whether distributional features add beyond mean |
| M2 | Distributional predictive model | M1 plus one preregistered distribution/history feature using past information only | H3 incremental prediction |
| M3 | Causal intervention model | Outcome contrast by randomized assigned distribution condition, analyzed intention-to-treat | H4 causal effect of assignment |
| M4 | Policy/optimizer model | Only after a response surface is identified; optimize a prespecified objective over deliverable policies | Task-specific optimization |
| M5+ | Mechanistic alternatives | Eligibility-trace, accumulation, or other state-space models, each separately justified and named | Competing explanations; not automatically NFOT |

M0–M4 represent the v8 claim structure; they are not evidence that any effect exists. M5+ are candidate explanatory models requiring independent theoretical justification.

## 6. Required computational validation

1. **Construct validation:** event identity, clock mapping, ordering, units, trial linkage, interval decomposition, and measurement uncertainty.
2. **Synthetic design validation:** generate matched-target-mean distributions and verify achieved means/variances and delivery constraints.
3. **Leakage-safe features:** rolling/history features may use only trials available before prediction time.
4. **Predictive validation:** identical splits and outcomes across M0/M1/M2; participant-grouped or time-ordered evaluation; proper scores, calibration, discrimination and paired uncertainty.
5. **Parameter recovery and identifiability:** only for models with explicit parameters and a declared data-generating process.
6. **Model recovery:** distinguish candidate models under realistic noise and sample structures.
7. **Policy evaluation:** never evaluate an optimizer on the same outcomes used to fit its response surface.
8. **Falsification:** report precise null/opposite effects and failed manipulation checks; do not reinterpret them as support.

## 7. Immediate implementation decisions

- C-NFOT-0 is mapped against the v8 source specification, subject to confirming that this Library manuscript is the canonical version intended for the active repository.
- C-NFOT-1 implements event, interval and timing-layer constructs plus mathematical invariants.
- C-NFOT-2 implements transparent M0/M1/M2 analysis interfaces and synthetic validation, without a neural learning mechanism.
- M2 is a predictive test of H3, not a mechanistic NFOT model.
- Do not implement M4 until a validated causal response surface and explicit objective/constraints exist.
- Keep the historical WBG provenance audit separate from prospective post-decision delay tests.
- Any human-participant validation requires qualified adult supervision and applicable ethics, consent/assent, privacy and safeguarding arrangements.

## 8. Source traceability

Primary source: *Neural Feedback Optimization Theory (NFOT), Version 8 — Final theoretical specification: temporal structure in closed-loop learning systems*, sections 1–10 and references [1]–[8]. The source separates measurement (H1), observational association (H2), incremental prediction (H3), causal downstream effect (H4), generalization/mechanism (H5), and future optimization (Section 5).

Repository context: src/formal/NFOT/NFOT/Definitions.lean and WriteBackGap.lean currently formalize timestamp/interval arithmetic; they do not formalize H2–H5 behavioural hypotheses or a neural mechanism.
