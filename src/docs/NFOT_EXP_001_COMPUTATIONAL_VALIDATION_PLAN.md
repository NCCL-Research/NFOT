# NFOT-EXP-001: Computational Validation Plan

**Status:** prespecification plan; no simulation results reported  
**Branch:** `research/exp001-design-validation`  
**Purpose:** validate the proposed experimental design and analysis before choosing a confirmatory sample size or collecting participant data.

## 1. Why computational validation is needed

The current `src/analysis/power_sensitivity.py` is a useful scenario-based starting point, but its paired within-participant analysis does not match the preferred parallel-group candidate. It does not yet reproduce participant-level allocation, episode/item structure, missingness, timing failures, or persistent learning effects.

The next simulator must compare participant-randomized parallel groups against episode-randomized and block-crossover alternatives under common data-generating scenarios. It must generate data using each design's actual allocation mechanism and analysis. It must not be presented as empirical evidence about real learners.

## 2. Validation questions

1. Under a true null treatment effect, does the planned primary analysis maintain its nominal Type I error?
2. Under prespecified nonzero effects, what is the estimated power across plausible participant and item heterogeneity?
3. How much do serial position, learning, fatigue, and carryover assumptions change the operating characteristics?
4. Does the randomization test reproduce the actual constrained assignment mechanism?
5. How do missing recall responses and timing failures affect bias, precision, and power?
6. How sensitive are estimates and intervals to the chosen analysis and estimand?
7. Which design parameters most strongly determine power and interval width?

## 3. Simulation unit and data structure

The base simulation unit is one synthetic study. Each study contains independently randomized participants and repeated learning episodes. For the parallel design, a participant receives one schedule for the whole session. The alternative episode-randomized and block-crossover designs are comparison arms in the design simulation, not assumed primary designs.

Each episode should retain at least:
- synthetic participant, block, episode, and item identifiers;
- serial position and randomized item identity;
- assigned condition and assigned delay;
- response-commitment time;
- feedback command and presentation timestamps;
- achieved feedback delay and feedback duration;
- recall prompt time and recall outcome;
- missingness and technical-failure indicators;
- prior condition history and any prespecified carryover state.

The simulator should emit a tidy episode-level table compatible with the eventual analysis input schema. Synthetic data must be unmistakably labeled as simulated.

## 4. Data-generating process

Use an explicit, documented model rather than an opaque black-box generator. A suitable initial structure is:

- participant-specific baseline recall propensity;
- item-specific difficulty;
- episode/period effects (e.g. practice or fatigue);
- randomized feedback-dispersion assignment;
- an optional treatment effect on subsequent recall;
- an optional participant-specific treatment effect;
- an optional carryover term based on prior assigned conditions;
- optional timing error and missingness mechanisms.

A logistic outcome model is a reasonable starting point:

\[
\operatorname{logit} P(Y_{ijk}=1) =
\beta_0 + u_i + v_j + f(k) + \beta_T T_{ik}
+ b_i T_{ik} + \gamma C_{ik},
\]

where (u_i) is participant heterogeneity, (v_j) is item difficulty, (f(k)) is a prespecified episode/period function, (T_{ik}) is the randomized schedule indicator, (b_i) is treatment-effect heterogeneity, and (C_{ik}) is a carryover/history term.

This equation is a candidate simulation model, not a claim that real memory follows this exact mechanism. Alternative plausible data-generating models must be included to avoid validating an analysis only under its own assumptions.

## 5. Scenario families

At minimum, evaluate:

### A. Null scenarios
- no average treatment effect;
- no treatment effect but participant heterogeneity;
- no treatment effect with item difficulty and practice/fatigue;
- no treatment effect with carryover/history;
- no treatment effect with differential missingness or timing failure.

These scenarios test Type I error and false-positive risk.

### B. Alternative scenarios
Use a prespecified grid of absolute recall-probability differences spanning negligible, small, and moderate effects. The grid must be described as hypothetical until informed by pilot or external evidence. Include:
- constant treatment effect;
- participant-varying treatment effect;
- treatment effect varying with baseline recall propensity;
- effect attenuation under timing measurement error.

Do not choose one effect size because it produces a desired sample size.

### C. Design stress tests
Vary:
- number of participants;
- episodes per participant and per condition;
- block size and randomization unit;
- baseline recall probability;
- participant and item heterogeneity;
- episode trend/practice/fatigue;
- carryover magnitude;
- missingness rate and mechanism;
- timing error and delay adherence;
- feedback duration variability.

The simulation grid and random seeds must be versioned and reproducible.

## 6. Randomization engines

Implement separate, testable allocation functions for each design:

- **Parallel groups (preferred candidate):** randomize participants 1:1 to low/high schedule, optionally stratified by prespecified baseline variables. Keep schedule fixed for the session. Balance delay values within participant, assigning each episode's delay only after response commitment.
- **Episode-randomized crossover:** randomize schedule per episode within participant and block, preserving exact block and delay-value constraints.
- **Block crossover:** randomize block order and schedule allocation under the declared counterbalancing scheme; do not assume a pause removes learned carryover.

Every engine must store reproducible seeds and realized allocations, enforce constraints, and fail loudly when constraints cannot be satisfied. Each design's analysis/randomization test must reproduce that design's own allocation mechanism. Never permute episodes as if they were independently randomized participants.

## 7. Analysis operating characteristics

For each scenario and design configuration, estimate:
- empirical Type I error under the null;
- power under each alternative;
- bias and root mean squared error of the primary effect estimate;
- confidence-interval coverage and average width;
- convergence/failure rate, if model-based analyses are compared;
- sensitivity to missing-data handling;
- computational runtime.

Use enough simulated studies that Monte Carlo uncertainty is small relative to the decision thresholds. Report Monte Carlo standard errors for operating-characteristic estimates. Do not interpret Monte Carlo precision as certainty about the real-world data-generating process.

The primary analysis should be the one selected in the final protocol. Alternative models are sensitivity analyses, not opportunities to select whichever gives the smallest p-value.

## 8. Required unit and property tests

Before using simulation output for design decisions, test:

1. Assigned schedule means are equal by construction.
2. Assigned low/high dispersions match their declared values.
3. Randomization constraints hold for every participant/block.
4. Repeated seeds reproduce identical allocations and datasets.
5. Different seeds change allocations.
6. Every episode has valid identifiers and timing order.
7. Recall prompts occur at the declared post-feedback interval, within stated measurement tolerance.
8. No episode or recall prompt overlaps contrary to the protocol.
9. Under a null generator, the treatment indicator is independent of baseline participant/item variables in expectation.
10. The analysis recovers known synthetic effects within expected Monte Carlo error under correctly specified scenarios.
11. Type I error is evaluated over repeated complete synthetic studies, not over trials treated as independent studies.
12. Invalid parameter values and impossible allocation constraints raise clear errors.

## 9. Decision thresholds

Before examining final simulation results, define acceptable operating-characteristic criteria. At minimum:
- Type I error should be close to the nominal level, with Monte Carlo uncertainty considered;
- interval coverage should be assessed against its nominal level;
- power should be reported across a range of plausible effects, not as a single guaranteed value;
- the chosen design should have acceptable precision for the smallest effect of scientific interest;
- timing and missingness stress tests should not reveal severe unaddressed failure modes.

The precise numerical acceptance bands must be chosen and justified before the confirmatory design is selected.

## 10. Relationship to NFOT-CL

The validated Monte Carlo simulator becomes the reference engine for the NFOT-CL machine-learning extension.

NFOT-CL may learn to predict simulation-derived power, bias, interval width, or coverage from design parameters. It must be evaluated against held-out **design configurations**, not random rows from the same configurations. All replicate simulations belonging to one design configuration must remain in one partition to prevent leakage.

Compare candidate surrogate models (e.g. Random Forest, gradient boosting, and Gaussian Process regression) against:
- a simple mean/lookup or regression baseline;
- the direct Monte Carlo estimate;
- Monte Carlo uncertainty for each target.

Evaluate prediction error, calibration, uncertainty quality, out-of-domain behavior, and compute time. A surrogate is useful only if it provides meaningful computational savings without hiding uncertainty or failing on unseen designs.

Crucially, an ML model trained on simulated data predicts the behavior of the stated simulator and its assumptions. It does not independently estimate the true power of a real-world experiment and does not validate the biological or educational hypothesis.

## 11. Required outputs before preregistration

- versioned simulator and documented data-generating assumptions;
- reproducible configuration grid and random seeds;
- unit/property tests and test report;
- null Type I error report;
- power and precision sensitivity report;
- missingness, carryover, and timing-error stress tests;
- final analysis implementation matching the selected randomization;
- explicit list of unresolved limitations and go/no-go decision.

No human data are needed for this computational validation stage.
