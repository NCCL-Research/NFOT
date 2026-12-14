# NFOT-EXP-001: Primary recall-clock decision

**Status:** Selected design decision for protocol reconciliation; not a final protocol, preregistration, ethics approval, or authorization to collect human data.  
**Decision:** Use a fixed 20-second interval from measured feedback offset to recall-prompt onset as the primary recall clock.  
**Branch:** `research/exp001-clock-decision-20s`

## 1. Decision

For each eligible episode, schedule the primary one-shot associative recall prompt for 20 seconds after the measured feedback offset:

`t_recall = t_feedback_offset + 20 s`

This choice fixes the post-feedback retention interval. The elapsed time from response commitment to recall consequently varies with the assigned post-commit feedback delay.

## 2. Scientific rationale and estimand

The prospective question concerns whether assignment to different feedback-delay distributions, at the same planned mean delay, changes subsequent associative recall.

Holding the post-feedback interval constant makes the interval from feedback offset to the memory test comparable across assigned delay values. The primary estimand is the equal-participant-weighted intention-to-treat difference in one-shot cue–action recall probability between assignment to the high- and low-dispersion schedules.

This estimand is the effect of assignment to the complete timing schedules under a fixed post-feedback retention interval. It is not an isolated causal effect of variance independent of the schedules' support, range, or individual delay values, and it does not identify a neural mechanism.

## 3. Assigned schedules

| Condition | Assigned post-commit delays | Planned mean | Population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s and 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s and 3.5 s, equally often | 2.0 s | 1.5 s |

Feedback duration remains provisionally 500 ms in both conditions. Delay assignment occurs only after response commitment.

## 4. Rejected as the primary clock

A fixed 22.5-second interval from response commitment to recall is not the primary clock for this experiment. Under that alternative, the post-feedback retention interval would vary inversely with assigned feedback delay and would answer a different question.

The 22.5-second commitment-anchored clock must not be mixed into the primary protocol or analysis. It may only be examined as a separately specified alternative estimand or future experiment.

## 5. Measurement requirements

Keep distinct raw timestamps for response commitment, feedback command, software marker, measured physical feedback onset and offset (where physical timing is claimed), recall-prompt onset, and recall response.

Do not treat a software callback or display command as a measurement of physical display onset or offset. If the protocol makes claims about physical feedback timing, validate display timing with an appropriate display-synchronized measurement method and document the clock conversion to the analysis timebase.

## 6. Required reconciliation

Before protocol freeze, reconcile the selected clock across:
- `README.md`
- `src/docs/PROSPECTIVE_TIMING_EXPERIMENT.md`
- `src/docs/LEARNING_TASK_SPECIFICATION.md`
- `src/analysis/prospective_analysis.py`
- `src/analysis/exp001_design_comparison.py`
- any current design-decision or checkpoint documents that describe the primary recall clock.

The primary prospective protocol currently describes within-participant blocked allocation, while the parallel-group simulation script describes participant-randomized allocation. The allocation design is a separate unresolved decision and must be reconciled explicitly; this clock decision does not settle it.

## 7. Boundaries

This is a design decision for further protocol reconciliation only. It does not authorize recruitment, piloting with human participants, or data collection. Appropriate ethics review, qualified adult supervision, consent/assent, safeguarding, and data-protection arrangements are prerequisites for any future human-participant work.
