# Weak-null validation diagnostic

The script `src/analysis/weak_null_validation.py` compares two participant-label permutation statistics:

1. The unstudentized difference in participant recall proportions.
2. A Welch-studentized difference in participant recall proportions.

It evaluates a sharp null (no individual treatment effects) and weak-null scenarios (individual treatment effects vary but average exactly zero within each synthetic study). The purpose is to check whether the inference procedure's operating characteristics align with the average-effect estimand.

## Run one scenario

```bash
python src/analysis/weak_null_validation.py --participants 24 --trials-per-participant 20 --simulations 1000 --permutations 999 --heterogeneity 0.75
```

## Run the heterogeneity grid

```bash
python src/analysis/weak_null_validation.py --participants 24 --trials-per-participant 20 --simulations 1000 --permutations 999 --heterogeneity-grid
```

The grid evaluates heterogeneity parameters 0, 0.25, 0.5, 0.75, and 1. Each scenario uses a deterministic, distinct seed. Compare rejection rates and Monte Carlo standard errors across the grid and across multiple participant/trial configurations.

Do not interpret one run as proof that either test is valid or invalid. Inspect Monte Carlo uncertainty and compare results with a justified analysis strategy before changing the confirmatory analysis. The simulator is synthetic and does not estimate human treatment effects, empirical power, or sample size.

The test suite covers reproducibility, input validation, and the heterogeneity-grid output contract. It does not establish inferential calibration across the full scenario space.
