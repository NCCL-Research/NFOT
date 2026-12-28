# NFOT-IND-001: Computational Design-Recovery Plan

**Status:** initial synthetic simulator; not empirical evidence, a finalized analysis plan, a sample-size recommendation, or authorization for human data collection  
**Code:** `src/analysis/ind001_individual_differences_simulation.py`  
**Research specification:** [NFOT-IND-001 research question](NFOT_IND_001_RESEARCH_QUESTION.md)

## 1. Objective

Evaluate whether a candidate multi-delay, within-participant item-randomized design can distinguish person-specific timing slopes from baseline memory differences, item difficulty, order effects, timing measurement error, and missing outcomes.

The simulator is intentionally transparent and lightweight. It uses synthetic Bernoulli recall outcomes and a per-participant linear-probability slope as a diagnostic estimator. This estimator is not the proposed final hierarchical confirmatory model.

## 2. Initial candidate design

- Four assigned feedback delays: 0.5, 1.0, 2.0, and 3.5 seconds.
- Every participant receives every delay within each of two independent item-set halves.
- Equal item counts per delay within each half.
- Item-set halves are independently generated.
- Outcomes are binary one-shot associative recall.
- A participant-specific intercept represents baseline recall propensity.
- A participant-specific slope represents the simulated timing relationship.
- The outcome generator uses the actual assigned delay; the estimator uses the recorded delay when timing error is present.

These values are simulation inputs, not selected human-task settings.

## 3. Data-generating scenarios

The initial scenario set includes:
1. No individual timing-slope heterogeneity.
2. Baseline and item heterogeneity without timing-slope heterogeneity.
3. Heterogeneous linear timing slopes.
4. Heterogeneous slopes plus a nonlinear delay component.
5. Heterogeneous slopes with practice and fatigue trends.
6. Heterogeneous slopes with noisy recorded timing.
7. Heterogeneous slopes with outcome missingness.

These are deliberately simplified stress tests. Later versions should add item-set effects, participant-by-item interactions, non-random missingness, delay non-adherence, actual physical timing jitter, alternative baseline distributions, and explicit interference/carryover structures.

## 4. Diagnostics

For each synthetic replicate, report:
- true population variance of participant slopes;
- observed variance of estimated participant slopes;
- a rough deattenuated variance diagnostic (observed variance minus mean estimated sampling variance, truncated at zero);
- correlation between true and estimated person slopes;
- split-half correlation between estimates from independent item sets;
- number of participants with estimable slopes in both halves;
- average observed item count.

The deattenuated variance is a diagnostic, not a validated inferential estimator. The conventional OLS standard errors are based on a linear-probability approximation and may be imperfect under binary outcomes, heteroskedasticity, nonlinear effects, and missingness. These limitations must be addressed before using this module to select a final analysis.

## 5. Required validation sequence

1. Unit-test reproducibility, input validation, null parameter generation, and split-half outputs.
2. Calibrate an exploratory variance-statistic threshold on one set of null simulations and evaluate its false-positive rate on independent null seeds; treat this only as simulator-specific Monte Carlo calibration, not proof of Type I error control. Then replace the diagnostic with a calibrated variance-component procedure before formal inferential claims.
3. Evaluate slope recovery over a grid of true slope SDs, baseline recall levels, participants, and items per delay.
4. Compare per-person linear-probability slopes with a hierarchical logistic model and a prespecified nonlinear alternative.
5. Examine split-half reliability and person-level uncertainty; do not interpret noisy point estimates as stable traits.
6. Add timing error, order effects, item difficulty, and missingness separately and jointly.
7. Evaluate model misspecification, including nonlinear person-specific responses and unequal delay effects.
8. Only after the model and design pass recovery checks should a separate design decision document propose candidate study parameters.

## 6. Null calibration

The CLI runs a separate empirical null-threshold calibration. It estimates the upper-tail threshold from one null simulation stream, evaluates that threshold on independent null seeds, and reports an exploratory rejection rate under a heterogeneous-slope alternative. The calibration null includes participant baseline variation and item difficulty. This checks whether the simple diagnostic behaves plausibly under the current generator; it does not validate a formal test, establish nominal Type I error control, or select a sample size. The independently evaluated null false-positive rate and alternative rejection rate are also reported with two-sided 95% Wilson score intervals, making Monte Carlo uncertainty visible; these intervals quantify binomial simulation uncertainty, not uncertainty about whether the data-generating assumptions are realistic.

Calibration and evaluation repetitions can be changed with `--null-calibration-repetitions` and `--null-evaluation-repetitions`.

## 7. Reproducible command

From the repository root:

```bash
python src/analysis/ind001_individual_differences_simulation.py \
  --n-participants 60 \
  --items-per-delay-per-half 8 \
  --repetitions 200 \
  --seed 20261228 \
  --output ind001_simulation_results.json
```

The defaults are convenient development settings, not a recommended sample size. The generated JSON should be treated as a local synthetic output; do not commit output as if it were observed participant data.

Run focused tests:

```bash
python -m unittest discover -s tests -p 'test_ind001_individual_differences_simulation.py' -v
```

## 8. Continuous-integration smoke run

The repository workflow runs the seven-scenario simulator for 100 Monte Carlo repetitions and uploads the JSON output with the other synthetic artifacts. This checks that the simulator executes reproducibly in the repository environment; it does not establish acceptable recovery, calibrated Type I error, adequate reliability, or a suitable sample size.

## 9. Decision gate

Do not write a human protocol or claim stable individual differences until:
- null behavior is calibrated;
- person-slope recovery is demonstrated across plausible conditions;
- split-half reliability is adequate for the intended claim;
- baseline recall and item effects are separable from timing slopes;
- the final model is specified independently of outcome inspection;
- timing measurement and task semantics are operationally defensible.

This phase is synthetic computational development only. Any future human-participant work requires qualified adult supervision and all applicable ethics, consent/assent, safeguarding, and data-protection approvals before recruitment or data collection.


## 10. Slope-recovery sensitivity grid

The CLI also reports a diagnostic slope-recovery grid crossing participant counts (30, 60), items per delay per independent half (4, 8), and true slope SDs (0.0, 0.2, 0.5, 0.8). Each cell summarizes true-versus-estimated slope correlation, split-half correlation, observed and deattenuated slope variance, and the number of participants with estimable slopes in both halves. The grid is a sensitivity map for the current per-person OLS diagnostic. It is not power analysis, a sample-size recommendation, or validation of a confirmatory variance-component procedure. The default 50 repetitions per cell are a development setting; Monte Carlo uncertainty should be reduced with more repetitions before drawing design conclusions.
