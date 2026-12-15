# NFOT-EXP-001: Issue #9 design reconciliation

**Status:** scope corrected to match the current prospective protocol. This is computational design validation, not a protocol approval or authorization for human data collection.

## Current design

The prospective protocol and `src/analysis/prospective_analysis.py` specify a 1:1 participant-randomized parallel-group design. Each participant remains in one assigned schedule for the full session. The primary estimator compares equal-weighted participant recall proportions, and the randomization test permutes participant labels while preserving group sizes.

Within each participant, the two delay values in their assigned schedule are balanced across episodes. These delay values are not separate randomized conditions.

## Issue #9 correction

The original issue described a within-participant, participant-by-block assignment and permutation scheme. That does not match the current protocol. The issue has been re-scoped to the current parallel-group design.

`src/analysis/power_sensitivity.py` now:
- generates binary outcomes at the trial level for a configurable even number of episodes per participant;
- keeps participant assignment fixed within each simulated study and preserves 1:1 group sizes;
- includes participant baseline heterogeneity and optional participant treatment-effect heterogeneity;
- aggregates trial outcomes to participant recall proportions;
- reproduces the participant-level difference-in-means randomization test;
- reports null rejection rate or alternative-effect power, with Monte Carlo standard error.

## Deliberate limits

The simulator does not currently model item difficulty, practice/fatigue, non-adherence, timing error, or missingness. These are not silently assumed away as solved; they remain limitations for later validation if justified by the protocol. It does not simulate within-participant or block-crossover assignment, because those are not the current primary design.

All simulation parameters are hypothetical. Do not estimate them from the historical 444-row table, interpret simulated power as evidence about human memory, or use the current simulator as a confirmatory sample-size recommendation.

## Verification sequence

1. Test reproducibility, balanced allocation constraints, and invalid parameter handling.
2. Test null rejection behavior across baseline scenarios.
3. Test recovery of a known positive effect and support for negative effects.
4. Run a larger documented null-calibration grid before interpreting alternative-effect power.
5. Keep the primary analysis and simulator aligned as the protocol changes.

## Human-participant boundary

This work is computational only. It does not authorize recruitment or data collection. Any future human study requires appropriate institutional review, qualified adult supervision, consent and age-appropriate assent, guardian permission where applicable, safeguarding, privacy protections, and a data-retention plan.
