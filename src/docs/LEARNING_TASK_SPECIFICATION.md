# Abstract-Symbol Associative Learning Task Specification

**Status:** Design draft for review; not an approved human-subjects protocol  
**Related design:** `PROSPECTIVE_TIMING_EXPERIMENT.md`  
**Research question:** Does feedback-delay dispersion affect subsequent associative memory when mean feedback delay is held constant?

## 1. Task concept

Use a nonverbal, arbitrary visual-association task. Participants learn mappings between unfamiliar abstract cue symbols and abstract action symbols. Avoid words, familiar objects, culturally specific imagery, and semantic labels so that prior vocabulary and topic knowledge are less likely to determine performance.

The task is intended to measure memory for a newly presented association, not intelligence, general learning ability, or clinical/neurodivergent status.

## 2. Trial sequence (proposed)

1. **Cue:** Present one abstract cue symbol with a fixed response prompt.
2. **Choice:** Present a small, fixed set of abstract action-symbol options. The participant selects one using the assigned response control.
3. **Commitment:** Record the selected option, response-commitment timestamp, and whether the initial choice was correct. This occurs before timing-condition randomization.
4. **Randomized wait:** Randomly assign and apply the trial's feedback-delay condition after response commitment, according to the schedule defined in the parent experiment protocol.
5. **Feedback:** Present the correct cue–action association for a fixed 500 ms, regardless of whether the initial choice was correct. Feedback must be visually unambiguous and identical across timing conditions.
6. **Recall:** At a fixed interval of 20 s after measured feedback offset, present the cue again with the correct action and three plausible foils. Record one response and its timestamp. Do not provide correctness feedback during this recall test.

The primary outcome is binary one-shot associative recall accuracy. The timing of the recall test is anchored to feedback offset; therefore, commitment-to-test time differs with feedback delay. This operational choice must remain explicit in the protocol and interpretation.

## 3. Stimulus construction

- Create a stimulus bank of abstract, unfamiliar cue glyphs and a separate bank of abstract action glyphs.
- Use simple, distinguishable shapes with controlled visual complexity, size, contrast, and display area.
- Avoid letters, numerals, flags, religious or political symbols, emoji, recognizable logos, and images with obvious real-world meanings.
- Do not rely on color alone to distinguish symbols; ensure grayscale distinguishability and accessible contrast.
- Predefine the symbol-generation procedure and preserve a versioned stimulus manifest.
- Screen stimuli for accidental resemblance, ambiguity, and unequal visual salience before any participant study.
- Use each cue–target mapping only as specified in the frozen trial schedule. Do not silently reuse a mapping across conditions or participants.

The final number of associations, symbol dimensions, and foil-generation rules remain pilot-design decisions; they must be fixed before confirmatory data collection.

## 4. Assignment and counterbalancing

- Randomize feedback-delay condition after response commitment, as specified in the parent protocol.
- Keep the mean assigned feedback delay matched between the low- and high-dispersion conditions.
- Counterbalance cue–target pair sets across conditions and participants so that particular symbols, pair difficulty, foil similarity, and serial position are not systematically associated with one timing condition.
- Use a reproducible, recorded randomization procedure and preserve the allocation seed or equivalent audit record.
- Ensure the four recall options contain exactly one correct target and three foils, with foil selection rules fixed in advance.
- Do not let the participant or session operator choose the delay condition.

## 5. Response and event records

Record trial-level data sufficient to reconstruct assignment, timing, and outcome:

- participant pseudonymous ID, session ID, block ID, and episode ID;
- cue ID, target-action ID, foil IDs, and stimulus-manifest version;
- assigned condition and assigned delay;
- initial choice, initial-choice correctness, and response-commitment timestamp;
- feedback command timestamp and software event-marker timestamp;
- measured physical feedback onset and offset, if physical timing is claimed;
- recall prompt timestamp, selected option, response timestamp, and binary correctness;
- interruptions, missed responses, software errors, and protocol deviations.

Keep software markers distinct from physical display measurements. A software command or event marker must not be described as physical onset/offset without independent validation. If physical display timing is part of the estimand, validate it with an appropriate display-synchronized measurement method before the study.

## 6. Outcome definition

For each eligible episode:

`recall_correct = 1` if the participant selects the correct action symbol at the one-shot recall test, and `0` otherwise.

The primary estimand remains the equal-participant-weighted high-dispersion minus low-dispersion difference in recall probability, analyzed by intention to treat using the blocked randomization procedure specified in the parent protocol and analysis plan.

Initial-choice correctness is measured before delay assignment. It may be used in a prespecified precision-adjusted or sensitivity analysis, but it must not replace the unadjusted intention-to-treat estimate. Report the number of randomized episodes, missing recall outcomes, protocol deviations, and participant-level condition summaries. Do not silently code missing responses as incorrect; define missingness and handling before data collection and report sensitivity analyses where appropriate.

## 7. Pilot checks (not hypothesis testing)

A supervised pilot should assess:

- whether instructions are understood without introducing semantic hints;
- whether symbols and foils are visually distinguishable;
- whether the task has floor or ceiling performance;
- whether response controls and event logging work reliably;
- whether the intended feedback delays and recall interval are achieved;
- fatigue, frustration, accessibility, and total session burden;
- whether pair sets and serial positions are adequately counterbalanced.

Pilot data should be kept separate from confirmatory data unless a documented design-stage rule explicitly permits otherwise. Any changes to stimuli, timing, or task structure after the pilot must be versioned.

## 8. Interpretation limits

This task can test a narrowly defined effect of assigned feedback-delay schedules on immediate associative recall in this task. It cannot, by itself, establish a neural mechanism, improve P300-BCI performance, demonstrate clinical benefit, diagnose a learning difference, or justify claims about all neurodivergent learners.

A result from this task should not be generalized beyond the studied task and population without further evidence.

## 9. Human-participant safeguards

No human-participant data collection should begin until the applicable institutional or competition rules, independent adult supervision, ethics review or determination, consent/assent requirements, privacy protections, and data-retention plan have been addressed. Participation must be voluntary, low burden, and free of academic or personal pressure. Do not collect unnecessary identifying or sensitive information.

## 10. Decisions still required before protocol freeze

1. Final cue and action symbol-bank construction and validation.
2. Number of unique associations and trials per participant.
3. Exact choice-set and foil-similarity rules.
4. Block structure, item-set counterbalancing, and session duration.
5. Missing-data and exclusion rules.
6. Physical display-timing validation plan.
7. Pilot acceptance criteria and confirmatory protocol version.
