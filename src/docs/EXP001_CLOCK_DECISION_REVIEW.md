> **Historical decision-support note — superseded.** On 2026-12-14, the primary recall clock was selected as 20 seconds after measured feedback offset, and the participant-randomized 1:1 parallel-group allocation was selected. The canonical decisions are in `NFOT_EXP_001_CLOCK_DECISION.md` and `NFOT_EXP_001_DESIGN_DECISION.md`. The current analysis implementation is `src/analysis/prospective_analysis.py`; this document's unresolved-choice statements below are retained only as historical reasoning and must not be treated as current status.

# NFOT-EXP-001: Recall-clock decision review

**Status:** decision-support draft; not a final protocol, preregistration, ethics approval, or authorization to collect human data.  
**Branch:** `research/exp001-clock-decision-review`  
**Purpose:** make the consequence of the two conflicting recall clocks explicit before any canonical protocol or analysis code is changed.

## 1. The unresolved choice

The repository checkpoint dated 2026-12-12 identifies a working clock of **22.5 seconds from response commitment to recall-prompt onset**.

The 2026-12-10 design decision supplied for review specifies **20 seconds from feedback offset to recall-prompt onset**.

These are different timing policies. Neither should be silently substituted for the other.

The candidate delay schedules are:

| Schedule | Post-commit delay values | Mean delay | Population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s and 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s and 3.5 s, equally often | 2.0 s | 1.5 s |

Feedback duration is provisionally 0.5 seconds in both conditions. Delay assignment is after response commitment. The schedules are two-point discrete distributions; they should not be described as normal distributions. They differ in their support/range as well as their dispersion, so the intervention is a comparison of these complete schedules, not a mathematically pure manipulation of variance alone.

## 2. Consequences of each clock

### Option A — fixed 22.5-second commitment-to-recall interval

Recall-prompt onset is scheduled 22.5 seconds after response commitment.

| Assigned delay | Feedback offset to recall |
|---:|---:|
| 0.5 s | 21.5 s |
| 1.9 s | 20.1 s |
| 2.1 s | 19.9 s |
| 3.5 s | 18.5 s |

This fixes the total commitment-to-test horizon. It means the post-feedback retention interval varies inversely with the assigned delay. The estimand is the effect of assignment to the complete feedback-timing schedule under a fixed commitment-to-recall horizon. It is not an isolated effect of delay dispersion independent of post-feedback retention time.

### Option B — fixed 20-second feedback-offset-to-recall interval

Recall-prompt onset is scheduled 20 seconds after measured feedback offset.

| Assigned delay | Commitment to recall |
|---:|---:|
| 0.5 s | 21.0 s |
| 1.9 s | 22.4 s |
| 2.1 s | 22.6 s |
| 3.5 s | 24.0 s |

This fixes the post-feedback retention interval. Total commitment-to-test time varies with the assigned delay. The mean commitment-to-recall interval is 22.5 seconds in both schedules, but individual intervals differ.

## 3. Scientific interpretation

- Option A asks about the schedule's effect when the total time from response commitment to memory test is held fixed.
- Option B asks about the schedule's effect when the time from feedback offset to memory test is held fixed.
- Neither clock is universally correct. The choice must follow the intended estimand and the substantive theory of what interval should be controlled.
- If the central claim is about feedback timing relative to a learning event and subsequent memory, the protocol must state whether the relevant memory interval begins at response commitment or at feedback offset.
- The primary outcome, prompt onset, response window, and all event timestamps must be defined consistently. Software command timestamps must not be mislabeled as measured physical display onset or offset.

## 4. Decision required before canonical edits

Select one primary clock and state the corresponding estimand in one sentence. Then reconcile all affected documents and code in a single reviewed change set:

- `README.md`
- `src/docs/PROSPECTIVE_TIMING_EXPERIMENT.md`
- `src/docs/NFOT_EXP_001_DESIGN_DECISION.md`
- `src/docs/LEARNING_TASK_SPECIFICATION.md`
- `src/analysis/prospective_analysis.py`
- `src/analysis/exp001_design_comparison.py`

Do not combine the 22.5-second commitment-anchored rule with the 20-second feedback-offset-anchored rule in one protocol. Do not treat the existing analysis script as valid for a participant-randomized parallel-group design until its assumptions and implementation are checked against the selected allocation scheme.

## 5. Work that can proceed without choosing the clock

The following can be developed independently of the clock decision:

1. Audit the simulation assumptions and label every uncalibrated parameter as hypothetical.
2. Compare participant-randomized parallel groups, episode-randomized within-participant allocation, and block-randomized crossover designs using design-appropriate estimands and analysis procedures.
3. Evaluate the agreed episode-count sensitivity grid (8, 10, 12, 16, and 20 episodes per participant). Ten episodes is a scenario to examine, not a guarantee against bias or a validated optimum.
4. Include null and positive/negative effects, participant heterogeneity, item difficulty, practice/fatigue, treatment history/carryover, non-adherence, timing measurement error, and missingness.
5. Report Type I error, power, bias, interval coverage and width, and participant requirements. Do not present simulated operating characteristics as empirical properties of human memory.

## 6. Human-participant boundary

This document and all simulations are design work only. No human recruitment, testing, or data collection is authorized by this draft. Any future human study requires appropriate institutional ethics review, qualified adult supervision, informed consent and age-appropriate assent, guardian permission where applicable, safeguarding, and a data-protection plan.

## 7. Current disposition

**No clock is selected by this draft.** The 22.5-second commitment-anchored clock remains the latest repository checkpoint's working choice; the 20-second feedback-offset-anchored clock remains a documented alternative from the supplied design decision. The canonical protocol and analysis code must not be changed until the choice is explicit.
