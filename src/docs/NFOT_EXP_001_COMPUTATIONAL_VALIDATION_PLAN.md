# NFOT-EXP-001: Computational Validation Plan

**Status:** implementation reconciliation and remaining validation plan; synthetic validation is partially implemented, but no results in this document establish empirical properties of human memory  
**Branch note:** verify the active branch and commit SHA when reproducing this plan; the document describes the selected primary design rather than a branch-specific code snapshot.  
**Purpose:** validate the proposed experimental design and analysis before choosing a confirmatory sample size or collecting participant data.

## 1. Why computational validation is needed

**Current implementation (verified against the repository):**

- `src/analysis/prospective_analysis.py` implements the selected participant-randomized 1:1 parallel-group intention-to-treat estimator, participant-level randomization inference, and participant bootstrap interval. It refuses incomplete recall outcomes; a missing-data strategy is still unresolved.
- `src/analysis/exp001_design_comparison.py` provides a synthetic study-level simulator using participant-level assignment and inference. Its current data-generating process includes participant and item heterogeneity, an episode/practice trend, adherence, and missing-outcome scenarios. It reports analysis availability separately from rejection/power conditional on estimable studies, plus Monte Carlo standard errors for availability, rejection, interval coverage, mean estimates, bias, and interval width. Studies with missing recall outcomes are marked non-estimable to match the current primary analysis; conditional rejection rates must therefore never be presented without the availability rate.
- `src/analysis/power_sensitivity.py` provides a separate trial-level scenario simulator for the parallel-group design. It generates balanced delay sequences within participants and aggregates trial outcomes to participant recall proportions. Its current outcome model does not separately model effects of the individual delay values, item difficulty, practice/fatigue, timing error, or missingness.
- `tests/test_prospective_analysis.py` and `tests/test_exp001_design_comparison.py` cover core input validation, reproducibility, participant-level inference, selected null-calibration scenarios, bootstrap coverage, Monte Carlo uncertainty reporting, partial-missingness availability, and the assumed adherence attenuation. Passing tests do not establish validity across all plausible data-generating processes.

**Selected manipulated interval:** response commitment to feedback presentation onset. The synthetic simulator applies a regimen-level assumed effect and does not model this interval as an event-level timing process; it does not manipulate or validate historical WBG. The participant-allocation helper uses fixed-size complete randomization (seeded permutation with exactly half assigned to each group), not stratification or permuted blocks. The new `generate_parallel_regimen_delay_sequence` helper generates a seeded, shuffled balanced delay sequence within each participant's assigned regimen and rejects odd episode counts. This closes an allocation-metadata gap; it does not implement task runtime concealment or event timing.

**Remaining work:** extend and validate the selected parallel-group simulator under broader, explicitly documented scenarios; add tests for timing and allocation properties; assess Monte Carlo uncertainty; and decide whether alternative allocation designs merit implementation as comparison benchmarks. Any alternative must have its own allocation engine, estimand, and matching analysis. Do not compare power across designs as if they target identical estimands.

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

The study-level simulator currently generates synthetic episode outcomes internally; confirm that all future exported episode-level data retain the analysis input schema and unmistakable synthetic-data labeling. The trial-level sensitivity simulator currently generates arrays rather than a persisted tidy dataset.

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

**Implemented for the selected parallel-group candidate:** participant assignment is 1:1 and fixed for the session in `exp001_design_comparison.py`; the trial-level sensitivity simulator also generates balanced participant labels and verifies within-participant balance of the two assigned delay values.

**Allocation generators are implemented** in `src/analysis/allocation_generators.py` and covered by `tests/test_allocation_generators.py`:

- **Parallel groups (preferred candidate):** `generate_parallel_group_allocation` assigns participants 1:1 to low/high schedule.
- **Episode-block allocation:** `generate_episode_block_allocation` balances conditions and the two delay values within participant-by-block.
- **Block crossover:** `generate_block_crossover_allocation` counterbalances alternating high-first/low-first sequences across participants.

These functions generate reproducible assignment metadata and enforce their stated balance constraints. They do **not** yet provide a complete outcome data-generating process, design-specific estimand, matching randomization inference, or operating-characteristic evaluation for the episode-block and block-crossover designs. The selected primary simulator and prospective analysis remain participant-randomized parallel-group implementations. Any alternative design must be integrated with its own outcome model, estimand, and analysis before power or coverage can be compared. Do not assume a pause removes learned carryover, and never permute episodes as if they were independently randomized participants.

## 7. Analysis operating characteristics

For each scenario and design configuration, estimate:
- empirical Type I error under the null;
- power under each alternative;
- bias and root mean squared error of the primary effect estimate;
- confidence-interval coverage and average width;
- convergence/failure rate, if model-based analyses are compared;
- sensitivity to missing-data handling;
- computational runtime.

Use enough simulated studies that Monte Carlo uncertainty is small relative to the decision thresholds. Report Monte Carlo standard errors for availability, rejection, interval coverage, mean estimates, bias, and interval width. For missing-outcome scenarios, report analysis availability alongside all conditional inferential metrics; conditional rejection/power among complete studies is not the unconditional probability of a successful study. Do not interpret Monte Carlo precision as certainty about the real-world data-generating process.

The primary analysis should be the one selected in the final protocol. Alternative models are sensitivity analyses, not opportunities to select whichever gives the smallest p-value.

## 8. Required unit and property tests

Before using simulation output for design decisions, retain the existing tests and add/verify the following properties across the full simulation pipeline:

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
12. For small participant counts, compare the Monte Carlo participant-label test with an exact fixed-group-size enumeration reference; guard the exact enumerator against combinatorially large assignment spaces.
13. Invalid parameter values and impossible allocation constraints raise clear errors.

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
- null Type I error report across a wider prespecified scenario grid;
- power and precision sensitivity report;
- missingness, carryover, and timing-error stress tests;
- final analysis implementation matching the selected randomization (the current parallel-group implementation exists, but still requires validation);
- explicit list of unresolved limitations and go/no-go decision.

No human data are needed for this computational validation stage.


## 12. Implementation status and next milestone

The selected parallel-group analysis and two complementary synthetic simulators are present in the repository. A new validation component, `exact_participant_randomization_p` in `src/analysis/exp001_design_comparison.py`, enumerates every fixed-size participant assignment for small samples and supplies an exact sharp-null reference p-value. It is deliberately capped by `max_assignments` and is intended for validation rather than routine large-sample analysis. The accompanying tests compare the Monte Carlo test with this reference and assess empirical Type I error under a synthetic sharp null with participant heterogeneity. This is a methodological validation milestone for the randomization-test implementation, not evidence about human memory or a declaration that the experiment is validated. The prespecified 400-study sharp-null check rejected in 18 studies (0.045; Monte Carlo SE approximately 0.0104), with 12 participants, 16 episodes each, and 924 assignments enumerated per study; the exact result and its limits are recorded in `src/docs/milestones/NFOT-EXP-001-MILESTONE-001-EXACT-RANDOMIZATION.md`. The test suite passed in GitHub Actions run [50260941861](https://github.com/NCCL-Research/NFOT/actions/runs/50260941861). Importantly, this establishes only a sharp-null check. A second synthetic stress test now evaluates the weak null with 12 participants, six individual effects of +0.25 and six of -0.25, and exactly zero finite-population average effect. Across 1,000 studies with exact assignment enumeration, 18 rejected at alpha=0.05 (0.018; MCSE 0.00420). This is conservative in that particular construction, not proof of general weak-null validity. The design, assumptions, and limitations are recorded in `src/docs/milestones/NFOT-EXP-001-MILESTONE-002-WEAK-NULL.md`. GitHub Actions run [50263580486](https://github.com/NCCL-Research/NFOT/actions/runs/50263580486) passed the weak-null test as first committed; subsequent test refinements constrain potential recall proportions to [0,1] and assert that invariant. Importantly, weak-null behavior remains scenario-dependent and requires a broader grid. Priorities are: (1) broaden weak-null calibration across effect magnitudes, baseline-effect associations, baseline heterogeneity, participant counts, and episode counts; (2) assess interval coverage under heterogeneous effects; an initial binary episode-level weak-null bootstrap check is recorded in src/docs/milestones/NFOT-EXP-001-MILESTONE-004-BOOTSTRAP-COVERAGE.md (500 studies per participant-count scenario; estimated coverage 0.932, 0.960, and 0.966 at 12, 20, and 40 participants, respectively; CI verification pending); (3) extend timing/adherence and missingness stress tests without silently inventing a missing-data estimator; (4) verify that the simulation's allocation and analysis exactly match the protocol; and (5) document limitations and decision thresholds before interpreting results. Binary episode-level potential outcomes are now included in `src/docs/milestones/NFOT-EXP-001-MILESTONE-003-BINARY-WEAK-NULL.md`: in three 1,000-study weak-null scenarios with 12 participants and eight binary episodes each, the exact test rejected 10, 25, and 1 times (rates 0.010, 0.025, and 0.001) under random, positive, and negative baseline–effect association, respectively. These scenario-specific rejection rates do not establish general weak-null validity; CI verification is pending. The current study-level simulator now exposes Monte Carlo uncertainty for key inferential and precision metrics, but this is a reporting improvement—not evidence that the assumptions or design are validated. Episode-block and block-crossover allocation generators already exist, but their outcome simulators and design-matched inferential engines remain future comparison work; neither is part of the selected primary design.
