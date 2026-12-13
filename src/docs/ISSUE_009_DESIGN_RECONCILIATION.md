# NFOT-EXP-001: Issue #9 design reconciliation

**Status:** repository audit and proposed issue disposition; not a final protocol, preregistration, ethics approval, or authorization for human data collection.

## Executive finding

Issue #9, "Align power simulations with the planned blocked randomization analysis", does not describe the current leading primary design candidate. It describes the older within-participant, participant-by-block allocation and its condition-label permutation test.

The repository's `src/docs/NFOT_EXP_001_DESIGN_DECISION.md` instead identifies participant-randomized parallel groups as the primary candidate for computational evaluation. It explicitly states that participants are the randomized units and that episode-level within-participant label permutations are not the primary analysis for that design.

The 2026-12-12 checkpoint independently records this mismatch and says the parallel-group candidate remains the leading candidate, pending computational comparison. It does not establish a final design selection.

## Evidence in the repository

| Artifact | What it currently specifies | Consequence |
|---|---|---|
| Issue #9 | Within-participant, participant-by-block assignment; permute labels within participant-by-block units | Its requested simulation targets the older blocked design |
| `src/analysis/prospective_analysis.py` | Requires both conditions in every participant-by-block unit and permutes condition labels within those units | It implements the within-participant blocked analysis, not the parallel-group candidate |
| `src/analysis/power_sensitivity.py` | Simulates paired participant-level recall-rate differences and applies a paired t-test | It is an approximation for a paired design, not a simulation of the blocked randomization test or the parallel-group primary analysis |
| `src/docs/NFOT_EXP_001_DESIGN_DECISION.md` | Participant-randomized parallel-group candidate; participant-level intention-to-treat contrast and participant-level randomization inference | This is the clearest written allocation decision currently on main |
| `src/docs/CHECKPOINT_2026-12-12_PROTOCOL_RECONCILIATION.md` | Parallel-group design remains the leading candidate; canonical files and analysis still conflict | Design comparison is required before protocol freeze |
| `src/docs/EXP001_DESIGN_COMPARISON_PLAN.md` on the merged review work | Compare parallel, episode-randomized, and block-crossover designs with design-specific estimands and tests | Provides a non-destructive path that preserves the alternatives |

## Recommended disposition of Issue #9

Do not implement its blocked-permutation request as the primary simulation without first selecting the blocked design. Do not discard the blocked design either.

Re-scope the work represented by Issue #9 into a design-comparison simulation with separate, design-faithful paths:

1. **Participant-randomized parallel groups (leading candidate):** generate trial-level outcomes nested in participants; randomize participants according to the declared 1:1 allocation procedure; analyze participant-average recall under intention to treat; reproduce participant-level allocation in randomization inference.
2. **Episode-randomized within-participant design (alternative):** generate the actual constrained episode assignment within participant and block; model current and prior treatment history; reproduce that exact assignment algorithm in the randomization test.
3. **Block-randomized crossover (alternative):** generate permitted block sequences; include period and treatment-history/carryover effects; reproduce the sequence randomization in inference.

Each path must have its own estimand and null definition. Do not rank power across designs as though the estimands were interchangeable. Retain the paired-t calculation only as a labelled diagnostic approximation where its assumptions match the candidate being examined.

## Work that can proceed now

- Audit and unit-test the allocation algorithms independently of the recall-clock choice.
- Build small, hand-checkable synthetic examples for each allocation mechanism.
- Add reproducibility and balance tests.
- Build the shared trial-level outcome generator with participant heterogeneity, item effects, practice/fatigue, treatment history where applicable, adherence, timing error, and missingness.
- Validate null calibration before interpreting alternative-effect power.
- Report Monte Carlo standard errors, bias, interval coverage/width, and non-estimable runs.
- Label every uncalibrated parameter as hypothetical. Do not infer sample-size recommendations from the historical 444-row dataset.

## Decisions that remain open

1. **Allocation design:** parallel groups is the leading candidate in the written design decision and checkpoint, but the comparison is not complete and no final protocol freeze is recorded.
2. **Recall clock:** the 2026-12-10 design decision specifies 20 seconds after feedback offset; the 2026-12-12 checkpoint specifies a working 22.5 seconds after response commitment. These are different estimands. Keep them as separate scenario branches until explicitly resolved.
3. **Task specification:** stimulus construction, trial count, foil rules, block/session structure, item counterbalancing, missing-data rules, and physical timing validation remain protocol gates.

## Proposed next sequence

1. Update Issue #9's description to make clear that its blocked-randomization simulation is an alternative-design path, not the assumed primary analysis.
2. Implement and test allocation generators before outcome simulation.
3. Implement design-specific estimators and randomization tests.
4. Run null calibration grids for every design.
5. Only then compare alternative-effect power and efficiency.
6. Reconcile the canonical protocol, README, task specification, and analysis code after the design and recall-clock decisions are explicit.

## Human-participant boundary

This is computational design-validation work only. It does not authorize recruitment, testing, or collection of human data. Any future human study requires qualified adult supervision, appropriate institutional ethics review, consent and age-appropriate assent, guardian permission where applicable, safeguarding, and a data-protection plan.
