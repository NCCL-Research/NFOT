# NFOT-01 — Computational Theory Specification

**Status:** Proposed foundation specification  
**Version:** 0.1  
**Scope:** Theory-level computational architecture; not a validated biological model

## 1. Research identity

Neural Feedback Optimization Theory (NFOT) investigates relationships between feedback timing and scheduling, evolving learning states, and subsequent learning and memory outcomes.

**Central research question:** Under what conditions do feedback timing and temporal scheduling influence learning-state evolution and subsequent memory, and when can feedback policies be adapted to improve a prespecified learning objective?

NFOT is a research programme, not a claim that one specific computational mechanism has already been established biologically.

## 2. Construct boundaries

The historical Write-Back Gap (WBG) and prospective EXP-001 manipulated interval must remain distinct.

Historical WBG:
`L = t_fb - t_0`

Here, `t_0` and `t_fb` retain the historical event-marker definitions used in the source analysis.

Prospective EXP-001 interval:
`D = t_feedback_onset - t_response_commitment`

EXP-001 manipulates response-commitment-to-feedback-onset timing. It does not directly manipulate or validate historical WBG. The two constructs may motivate related questions but are not interchangeable measurements.

The existing EXP-001 candidate schedules also differ in support and range as well as dispersion. Their comparison must not be described as an isolated causal test of variance.

## 3. Theoretical ontology

| Symbol | Construct | Definition |
|---|---|---|
| `t_0` | Learning event | Operationally defined event associated with a learning episode |
| `t_fb` | Feedback onset | Time feedback becomes available |
| `L` | Historical WBG | Historical event-marker interval |
| `D` | Prospective delay | EXP-001 response-commitment-to-feedback-onset interval |
| `x_{i,t}` | Latent learning state | Unobserved state representation for learner `i` at episode `t` |
| `u_{i,t}` | Task input | Stimulus, task context, or learning opportunity |
| `f_{i,t}` | Feedback | Information delivered following an episode |
| `y_{i,t}` | Observation | Measured behavioural or task outcome |
| `M_i` | Memory outcome | Prespecified subsequent retention or recall measure |
| `\pi` | Feedback policy | Rule assigning feedback schedules or delays |

Latent cognitive states are modelling constructs. They must not be treated as directly observed biological quantities unless independently measured and validated.

## 4. General dynamical formulation

A candidate partially observed state-space formulation is:

`x_{i,t+1} = g_\theta(x_{i,t}, u_{i,t}, d_{i,t}, f_{i,t}) + \epsilon_{i,t}`

`y_{i,t} = h_\theta(x_{i,t}) + \eta_{i,t}`

where:

- `g_theta` specifies candidate state-transition dynamics.
- `h_theta` maps latent state to observable outcomes.
- `epsilon` represents process variation.
- `eta` represents observation error.
- `d` represents the explicitly defined interval used by a particular experiment.

This is a modelling scaffold, not an established biological mechanism. The functions, state dimensions, noise distributions, and parameter constraints must be justified and compared rather than selected solely for computational convenience.

## 5. Feedback-policy objective

A general policy-evaluation problem is:

`pi_star = argmax_{pi in Pi} E_pi[J(x_1:T, y_1:T)]`

Here, `Pi` is the set of admissible policies and `J` is a prespecified objective. The objective must distinguish immediate performance, learning across episodes, subsequent associative recall, and longer-term retention where those outcomes are relevant.

NFOT must not assume that maximizing immediate task performance maximizes subsequent memory. Policy comparisons must specify their target population, constraints, time horizon, and outcome before optimization.

## 6. Candidate competing model families

These are candidate model families for comparison, not established NFOT mechanisms.

### Model A — Fixed-delay model

Feedback effects depend primarily on the absolute delay:

`E(M) = f(D)`

### Model B — State-dependent model

Feedback effects depend on delay and the learner's state when feedback arrives:

`E(M) = f(D, S(t_fb))`

### Model C — Temporal-history model

Feedback effects depend on the sequence or history of preceding delays and events:

`E(M) = f(D_1, D_2, ..., D_t)`

### Model D — Adaptive-policy model

The delay is selected using an estimate of the learner's current state:

`D_t = pi(S_hat_t)`

Model comparison must assess predictive distinguishability and parameter identifiability. If candidate models make indistinguishable predictions under the available design, the result is an identifiability limitation, not evidence that one mechanism is correct.

## 7. Computational architecture

The implementation should separate theory-level models from experiment-specific code.

| Module | Responsibility |
|---|---|
| `state_space` | Latent-state dynamics and observation models |
| `feedback_models` | Competing feedback mechanisms |
| `schedule_engine` | Fixed, variable, and adaptive schedules |
| `memory_models` | Associative learning and subsequent recall |
| `simulation` | Reproducible synthetic experiments |
| `model_recovery` | Parameter and model identifiability |
| `ablation` | Contribution of individual components |
| `robustness` | Noise, misspecification, and sensitivity |
| `inference` | Estimation, uncertainty, and model comparison |
| `validation` | Prediction checks and falsification tests |

EXP-001 is one prospective operational test motivated by NFOT. It is not the theory itself. Historical BCI analyses are bounded observational evidence and must not be represented as causal validation.

## 8. Candidate predictions

The following are provisional hypotheses to refine and preregister where appropriate.

- **NFOT-P01:** Equal mean feedback delays need not produce equivalent memory outcomes when their temporal distributions differ. EXP-001 is relevant, but its two regimens differ in support and range as well as dispersion.
- **NFOT-P02:** The relationship between feedback delay and subsequent recall may depend on learner state.
- **NFOT-P03:** The feedback-schedule optimum for immediate performance may differ from the optimum for subsequent recall.
- **NFOT-P04:** Temporal history may explain outcomes beyond mean delay alone.
- **NFOT-P05:** An adaptive feedback policy may outperform a fixed policy in some heterogeneous learning environments.

Each prediction requires explicit conditions, measurable outcomes, a comparison model, and a possible disconfirming result. These hypotheses are not established findings.

## 9. Validation programme

1. **Parameter recovery:** Generate data from known parameter values and assess bias, uncertainty, and recovery across the intended parameter space.
2. **Model recovery:** Generate data under each candidate model and test whether the analysis can identify the generating family.
3. **Identifiability:** Determine which parameters and mechanisms can be distinguished under each proposed observation and experimental design.
4. **Ablation:** Remove model components and evaluate changes in predictive performance and calibration.
5. **Sensitivity analysis:** Vary assumptions, parameter ranges, initial conditions, and noise.
6. **Misspecification:** Test behaviour when the true generating process is absent from the candidate model set.
7. **Out-of-sample prediction:** Evaluate predictions on held-out synthetic conditions and, when available, independent empirical observations.
8. **Falsification:** Document results that contradict individual predictions and specify how theory revisions are distinguished from post hoc accommodation.

Passing software tests is necessary but does not establish scientific validity. Synthetic recovery is conditional on the data-generating assumptions and does not demonstrate biological truth.

## 10. Evidence and integrity boundaries

- Historical derived tables are not raw EEG.
- Historical event markers are not automatically physical display-onset measurements.
- WBG and flash count are perfectly coupled in the currently documented 444-row derived table; their separate effects are not identifiable from that table.
- EXP-001 has not been conducted; its protocol and task materials remain drafts.
- Simulation outputs are assumption-based and are not empirical observations, biological validation, or a substitute for operating-characteristic evaluation.
- No causal effect, biological mechanism, or clinical benefit is established.
- Human-participant research requires appropriate qualified adult supervision, ethics review, guardian permission, consent/assent, safeguarding, and privacy arrangements before recruitment.

## 11. Completion criteria for NFOT-01

NFOT-01 should not be considered complete until:

- All constructs have operational definitions and explicit boundaries.
- Candidate model families have mathematical specifications and documented assumptions.
- Predictions have conditions and disconfirming outcomes.
- The relationship between theory-level models and EXP-001 is documented.
- A validation plan covers parameter recovery, model recovery, identifiability, ablation, sensitivity, misspecification, and out-of-sample prediction.
- The proposed implementation architecture has interfaces and tests.
- Claims are traceable to either mathematical derivation, synthetic results, or empirical evidence, with those evidence types clearly separated.

## 12. Next research milestone

The next milestone is a model-comparison design: specify minimal executable versions of the competing model families, determine which experimental conditions make their predictions distinguishable, and build parameter/model-recovery tests before interpreting simulated performance differences as support for NFOT.
