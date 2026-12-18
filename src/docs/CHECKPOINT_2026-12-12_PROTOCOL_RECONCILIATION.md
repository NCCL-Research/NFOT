> **Historical snapshot — 2026-12-12.** This file records the repository state on the date in its title. The later selected primary decisions are participant-randomized 1:1 parallel groups and recall 20 seconds after measured feedback offset; see `NFOT_EXP_001_DESIGN_DECISION.md` and `NFOT_EXP_001_CLOCK_DECISION.md`. The analysis code has since been reconciled to the parallel-group design. Do not use this snapshot as the current implementation status.

# NFOT checkpoint and protocol reconciliation — 2026-12-12

**Status:** research checkpoint and change-control note; not a preregistration, ethics approval, or report of empirical findings.  
**Branch:** `research/checkpoint-2026-12-12-reconcile-protocol`  
**Purpose:** incorporate the newly identified feedback-timing literature and reconcile conflicts between the current protocol, design decision, task specification, and analysis code before changing the canonical protocol.

## 1. Current research question

> Does assignment to a mean-matched feedback-delay schedule with greater trial-to-trial dispersion change subsequent cue–action associative recall when the recall prompt is presented 22.5 seconds after response commitment?

This is a schedule-level question. It is not a claim that variability has a universal effect, that delayed feedback is inherently better, or that the intervention changes the correctness of the response that was already committed.

## 2. Working timing decision

The current working primary clock is **22.5 seconds from response commitment to recall-prompt onset**.

| Assigned schedule | Delay values | Planned mean | Planned population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s / 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s / 3.5 s, equally often | 2.0 s | 1.5 s |

Feedback duration remains 500 ms in both conditions. These are two-point discrete schedules; do not describe them as normally distributed.

With the commitment-anchored recall clock, the interval from feedback offset to recall varies inversely with the assigned delay:

- 1.9 s delay: 20.1 s from feedback offset to recall.
- 2.1 s delay: 19.9 s.
- 0.5 s delay: 21.5 s.
- 3.5 s delay: 18.5 s.

Both schedules have a mean feedback-offset-to-recall interval of 20.0 s, but the high-dispersion schedule has a much wider distribution. Therefore, the primary estimand is the effect of the **complete timing schedule under a fixed commitment-to-recall horizon**. It does not isolate feedback-delay variability from variability in the post-feedback retention interval.

The alternative clock in the current repository—recall 20 seconds after feedback offset—fixes post-feedback retention but allows commitment-to-recall time to vary. These clocks answer different questions and must not be combined in one primary analysis. The 22.5-second commitment-anchored clock is the current working decision from this checkpoint; the older 20-second feedback-offset-anchored version is retained as a documented alternative, not silently blended into the protocol.

## 3. Literature incorporated

### Worthy, Markman, and Maddox (2013)

Worthy, D. A., Markman, A. B., & Maddox, W. T. (2013). Feedback and stimulus-offset timing effects in perceptual category learning. *Brain and Cognition, 81*(2), 283–293. https://doi.org/10.1016/j.bandc.2012.11.006

Across three experiments, the authors found that feedback timing affected information–integration category learning, while rule-based learning showed a different pattern. In Experiment 2, larger feedback-delay variance around a 500 ms mean (SD = 150 ms versus 75 ms) attenuated information–integration learning. Experiment 3 suggested that stimulus-offset-to-feedback timing was more critical than response-to-feedback timing, although the reported differences were smaller than in earlier experiments.

**Implication:** NFOT must not claim novelty for the broad proposition that feedback-delay variability can affect learning. The stimulus-offset event must also be explicitly controlled and recorded.

### Foerde and Shohamy (2011)

Foerde, K., & Shohamy, D. (2011). Feedback timing modulates brain systems for learning in humans. *The Journal of Neuroscience, 31*(37), 13157–13167. https://doi.org/10.1523/JNEUROSCI.2701-11.2011

This work reported different contributions of striatal and hippocampal systems during immediate versus delayed feedback learning. It also reported better later memory for delayed feedback events in a separate behavioural study.

**Implication:** There is prior work connecting feedback timing, learning systems, and later episodic memory. NFOT cannot claim to be the first study of feedback timing and subsequent memory. The stimuli and memory outcome in that study differ from the proposed cue–action associative recall outcome.

### Höltje and Mecklinger (2020)

Höltje, G., & Mecklinger, A. (2020). Feedback timing modulates interactions between feedback processing and memory encoding: Evidence from event-related potentials. *Cognitive, Affective, & Behavioral Neuroscience, 20*(2), 250–264. https://doi.org/10.3758/s13415-019-00765-5

The study compared short (500 ms) and long (6,500 ms) feedback delays in a probabilistic learning task and tested later recognition of pictures presented with feedback. Its findings linked delayed feedback processing with subsequent memory, but its target was incidental memory for feedback-associated pictures, not memory for the learned cue–action association.

### Höltje and Mecklinger (2018)

Höltje, G., & Mecklinger, A. (2018). Electrophysiological reward signals predict episodic memory for immediate and delayed positive feedback events. *Brain Research, 1701*, 64–74. https://doi.org/10.1016/j.brainres.2018.07.011

This study found no behavioural effect of feedback delay on recognition memory for the incidental pictures, although electrophysiological activity in the feedback-related negativity time window predicted later memory for positive feedback pictures.

**Implication:** Findings about delayed feedback and subsequent memory are not uniformly positive. NFOT should use a non-directional primary hypothesis unless a stronger, task-specific prediction is justified independently.

## 4. Revised contribution boundary

A defensible target contribution is:

> An experimental test of whether mean-matched, discrete feedback-delay schedules with different dispersion affect one-shot associative recall when the commitment-to-recall interval is fixed.

This is narrower than “feedback variability affects learning” and narrower than “feedback timing affects memory.” It still requires a broader literature search before making a priority or first-study claim.

The primary outcome is downstream associative recall. Initial response correctness is measured before delay assignment and cannot be caused by that delay.

## 5. Timing events to record

The event log should retain raw timestamps for:

1. `t_c`: response commitment;
2. `t_o`: physical stimulus offset;
3. `t_cmd`: feedback command;
4. `t_fon`: measured physical feedback onset;
5. `t_foff`: measured physical feedback offset;
6. `t_test`: recall-prompt onset;
7. recall response and response timestamp.

Derive, but do not substitute for raw records:

- response-to-feedback: `t_fon - t_c`;
- stimulus-offset-to-feedback: `t_fon - t_o`;
- feedback-offset-to-recall: `t_test - t_foff`;
- commitment-to-recall: `t_test - t_c`.

The stimulus-offset policy must be identical across conditions and fixed before piloting. A defensible candidate is to remove the task stimulus immediately after response commitment in every condition, then begin the assigned delay. This would make stimulus-offset-to-feedback and response-to-feedback intervals approximately coincide, subject to measured display timing. Do not assume software command timestamps are physical onset/offset. If claims depend on physical presentation timing, validate the display with an appropriate synchronized measurement method.

## 6. Repository conflicts discovered

The current `main` branch contains incompatible specifications:

| File | Current specification | Conflict |
|---|---|---|
| `README.md` | Recall 20 s after measured feedback offset; describes within-participant blocked randomization | Conflicts with the current 22.5 s commitment-anchored working decision and the later parallel-group design decision |
| `src/docs/PROSPECTIVE_TIMING_EXPERIMENT.md` | Within-participant episode randomization; 20 s after feedback offset | Conflicts with the design decision and current clock |
| `src/docs/NFOT_EXP_001_DESIGN_DECISION.md` | Participant-randomized parallel groups; 20 s after feedback offset | Design choice is not reflected in the protocol or analysis code; clock is outdated relative to this checkpoint |
| `src/docs/LEARNING_TASK_SPECIFICATION.md` | Recall 20 s after feedback offset; within-participant estimand language | Must be aligned with whichever design is finally selected |
| `src/analysis/prospective_analysis.py` | Requires both conditions within each participant-by-block and permutes condition labels within those blocks | Implements within-participant randomization, not the parallel-group design decision |
| `src/analysis/exp001_design_comparison.py` | Simulates a participant-randomized parallel-group design | Does not, by itself, compare all candidate designs or validate the alternative estimators |

**Change-control rule:** do not overwrite the canonical protocol or analysis script until the primary clock, randomization design, and estimand are reconciled. This checkpoint is deliberately additive.

## 7. Provisional design recommendation

Retain the participant-randomized parallel-group design as the primary candidate because the task involves cumulative learning and learned associations may carry over across episodes or blocks. Each participant would receive one schedule for the full session; the two delay values within that assigned schedule would be balanced across episodes.

This remains a provisional design choice. Before freezing it, computational validation should compare parallel-group, episode-randomized, and block-randomized alternatives using each design's actual allocation procedure and matching estimator. The comparison must include participant heterogeneity, item difficulty, practice/fatigue, carryover, timing non-adherence, missing outcomes, Type I error, power, bias, interval coverage, and participant requirements. Because the designs target different estimands, their power figures must not be presented as directly interchangeable.

The current `prospective_analysis.py` must not be used for a parallel-group study: it assumes every participant contributes both conditions. A new analysis implementation must use participants as the randomized units, preserve intention-to-treat assignment, and reproduce the actual participant-allocation procedure in its randomization test.

## 8. Remaining protocol gates

Before confirmatory data collection:

- Reconcile the clock and randomization design across README, protocol, task specification, hypotheses, and analysis code.
- Freeze stimulus offset timing and validate physical event timestamps.
- Finalize stimulus/item construction, trial count, foil rules, block/session cadence, and item counterbalancing.
- Define missing-data and technical-exclusion rules before outcome inspection.
- Conduct computational operating-characteristic comparisons for the competing designs.
- Calibrate sample-size scenarios using defensible pilot or external assumptions; the historical 444 trials are not independent experimental participants.
- Obtain qualified adult supervision and all required ethics review, guardian permission, participant consent/assent, safeguarding, and data-protection arrangements before any human recruitment or data collection.

## 9. Current status

- Literature boundary: updated.
- Primary research question: narrowed.
- Working primary clock: 22.5 s after response commitment.
- Delay schedules: retained provisionally.
- Parallel-group allocation: retained as the leading candidate, not yet fully validated.
- Canonical protocol and analysis code: not yet changed because they conflict.
- Empirical evidence for the proposed NFOT effect: none.

## References

- Foerde, K., & Shohamy, D. (2011). https://doi.org/10.1523/JNEUROSCI.2701-11.2011
- Höltje, G., & Mecklinger, A. (2018). https://doi.org/10.1016/j.brainres.2018.07.011
- Höltje, G., & Mecklinger, A. (2020). https://doi.org/10.3758/s13415-019-00765-5
- Worthy, D. A., Markman, A. B., & Maddox, W. T. (2013). https://doi.org/10.1016/j.bandc.2012.11.006
