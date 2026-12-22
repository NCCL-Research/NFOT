# NFOT-EXP-001: Primary recall-clock decision

**Status:** selected design decision for protocol reconciliation; not a final protocol, preregistration, ethics approval, or authorization to collect human data.  
**Decision:** Use a fixed 20-second interval from measured feedback offset to recall-prompt onset.  
**Allocation:** participant-randomized 1:1 parallel groups; see `NFOT_EXP_001_DESIGN_DECISION.md`.

## 1. Decision

For each eligible episode, schedule the primary one-shot associative recall prompt for 20 seconds after the measured feedback offset:

`t_recall = t_feedback_offset + 20 s`

This choice fixes the post-feedback retention interval. The elapsed time from response commitment to recall consequently varies with the assigned post-commit feedback delay.

The assigned treatment interval remains response commitment to feedback presentation onset. This is distinct from the historical Write-Back Gap \(L=t_{fb}-t_0\); EXP-001 is a related prospective operational test motivated by NFOT, not a direct manipulation or validation of historical WBG. The clock decision concerns the separate feedback-offset-to-recall interval.

The 20-second interval is not a complete task-state specification. Before protocol freeze, declare what the participant sees or does between feedback offset and recall-prompt onset, including whether the cue/action mapping remains visible, whether the screen is blank, whether a distractor/rehearsal activity occurs, and whether a later learning episode can begin before the recall test. The sequence must avoid overlapping recall prompts and must be fixed or appropriately controlled across groups. The prior 45-second episode cadence is provisional and must be tested against the maximum assigned delay, feedback duration, recall interval, response window, and reset interval.

## 2. Scientific rationale and estimand

The prospective question concerns whether assignment to different feedback-delay schedules, at the same planned mean delay, changes subsequent associative recall.

The primary estimand is the equal-participant-weighted intention-to-treat difference in one-shot cue–action recall probability between participants assigned to the high- and low-dispersion schedule regimens.

This is the effect of assignment to the complete timing schedules under a fixed post-feedback retention interval. It is not an isolated causal effect of variance independent of the schedules' support, range, or individual delay values, and it does not identify a neural mechanism.

## 3. Assigned schedules

| Condition | Assigned post-commit delays | Planned mean | Population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s and 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s and 3.5 s, equally often | 2.0 s | 1.5 s |

Feedback duration remains provisionally 500 ms in both conditions. Delay assignment occurs only after response commitment.

## 4. Rejected as the primary clock

A fixed 22.5-second interval from response commitment to recall is not the primary clock for this experiment. Under that alternative, the post-feedback retention interval would vary inversely with assigned feedback delay and would answer a different question. It must not be mixed into the primary protocol or analysis.

## 5. Measurement requirements

Keep distinct raw timestamps for response commitment, feedback command, software presentation marker, measured physical feedback onset and offset (where physical timing is claimed), recall-prompt onset, and recall response. Derive the achieved treatment interval from response commitment to feedback onset on one declared timebase; never substitute feedback command time for presentation onset without explicitly labelling it as a software proxy.

Do not treat a software callback or display command as a measurement of physical display onset or offset. If the protocol makes claims about physical feedback timing, validate display timing with an appropriate display-synchronized measurement method and document the clock conversion to the analysis timebase.

## 6. Required reconciliation

The selected allocation and clock must be reflected consistently in:
- `README.md`
- `src/docs/PROSPECTIVE_TIMING_EXPERIMENT.md`
- `src/docs/LEARNING_TASK_SPECIFICATION.md`
- `src/analysis/prospective_analysis.py`
- `src/analysis/exp001_design_comparison.py`

The parallel-group decision is now explicit. The current `src/analysis/prospective_analysis.py` implements the selected participant-randomized 1:1 parallel-group intention-to-treat estimator: it requires each participant to remain in one assigned condition, checks 1:1 participant allocation and within-participant balance of the two assigned delay values, calculates participant recall proportions, and uses participant-level randomization inference and a participant bootstrap interval. `tests/test_prospective_analysis.py` contains corresponding parallel-group validation tests. The analysis code is therefore aligned with the selected allocation, unlike the stale statement in earlier versions of this decision note. Its missing-outcome refusal remains a limitation: missing-data handling and sensitivity analysis must be specified before confirmatory use. The task and operational specifications still require protocol-level reconciliation, especially stimulus-offset definitions, feedback credit assignment, delay-interval contents, and timing validation.

## 7. Boundaries

This is a design decision for further protocol reconciliation only. It does not authorize recruitment, piloting with human participants, or data collection. Appropriate ethics review, qualified adult supervision, consent/assent, safeguarding, and data-protection arrangements are prerequisites for any future human-participant work.
