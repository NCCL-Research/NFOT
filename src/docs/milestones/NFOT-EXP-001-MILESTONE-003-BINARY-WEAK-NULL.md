# NFOT-EXP-001 Computational Milestone 003
## Weak-null calibration with binary episode-level potential outcomes

**Status:** test and milestone documentation committed; CI verification pending  
**Scope:** synthetic statistical-method validation only  
**Data:** synthetic binary episode outcomes; no human participants or observed memory data

### Question

Does the current participant-label randomization test behave similarly when the weak-null potential outcomes are represented as binary episode-level recall observations, rather than as continuous participant-level recall proportions specified directly?

### Construction

Each synthetic finite population contains 12 participants and eight eligible episodes per participant. For each participant:

- The control potential outcomes are eight binary episode outcomes.
- The number of control successes is drawn from the integers 2 through 6.
- Six participants have two episode outcomes changed from incorrect to correct under treatment; six have two changed from correct to incorrect.
- Each participant therefore has an individual effect of +0.25 or -0.25 on their participant-level recall proportion.
- The finite-population average participant-level effect is exactly zero in every generated study.
- Treatment assignment is balanced 1:1 across participants.
- The test enumerates all 924 fixed-size assignments.
- Each association scenario uses 1,000 synthetic studies and alpha = 0.05.

The three association scenarios randomly distribute effects across baseline success counts, align positive effects with higher baseline counts, or align positive effects with lower baseline counts. All episode potential outcomes remain binary and all participant-level potential outcomes are in [0, 1].

### Results

| Effect–baseline association | Rejections | Rate | Monte Carlo SE |
|---|---:|---:|---:|
| Random | 10 / 1,000 | 0.010 | 0.00315 |
| Positive effects at higher baseline | 25 / 1,000 | 0.025 | 0.00494 |
| Positive effects at lower baseline | 1 / 1,000 | 0.001 | 0.00100 |

All three rejection rates are below 0.05 in these constructions. They are not a general guarantee of weak-null validity. The rates are scenario-specific, and their Monte Carlo standard errors quantify simulation error only.

### Implementation

The deterministic test is `test_weak_null_with_binary_episode_potential_outcomes` in `tests/test_exp001_design_comparison.py`. It checks binary episode potential outcomes, exact zero average participant-level effect, balanced assignment, and reproducible exact-enumeration rejection counts.

The test fixes the finite-population effect pattern at six +0.25 and six -0.25 effects. It does not estimate a treatment effect from real data, model a biological mechanism, or validate the full experimental protocol.

### Interpretation

This extends the weak-null stress test to the outcome scale described in the manuscript: binary correctness on repeated associative-recall episodes, aggregated to participant-level proportions. It closes one representation gap in the previous weak-null tests, but does not establish that the randomization test controls Type I error for all binary-outcome potential-outcome structures.

The current test remains an unstudentized participant-label permutation test. Under the weak null, it is not automatically an exact test of the average treatment effect. The observed conservatism in these three scenarios must not be generalized beyond the tested constructions.

### Remaining work

1. Vary participant counts and effect magnitudes while preserving a zero finite-population mean.
2. Vary the number of episodes and the distribution of binary potential outcomes.
3. Evaluate confidence-interval coverage under heterogeneous effects.
4. Compare studentized/design-based procedures as prespecified sensitivity analyses.
5. Expand baseline–effect association and heterogeneity grids.
6. Validate timing-error and missingness scenarios without assuming an unapproved missing-data remedy.

No estimand, protocol, or confirmatory analysis decision is changed by this milestone.
