# C-NFOT-0: Version 8 theory-to-computation claim ledger

**Source of theory mapping:** *Neural Feedback Optimization Theory (NFOT), Version 8 — Final theoretical specification: temporal structure in closed-loop learning systems* (canonical manuscript in the user's Library).
**Repository workstream:** `computational-nfot-foundation`
**Status:** theory mapping; no new mechanism or fitted human-effect model is adopted here.

This ledger distinguishes what v8 defines, what it hypothesizes, what can be implemented directly, and what remains under-specified for a mechanistic computational model.

## 1. Core constructs

| Symbol | v8 definition | Computational representation | Status / constraint |
|---|---|---|---|
| (t_{0,i}) | Protocol-defined onset of first stimulus in trial (i) | Event timestamp with event identity, clock, units, source and provenance | Definition; protocol-specific |
| (t_{d,i}) | Time the system commits and freezes its decision before post-decision delay | Decision-commit event timestamp | Definition; must precede randomized delay |
| (t_{fb,i}) | Protocol-defined feedback-onset event | Feedback-onset event timestamp; preserve software and physical measurement layers | Definition; software marker is not physical pixel onset |
| (L_i) | Write-Back Gap: (t_{fb,i}-t_{0,i}) | Derived interval with validated event linkage | Definition; composite interval |
| (C_i) | Pre-decision interval: (t_{d,i}-t_{0,i}) | Derived interval | Definition; includes evidence acquisition / decision time |
| (D_i) | Post-decision feedback delay: (t_{fb,i}-t_{d,i}) | Derived interval | Definition; the key prospective manipulation |
| (A_i) | Assigned delay or assigned distribution condition | Randomization/protocol record | Must not be replaced by achieved delay |
| (D_i^{sw}) | Software-recorded delay | Difference between specified logged events | Measurement layer only |
| (D_i^{ach}) | Achieved presentation delay | Instrumented presentation event interval | Must state measurement method |
| (D_i^{phys}) | Physical display timing | Independently instrumented visible onset, if needed | Cannot be inferred from callbacks alone |
| (Y_i) | Task outcome; for causal H4, a downstream outcome | Outcome with explicit trial/block horizon | Current-trial correctness cannot be caused by a post-decision intervention |

When valid event order and clock mapping hold:

[
L_i=C_i+D_i.
]

This identity is a mathematical consequence of the definitions, not a cognitive mechanism. The computational construct layer should test it numerically within declared tolerance and reject invalid event order rather than silently repair it.

## 2. Claim ledger

| ID | Claim in v8 | Formal / computational status | Observable prediction or test | Evidence status |
|---|---|---|---|---|
| C0 / scope | Timing profiles, especially distributions of post-decision delays, may contain task-specific information about subsequent performance beyond mean delay and conventional task variables. | Conditional research proposition, not a universal law. | Compare distribution-aware models and interventions against mean-delay and conventional-task baselines. | Hypothesis |
| H1 | Operational timing variables can be extracted reliably and correspond to intended events. | Measurement-validity claim. | Event-linkage accuracy, ordering, clock reconciliation, timing error, missing/ambiguous event rates; validate physical onset if claimed. | Testable measurement claim; not yet established across protocols |
| H2 | WBG may associate with same-trial performance after verified covariate adjustment; examine (C) and (D) separately when available. | v8 specifies a within/between participant logistic mixed model: (operatorname{logit}P(Y_{ij}=1)=alpha+u_j+eta_W(L_{ij}-\bar L_j)+eta_B\bar L_j+\gamma^T X_{ij}). | Source-verified, participant-aware estimation; sensitivity to task difficulty, trial order, participant/session structure, and event provenance. | Historical report only; inferential results not source-reproduced |
| H3 | A prespecified distribution/history feature may improve prediction beyond mean timing and conventional task variables. | Predictive claim; v8 does not prescribe one universal distributional feature or complete learner architecture. | Same participants/outcomes/splits; grouped held-out participants or time-ordered future trials; compare proper scores, calibration and discrimination against baseline. | Hypothesis; requires preregistered feature and evaluation design |
| H4 | At a fixed target mean, assigned delay-distribution variability may affect a prespecified subsequent outcome. | Causal claim; intention-to-treat contrast is primary. Randomize after decision freeze. | Matched-mean low/high-variability intervention; future-trial or fixed-block outcome; manipulation checks for achieved distributions and technical failures. | Prospective test PTSP not run |
| H5 | A result in one BCI task does not establish generality or mechanism. | Generalization/mechanism boundary. | Independent tasks/data; mechanism-specific model plus suitable physiological evidence for biological claims. | Guardrail, not a positive empirical claim |
| OPT | If reliable causal effects are established, choose a task-specific timing policy to maximize a declared downstream objective. | Decision/optimization formulation: (pi^*=\arg\max_{\pi\in\Pi}\mathbb E_\pi[J(Y_{future})]), subject to engineering, measurement and task constraints. | Estimate response surface on training data; evaluate policy on independent held-out data; include constraints and uncertainty. | Future conditional objective; no validated optimizer exists |

## 3. What v8 does and does not specify mathematically

### Specified directly

1. Event-time definitions for (t_0,t_d,t_{fb}) and interval identities (L,C,D).
2. The decomposition (L=C+D), conditional on valid event order and a reconciled clock.
3. Equal-target-mean / unequal-variance condition for the prospective distribution contrast:
   [
   E[D\mid A=lowVar]=E[D\mid A=highVar],
   quad
   Var(D\mid A=lowVar)<Var(D\mid A=highVar).
   ]
4. A candidate observational mixed-effects logistic specification for H2.
5. The high-level predictive comparison for H3 and the intention-to-treat causal contrast for H4.
6. A future task-specific policy objective for optimization.

### Not specified sufficiently to implement as a unique mechanistic NFOT model

- No state-transition equation describes how a timing event changes an internal learner, memory trace, or system state.
- No functional form maps an individual (D_i), its distribution, or its history to (Y_{future}).
- No universal sign or monotonicity is predicted for variability, skew, tails, or delay order.
- No unique primary distributional feature is selected for H3.
- No canonical baseline covariate set, outcome family, policy class (Pi), or objective (J) is fixed for all tasks.
- No biological mechanism is specified or established; (D_i) is not an eligibility trace.

Therefore, implementing an arbitrary decay rule, memory update, eligibility trace, or neural state equation and naming it “NFOT” would exceed the source theory. Such models may be developed as explicitly labelled candidate mechanisms or alternatives, but they must not be silently promoted to the theory itself.

## 4. Computational model family justified by v8

| Model | Role | Minimum formulation | What it tests |
|---|---|---|---|
| M0 | Null/reference | Outcome model with prespecified conventional task covariates, no timing contribution | Whether timing adds anything at all |
| M1 | Mean-delay baseline | M0 plus prespecified mean/level of (D) (and clearly specified (L) only for observational H2) | Whether distributional features add beyond mean |
| M2 | Distributional predictive model | M1 plus one preregistered distribution/history feature computed using past information only | H3 incremental prediction |
| M3 | Causal intervention model | Outcome contrast by randomized assigned distribution condition, analyzed intention-to-treat | H4 causal effect of assignment |
| M4 | Policy/optimizer model | Only after a response surface is identified; optimize a prespecified (J) over deliverable (Pi) | Task-specific optimization |
| M5+ | Mechanistic alternatives | Eligibility-trace, accumulation, or other state-space models, each separately justified and named | Competing explanations; not automatically NFOT |

M0–M4 are computational representations of the v8 claim structure, not evidence that any effect exists. M5+ are candidate explanatory models and require independent theoretical justification.

## 5. Required computational validation

1. **Construct validation:** event identity, clock mapping, ordering, units, trial linkage, interval decomposition, and measurement uncertainty.
2. **Synthetic design validation:** generate matched-target-mean distributions and verify their achieved means/variances and delivery constraints.
3. **Leakage-safe features:** rolling/history features may use only trials available before the prediction time.
4. **Predictive validation:** identical splits and outcomes across M0/M1/M2; participant-grouped or time-ordered evaluation as appropriate; proper scoring rules, calibration, discrimination, paired uncertainty.
5. **Parameter recovery and identifiability:** only for models with explicit parameters and a declared data-generating process.
6. **Model recovery:** distinguish candidate models under realistic noise and sample structures.
7. **Policy evaluation:** never evaluate an optimizer on the same outcomes used to fit its response surface.
8. **Falsification:** report precise null/opposite effects and failed manipulation checks; do not reinterpret them as support.

## 6. Immediate implementation decisions

- C-NFOT-0 is complete as a mapping of the v8 source specification, subject to confirming that this Library manuscript is the canonical version intended for the active repository.
- C-NFOT-1 should implement only event/interval/timing-layer constructs and mathematical invariants.
- C-NFOT-2 should implement transparent M0/M1/M2 analysis interfaces and synthetic validation, without a neural learning mechanism.
- Do not call M2 a mechanistic NFOT model: it is a predictive test of H3.
- Do not implement M4 until a validated causal response surface and explicit objective/constraints exist.
- Keep the historical WBG provenance audit separate from prospective post-decision delay tests.
- Any human-participant validation must be conducted under qualified adult supervision and applicable ethics, consent/assent, privacy and safeguarding requirements.

## 7. Source traceability

Primary source: *Neural Feedback Optimization Theory (NFOT), Version 8 — Final theoretical specification: temporal structure in closed-loop learning systems*, sections 1–10 and references [1]–[8]. The source distinguishes measurement (H1), observational association (H2), incremental prediction (H3), causal downstream effect (H4), generalization/mechanism (H5), and future optimization (Section 5).

Repository context: `src/formal/NFOT/NFOT/Definitions.lean` and `WriteBackGap.lean` currently formalize timestamp/interval arithmetic; they do not formalize the H2–H5 behavioural hypotheses or a neural mechanism.
