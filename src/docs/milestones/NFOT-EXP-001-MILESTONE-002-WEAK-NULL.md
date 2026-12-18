# NFOT-EXP-001 Computational Milestone 002
## Average-zero heterogeneous treatment effects (weak-null stress test)

**Status:** implementation and deterministic test committed; CI run initiated on the preceding test commit  
**Scope:** synthetic statistical-method validation only  
**Data:** no human participants or observed memory data

### Question

Does the current unstudentized participant-label randomization test reject too often when the average participant treatment effect is zero, but individual treatment effects differ?

This is distinct from the sharp null tested in Milestone 001. Under the weak null, individual effects need not be zero.

### Finite-population construction

Each synthetic study contains 12 participants, with six assigned to each condition. For participant (i), the potential control outcome is a synthetic participant-level recall proportion (Y_i(0)). The treatment potential outcome is (Y_i(1)=Y_i(0)+\tau_i).

- (Y_i(0)) is drawn from Normal(0.45, 0.10), truncated to [0.15, 0.70].
- Six participants receive an individual effect of +0.25 and six receive -0.25, randomly permuted across participants.
- Thus every generated study has exactly zero finite-population average effect: the sum of individual effects is zero.
- Potential outcomes remain within [0, 1].
- Assignment is balanced 1:1 at participant level.
- The test enumerates all `choose(12, 6) = 924` assignments.
- Replications: 1,000.
- Significance threshold: 0.05.
- Seed: 20261219.

These are fixed participant-level potential recall proportions used to isolate the randomization argument. The bounds keep both potential outcomes within [0, 1]. They are not episode-level binary observations and are not intended as a biological model.

### Result

**18 of 1,000** studies rejected the zero-average-effect null.

- Empirical rejection proportion: **0.018** (1.8%)
- Monte Carlo standard error: **0.00420** (0.42 percentage points)
- Nominal threshold: 0.05

In this particular construction, the test was conservative rather than anti-conservative. This single result does not establish general weak-null validity. Different patterns of baseline-outcome variance, effect heterogeneity, effect-baseline association, sample size, and outcome discreteness may behave differently.

### Baseline–effect association stress grid

A second prespecified grid held the average effect at exactly zero while changing how individual effects aligned with baseline recall. Each scenario used 12 participants, six effects of +0.25 and six of -0.25, 1,000 studies, and exact enumeration of all 924 balanced assignments per study. Baseline potential outcomes were truncated to [0.30, 0.65], keeping both treatment potential outcomes within [0, 1].

| Individual-effect pattern | Rejections | Rate | Monte Carlo SE |
|---|---:|---:|---:|
| Effects randomly assigned across baseline levels | 17 / 1,000 | 0.017 | 0.00409 |
| Positive effects assigned to higher-baseline participants | 46 / 1,000 | 0.046 | 0.00662 |
| Positive effects assigned to lower-baseline participants | 3 / 1,000 | 0.003 | 0.00173 |

The rejection proportion changes substantially across these constructions, despite the same zero average effect and the same individual-effect magnitudes. All three happen to be at or below 0.05, but that is not a universal calibration guarantee. The result demonstrates why baseline–effect association must be part of the validation grid rather than assumed away.

### Implementation and test

The deterministic test is in `tests/test_exp001_design_comparison.py`:
`test_exact_randomization_under_average_zero_heterogeneous_effects`.

It checks that the finite-population average effect is exactly zero in each generated study and verifies the reproducible rejection count and Monte Carlo uncertainty.

### Interpretation

The current randomization test is exact under the sharp null because the sharp null makes all observed outcomes invariant to reassignment. Under the weak null, potential outcomes differ by treatment for some participants; simple label permutation is no longer automatically an exact test of the average effect. The observed 1.8% rejection rate is evidence only about this one specified scenario.

No test choice, estimand, or protocol has been changed on the basis of this stress test.

### Next milestone

Broaden the weak-null grid before drawing conclusions:
1. Vary the magnitude and distribution of individual effects while preserving an exact zero mean.
2. Vary association between baseline recall propensity and individual treatment effect.
3. Vary baseline heterogeneity and participant counts.
4. Include binary episode-level potential outcomes with a clearly defined finite-population estimand.
5. Evaluate interval coverage as well as rejection rates.
6. Compare candidate studentized or design-based procedures only as prespecified sensitivity analyses, not by selecting the most favorable result.

The central open question remains whether the current analysis supports the protocol's intended average participant-level ITT estimand across plausible potential-outcome structures.
