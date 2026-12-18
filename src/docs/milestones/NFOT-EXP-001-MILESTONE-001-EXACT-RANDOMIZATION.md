# NFOT-EXP-001 Computational Milestone 001
## Exact randomization reference under the sharp null

**Status:** completed; automated test suite passed  
**Scope:** software/statistical validation only  
**Data:** synthetic; no human participants or observed memory data

### Question

Does the participant-label Monte Carlo randomization test agree with an exact fixed-group-size reference on small samples, and does the exact reference show nominal-level behavior in a reproducible synthetic sharp-null experiment?

### Method implemented

`exact_participant_randomization_p` in `src/analysis/exp001_design_comparison.py` enumerates every assignment that preserves the observed number of participants in each group. It calculates the two-sided absolute difference in participant means for each assignment and returns the proportion at least as extreme as the observed statistic.

The helper is intended as a validation reference for small samples, not a replacement for Monte Carlo inference in large samples. It refuses enumeration when the number of assignments exceeds `max_assignments` (default 1,000,000).

### Reproducible calibration check

- Participants per synthetic study: 12 (6 per group)
- Episodes per participant: 16 binary outcomes
- Participant baseline propensities: logistic transform of Normal(logit(0.55), 0.8)
- Treatment effect: exactly zero for every participant (sharp null)
- Assignment: balanced 1:1 participant randomization after outcomes are generated
- Exact assignments enumerated per study: `choose(12, 6) = 924`
- Replications: 400
- Significance threshold: 0.05
- Seed: 20261218

**Observed result:** 18 of 400 studies rejected, an empirical rejection proportion of **0.045** (4.5%). Its Monte Carlo standard error is approximately **0.0104** (1.04 percentage points).

This is consistent with the nominal 0.05 level in this one prespecified synthetic scenario. It is not proof of calibration for all sample sizes, outcome distributions, missingness mechanisms, or treatment-effect structures.

### Cross-check against Monte Carlo inference

For a fixed six-participant example, exact enumeration returned p = 0.1000. A 20,000-permutation Monte Carlo run returned p = 0.1011; the absolute difference was approximately 0.0011. The automated test allows a wider 0.02 tolerance to avoid treating one random Monte Carlo approximation as a deterministic target.

### Automated verification

The tests cover:
- agreement between exact and Monte Carlo randomization p-values within Monte Carlo tolerance;
- input validation and a guard against combinatorially large enumeration;
- empirical rejection behavior under the sharp null with participant heterogeneity.

GitHub Actions run: [NFOT tests, run 50260941861](https://github.com/NCCL-Research/NFOT/actions/runs/50260941861) — **success**.

### Interpretation and limitations

The exact reference establishes a check for the **sharp null** that no participant has any treatment effect. It does not establish valid Type I error for the **weak null** that the average treatment effect is zero when individual treatment effects vary. Those are different hypotheses. The current randomization-test implementation's behavior under average-zero heterogeneous effects remains an open validation question and must be tested before broad claims about inference for the average ITT effect.

This milestone validates one part of the statistical software. It does not validate the assumed logistic outcome model, establish a biological mechanism, estimate a feedback-delay effect, select a confirmatory sample size, or support claims about human memory.

### Next milestone

Construct and evaluate prespecified average-zero heterogeneous-effect scenarios. Report rejection rates and Monte Carlo uncertainty, distinguish sharp-null from weak-null inference, and determine whether the current test is adequate for the protocol's intended estimand. Do not select a replacement test or change the estimand solely because it produces more favorable results.
