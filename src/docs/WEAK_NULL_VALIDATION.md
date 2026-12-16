# Weak-null validation diagnostic

The script `src/analysis/weak_null_validation.py` compares two participant-label permutation statistics:

1. The unstudentized difference in participant recall proportions.
2. A Welch-studentized difference in participant recall proportions.

It evaluates both a sharp null (no individual treatment effects) and a weak null (individual treatment effects vary but average exactly zero within each synthetic study). The purpose is to check whether the inference procedure's operating characteristics align with the average-effect estimand.

Run a quick diagnostic:

```bash
python src/analysis/weak_null_validation.py --participants 24 --trials-per-participant 20 --simulations 1000 --permutations 999 --heterogeneity 0.0
python src/analysis/weak_null_validation.py --participants 24 --trials-per-participant 20 --simulations 1000 --permutations 999 --heterogeneity 0.75
```

The second run is a zero-average-effect scenario with heterogeneous individual effects. Compare rejection rates and Monte Carlo standard errors across both runs and across multiple participant/trial configurations.

Do not interpret one run as proof that either test is valid or invalid. Expand the scenario grid, inspect Monte Carlo uncertainty, and compare results with a justified analysis strategy before changing the confirmatory analysis. The simulator is synthetic and does not estimate human treatment effects, empirical power, or sample size.

The test suite includes reproducibility, input-validation, and output-contract checks. It does not yet establish inferential calibration across the full scenario space.
