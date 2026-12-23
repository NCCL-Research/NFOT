# NFOT prospective experiment: randomized feedback-delay schedule regimens

**Status:** protocol proposal for computational and design review; not a completed or approved human-subjects study.  
**Version:** 1.4-draft  
**Primary question:** At the same planned mean response-commitment-to-feedback-onset delay, does assignment to one of two discrete post-response feedback-delay schedules change subsequent cue–action associative recall when recall is tested 20 seconds after measured feedback offset?

## 1. Design

Use a 1:1 participant-randomized parallel-group design. Each participant remains in one assigned schedule for the full session.

| Assigned regimen | Post-commit delays | Planned mean | Population SD |
|---|---|---:|---:|
| Low dispersion | 1.9 s and 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s and 3.5 s, equally often | 2.0 s | 1.5 s |

Within each participant's assigned regimen, balance the two delay values across episodes using the seeded metadata helper `generate_parallel_regimen_delay_sequence`. The helper requires an even number of episodes and does not implement task-runtime concealment or timing. The task must keep each upcoming value concealed from the participant and apply it only after response commitment. Feedback duration is provisionally 500 ms in both groups. Keep feedback content and presentation identical.

The two schedules differ in support and range as well as dispersion. This is a comparison of complete schedule regimens, not an isolated causal manipulation of variance independent of the individual delay values.

**Construct boundary:** EXP-001 is a related prospective operational test motivated by NFOT. Its manipulated interval is response commitment to feedback presentation onset; it is not the historical Write-Back Gap (WBG), which retains its own event-marker definition and provenance limitations. Do not use EXP-001 outcomes to claim that historical WBG has been directly manipulated or validated.

For participant \(i\), episode \(j\), define the immutable response-commitment time as \(t_{c,ij}\), feedback presentation onset as \(t_{f,on,ij}\), assigned target delay as \(d_{ij}\), and achieved delay as \(D_{ij}=t_{f,on,ij}-t_{c,ij}\). When physical onset is not independently measured, label the achieved interval as software-marker-anchored and identify the marker; do not report it as physical display timing.

## 2. Recall clock and primary estimand

Present the one-shot recall prompt **20 seconds after measured feedback offset**:

`t_recall = t_feedback_offset + 20 s`

This fixes the post-feedback retention interval; commitment-to-recall time varies with the assigned delay. Do not mix this with a 22.5-second commitment-anchored clock.

The retained 20-second interval must have a prespecified task state: define what remains visible, whether any distractor/rehearsal activity or later learning episode occurs before the recall prompt, and how all events are timestamped. Recall prompts must not overlap. The provisional 45-second episode cadence must be validated against the maximum 3.5-second delay, 500 ms feedback duration, the 20-second post-feedback interval, the recall-response window, and reset time; it is not yet a frozen protocol parameter.

Primary outcome: binary accuracy on one-shot cue–action associative recall.

Primary estimand: equal-participant-weighted intention-to-treat difference in mean participant recall proportion, high-dispersion assignment minus low-dispersion assignment. Participants are the independent randomized units; episodes are repeated observations nested within participants.

The estimand is the effect of assignment to the two complete schedule regimens under this fixed post-feedback horizon. It does not identify a neural mechanism or a pure variance effect.

Primary hypothesis: two-sided and non-directional. Under the sharp randomization null, assignment has no effect on any participant-episode recall outcome; the alternative is \(\Delta_{\mathrm{regimen}}\ne0\). No direction is prespecified.

## 3. Trial sequence

1. Present an abstract cue and response prompt.
2. Present a fixed choice set of abstract action symbols.
3. Record the selected option, response-commitment timestamp, and initial-choice correctness.
4. Only after commitment, assign the episode's delay value within the participant's already assigned regimen.
5. After the assigned delay, present the correct cue–action association for the same provisional 500 ms duration in both groups.
6. Present the one-shot recall prompt 20 seconds after measured feedback offset. Record one response; do not provide correctness feedback during the recall test.

The timing schedule is a proposed manipulation, not a claim about an established optimal biological interval.

## 3.1 Feedback attribution and delay-interval contents

Feedback must explicitly communicate the correct cue–action association, independent of the participant's initial choice. Record the selected action, correct action, initial-choice correctness, feedback content/version, and later recall response as distinct fields. Do not use an ambiguous feedback symbol that leaves unclear whether the information refers to the cue, the action, or the correctness of the just-made response.

Define and hold constant the screen and task state throughout the post-commit delay in both assigned groups. Specify whether the cue and response alternatives remain visible, whether the screen is blank, and whether any secondary task, distractor, or rehearsal prompt occurs. Timestamp these events. Working-memory load and anticipatory activity during delays can alter learning; recent EEG work also indicates that action-versus-stimulus credit assignment affects feedback processing. Treat these as design constraints, not as evidence for a specific mechanism.

The primary recall outcome remains the correct cue–action association. Error–target memory is not a selected primary outcome.

## 4. Timing and measurement

Record distinct raw timestamps for cue/stimulus onset and offset, response-choice display onset and offset, response commitment, randomized feedback command, software marker, measured physical feedback onset/offset (if physical timing is claimed), recall-prompt onset, and recall response. Do not collapse stimulus offset and response commitment into one event. Worthy et al. (2013) found stimulus-offset-to-feedback timing to be important in its category-learning task, so the exact stimulus whose offset is relevant here and its relation to response commitment must be explicitly defined and controlled or balanced before protocol freeze.

A software callback or display command is not a measurement of physical display onset or offset. If physical timing is part of the operational claim, validate it with an appropriate display-synchronized method and document conversion to the analysis timebase. Preserve raw timestamps.

## 5. Assignment, counterbalancing, and controls

- Randomize participants by fixed-size complete randomization: for an even planned sample of at least four, use a seeded permutation and assign exactly half to each regimen. The current allocation helper does not implement stratification or permuted blocks. Preserve the input ID order, seed, allocation output, and protocol version.
- Keep assignment fixed for the participant's full session.
- Balance the two delay values within each participant.
- Counterbalance cue–action item sets, item difficulty, foil similarity, and serial position across groups.
- Do not allow the participant or session operator to choose the assigned regimen.
- Keep cue/action content, feedback information, visual layout, and intended feedback duration identical across groups.
- Do not reuse a learned mapping within a participant unless repetition is an explicitly balanced factor.

## 6. Data and primary analysis

Required columns for `src/analysis/prospective_analysis.py`:

- `participant_id`
- `episode_id` (unique within participant)
- `assigned_condition` (`low_spread` or `high_spread`, constant within participant)
- `assigned_delay_s`
- `feedback_delay_s` (achieved response-commitment-to-feedback-onset interval on the declared timebase; identify whether the endpoint is a validated physical measurement or a software presentation marker)
- `feedback_duration_s`
- `recall_correct` (0/1; missing values must be retained and reported)

Retain additional raw event timestamps, physical timing measurements if collected, recall response, stimulus and item-set identifiers, serial position, protocol version, allocation seed/sequence identifier, and reason codes for missingness or deviations.

Primary analysis: calculate one recall proportion per participant, then compare the mean participant proportions between randomized groups. Use participant-level randomization inference that preserves the 1:1 group sizes and a participant-level bootstrap interval. Report group denominators, participant outcome distributions, assigned and achieved delay summaries, absolute assignment error, feedback duration, and missingness by group.

The current analysis implementation refuses incomplete recall outcomes. This is an explicit limitation, not a missing-data solution. A missing-outcome strategy and sensitivity analyses must be prespecified before confirmatory use. Do not silently code missing responses as incorrect or present complete-case results as unbiased without justified assumptions.

Achieved delay is a manipulation check, not the randomized treatment. Do not replace assigned condition with achieved delay in the primary intention-to-treat analysis. The randomized treatment is assignment to the complete participant-level schedule regimen; episode-level values are assigned targets, while `feedback_delay_s` records achieved timing on its declared timebase.

## 7. Task specification still to freeze

The abstract-symbol learning task remains a design draft. Before any confirmatory study, specify the stimulus bank, number of associations, response alternatives, response modality, exposure duration, response deadline, foil-generation rules, trial count, item-set counterbalancing, session duration, missing-data handling, exclusions, timing-validation procedure, and pilot acceptance criteria. Do not treat these as already implemented.

## 8. Computational validation and sample size

The historical 444-row table must not be treated as 444 independent participants. No confirmatory sample size is recommended yet.

Run scenario-based simulations using the actual 1:1 participant-randomized parallel-group allocation and participant-level randomization test. Generate trial-level binary recall outcomes for the protocol's number of episodes per participant, with the two assigned delay values balanced within each participant. Participants remain in one schedule group throughout; there is no within-participant condition-label or participant-by-block randomization in this protocol.

The current study-level operating-characteristic simulator is `src/analysis/exp001_design_comparison.py`. It implements participant-level 1:1 allocation, balanced within-participant delay values, a participant-label randomization test, and a participant bootstrap interval. Its synthetic data-generating process includes participant heterogeneity, a simplified item-difficulty component, a linear practice trend, a regimen-level treatment effect, deterministic adherence attenuation, and non-differential or group-differential episode missingness. Studies with any missing recall outcome are marked non-estimable to match the current primary analysis rule; report analysis availability alongside any conditional rejection rate. It does not assign separate outcome effects to the four individual delay values, and it does not simulate event-level physical display timing, timing measurement error, feedback-credit assignment, or interval visual/cognitive contents. All values are hypothetical and the simulator is not a validated model of human memory.

The separate `src/analysis/power_sensitivity.py` is a simpler trial-level scenario simulator. It is useful as a compact sensitivity tool but is not the current richer study-level simulator. Do not interpret either script's output as empirical power or a sample-size recommendation.

All uncalibrated parameters must be labelled hypothetical; synthetic simulations are not empirical properties of human memory. Validate Type I error across a documented scenario grid and examine power across plausible effects before any sample-size discussion. No sample-size recommendation is implied by the simulator defaults.

Compare alternative designs only with design-appropriate estimands and tests. Do not compare their power as though they target the same causal quantity.

## 9. Falsifiable interpretations

- A supported regimen effect requires a prespecified contrast and uncertainty interval, successful timing manipulation, and no major differential technical failure.
- A non-significant result is not evidence of no effect unless the interval is sufficiently precise to rule out the prespecified effect of interest.
- Failed separation of achieved schedule means or dispersions means the intended manipulation was not delivered.
- Differential missingness, timing error, floor/ceiling performance, or condition-specific task disruption may undermine interpretation.

A positive result would support an effect of assignment to these schedules on this recall task only. It would be evidence about this related post-response operational test, not direct validation of historical WBG. It would not validate NFOT as a general theory, establish a neural mechanism, demonstrate P300-BCI performance enhancement, or establish clinical benefit.

## 10. Human-participant safeguards

This proposal is not ethics approval. No recruitment, human piloting, or data collection is authorized by this document. Any future study requires appropriate institutional review, qualified adult supervision, informed consent and age-appropriate assent, guardian permission where applicable, safeguarding, privacy protections, and a data-retention plan before it begins.
