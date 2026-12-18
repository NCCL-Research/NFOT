# NFOT-EXP-001 Computational Milestone 004
## Participant-bootstrap interval coverage under a binary weak null

**Status:** test and documentation committed; CI verification pending
**Scope:** synthetic interval-method validation only
**Data:** binary episode-level potential outcomes; no human participants or observed memory data

### Question

How does the current participant-level percentile bootstrap interval behave under one binary episode-level weak-null construction with heterogeneous participant effects averaging exactly zero?

### Construction

Each synthetic study uses eight binary episode potential outcomes per participant. Half of the participants have a +0.25 treatment effect on their participant recall proportion and half have a -0.25 effect. The finite-population average treatment effect is exactly zero in every study. Assignment is balanced at the participant level.

The existing _participant_bootstrap_ci procedure resamples participants separately within the observed assignment groups and forms a two-sided 95% percentile interval. Coverage is assessed against the known zero finite-population average effect.

For each participant-count scenario, the simulation uses 500 synthetic studies, 400 bootstrap resamples per interval, and a fixed reproducible seed.

### Results

| Participants | Covered intervals | Estimated coverage | Monte Carlo SE | Mean interval width |
|---:|---:|---:|---:|---:|
| 12 | 466 / 500 | 0.932 | 0.01126 | 0.509 |
| 20 | 480 / 500 | 0.960 | 0.00876 | 0.407 |
| 40 | 483 / 500 | 0.966 | 0.00810 | 0.299 |

The nominal coverage is 0.95. The estimates vary around that target; the 12-participant scenario is below nominal, while the 20- and 40-participant scenarios are slightly above. These Monte Carlo results are not precise enough, nor broad enough, to establish general coverage.

### Implementation

The deterministic test is test_participant_bootstrap_coverage_under_binary_weak_null in tests/test_exp001_design_comparison.py. It uses the current participant bootstrap helper and checks the reproducible coverage counts for 12, 20, and 40 participants.

### Interpretation and limitations

This is a first coverage check for one binary episode-level potential-outcome construction. It does not validate the percentile bootstrap across different baseline distributions, treatment-effect distributions, baseline–effect associations, episode counts, missingness patterns, or sample sizes.

Coverage is a repeated-sampling property under a specified data-generating process. It cannot be inferred from the width of one interval or from a single simulated study. A broader grid and Monte Carlo uncertainty assessment remain necessary before choosing the confirmatory interval procedure.

No analysis method, estimand, or protocol decision is changed by this milestone.