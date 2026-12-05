# Illustrative NFOT power-sensitivity scenario

**This is an assumption-based demonstration, not a sample-size recommendation.** None of the parameter values below are estimated from the 444-row historical table.

The values were generated with the scenario model in `src/analysis/power_sensitivity.py` using:

- 20 recall trials per condition per participant;
- marginal baseline recall probability: 0.70;
- participant random-intercept SD: 0.5 on the log-odds scale;
- participant treatment-effect SD: 0.5 on the log-odds scale;
- two-sided paired t test on participant-level recall-rate differences;
- alpha = 0.05;
- 5,000 simulated studies per row.

The two target effects are hypothetical absolute recall-probability differences of 0.05 and 0.10. The treatment-effect heterogeneity is deliberately nonzero.

| Participants | Power: +0.05 absolute difference | Power: +0.10 absolute difference |
|---:|---:|---:|
| 12 | 0.174 | 0.536 |
| 16 | 0.219 | 0.666 |
| 20 | 0.262 | 0.764 |
| 24 | 0.306 | 0.853 |
| 30 | 0.369 | 0.917 |
| 40 | 0.465 | 0.978 |
| 50 | 0.567 | 0.994 |
| 60 | 0.637 | 0.998 |

Monte Carlo standard errors are approximately 0.004–0.007 across these rows. They quantify simulation noise, not uncertainty in the assumed effect or model.

## Interpretation

Under this particular model, increasing participants from 20 to 24 improves power for a hypothetical 10-percentage-point effect from roughly 0.76 to 0.85. The same participant counts are poorly powered for a 5-percentage-point effect. This demonstrates why the smallest effect of interest and participant-level heterogeneity matter more than simply counting total trials.

Do **not** select 24 participants from this table. Before confirmatory planning, the team must justify the smallest effect of interest, baseline recall, participant heterogeneity, number of trials, carryover assumptions, and missingness using a separate feasibility pilot or defensible external evidence. The paired t-test approximation must also be checked against the exact planned block-randomization procedure.

Reproduce or replace this scenario with:

```bash
python src/analysis/power_sensitivity.py \
  --participants 12,16,20,24,30,40,50,60 \
  --trials-per-condition 20 \
  --baseline-rates 0.70 \
  --risk-differences 0.05,0.10 \
  --intercept-sds 0.5 \
  --treatment-sds 0.5 \
  --simulations 5000 \
  --seed 20261207 \
  --output nfot_power_scenarios.csv
```
