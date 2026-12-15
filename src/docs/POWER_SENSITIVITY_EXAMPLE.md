# NFOT-EXP-001 power-simulation run guide

**Status:** reproducible run instructions; no power result or sample-size recommendation is asserted here.

The current simulator generates trial-level binary recall outcomes under the participant-randomized 1:1 parallel-group design. It computes one recall proportion per participant and uses participant-label permutations preserving the group sizes, matching the primary randomization-test structure in `prospective_analysis.py`.

Run a small diagnostic grid:

```bash
python src/analysis/power_sensitivity.py \
  --participants 12,20,30 \
  --trials-per-participant 20 \
  --baseline-rates 0.50,0.70,0.85 \
  --risk-differences -0.05,0.0,0.05,0.10 \
  --intercept-sds 0.0,0.5 \
  --treatment-sds 0.0,0.25 \
  --simulations 1000 \
  --permutations 499 \
  --seed 20261207 \
  --output nfot_power_scenarios.csv
```

A zero assumed risk difference reports an estimated Type I error rate. Nonzero positive or negative effects report estimated power. Each rate includes a Monte Carlo standard error.

All values are hypothetical scenario inputs, not estimates from the historical 444-row dataset. The current model includes participant baseline heterogeneity and optional participant treatment-effect heterogeneity. It does not yet model item difficulty, practice/fatigue, non-adherence, timing error, or missingness. The output is a computational sensitivity analysis, not evidence about human memory and not a confirmatory sample-size recommendation.

Before interpreting alternative-effect power, inspect null calibration across baseline and heterogeneity scenarios. Increase the number of simulated studies and permutations for final operating-characteristic reports; the defaults are intended for an initial run, not a final decision.
