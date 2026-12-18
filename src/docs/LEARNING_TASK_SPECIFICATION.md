# Abstract-Symbol Associative Learning Task Specification

**Status:** design draft for review; not an approved human-subjects protocol  
**Related protocol:** `PROSPECTIVE_TIMING_EXPERIMENT.md`  
**Research question:** Does assignment to one of two mean-matched feedback-delay schedule regimens affect subsequent associative recall?

## 1. Task concept

Use a nonverbal arbitrary visual-association task. Participants learn mappings between unfamiliar abstract cue symbols and abstract action symbols. Avoid words, familiar objects, culturally specific imagery, and semantic labels.

The task measures memory for a newly presented association. It is not a measure of intelligence, general learning ability, or clinical/neurodivergent status.

## 2. Proposed episode sequence

1. Present one abstract cue symbol with a fixed response prompt.
2. Present a small, fixed set of abstract action-symbol options.
3. Record the selected option, response-commitment timestamp, and initial-choice correctness.
4. After response commitment, assign a delay value within the participant's preassigned schedule regimen.
5. Present the correct cue–action association after that delay, for a provisionally fixed 500 ms in both groups.
6. Present the cue again for one-shot recall **20 seconds after measured feedback offset**. Include the correct action and three foils; record one response without correctness feedback.

The recall clock is feedback-offset anchored. Commitment-to-recall elapsed time therefore varies with the assigned delay.

## 3. Assignment

The parent protocol specifies participant-randomized 1:1 parallel groups. Each participant remains in one regimen for the full session:

- Low dispersion: 1.9 s and 2.1 s equally often.
- High dispersion: 0.5 s and 3.5 s equally often.

Both schedules have a planned mean of 2.0 s. Within each participant, balance the two assigned delay values. Reveal/instantiate the episode delay only after response commitment. Do not randomize a participant between the two regimens.

The schedules differ in support and range as well as dispersion. Do not describe the design as isolating variance alone.

## 4. Stimulus construction

- Create a versioned bank of unfamiliar cue glyphs and a separate bank of action glyphs.
- Use distinguishable shapes with controlled visual complexity, size, contrast, and display area.
- Avoid letters, numerals, flags, religious or political symbols, emoji, recognizable logos, and semantically meaningful images.
- Do not rely on color alone; ensure grayscale distinguishability and accessible contrast.
- Predefine symbol generation and preserve a stimulus manifest.
- Screen for ambiguity, accidental resemblance, and unequal visual salience before any participant study.

The final number of associations, symbol dimensions, and foil-generation rules remain undecided.

## 5. Counterbalancing and response records

Counterbalance cue–target item sets, foil similarity, and serial position across the randomized groups so that item properties are not systematically associated with regimen.

Record participant pseudonymous ID, session and episode IDs, cue/target/foil IDs, stimulus-manifest version, assigned regimen and delay, initial choice and correctness, cue/stimulus onset and offset timestamps, response-choice display onset and offset timestamps, response-commitment timestamp, feedback command and software-marker timestamps, measured physical onset/offset if claimed, recall-prompt timestamp, recall response, correctness, interruptions, software errors, and protocol deviations.

Do not treat stimulus offset and response commitment as interchangeable. Worthy et al. (2013) found stimulus-offset-to-feedback timing to be important in a category-learning task. The exact display element whose offset is relevant to this associative task, and its relation to response commitment, must be defined and controlled or balanced before the protocol is frozen.

Keep software markers distinct from physical display measurements. A display command or event marker must not be described as physical onset/offset without independent validation.

## 6. Outcome and analysis unit

`recall_correct = 1` if the participant selects the correct action symbol at the one-shot recall test; otherwise 0.

The primary analysis unit is the participant, because the regimen is randomized between participants. Calculate each participant's recall proportion and compare mean participant proportions between groups, high minus low. Episodes are repeated observations, not independent randomized units.

Initial-choice correctness occurs before delay assignment. It may be retained for a prespecified precision-adjusted or sensitivity analysis, but it does not replace the primary unadjusted intention-to-treat estimate.

Missing recall responses must be recorded as missing with reason codes, not silently coded as incorrect. The primary analysis implementation currently refuses incomplete outcomes; missing-data handling and sensitivity analyses remain to be specified before confirmatory use.

## 7. Pilot-design checklist

The task remains a draft. Before any human-participant work, a qualified adult and the appropriate review body must approve a low-burden, safeguarded procedure. The design checklist includes instruction comprehension, symbol/foil discriminability, floor/ceiling performance, response-control reliability, timing accuracy, fatigue, accessibility, session burden, and item-set balance. Pilot data must be kept separate from confirmatory data unless a documented design-stage rule explicitly permits otherwise.

## Feedback attribution and the delay interval

Feedback must make the correct cue–action association explicit regardless of the participant's initial choice. Store the cue ID, selected action, correct action, initial-choice correctness, feedback content/version, and later recall response as separate fields. Do not let the participant infer whether feedback refers to the stimulus, their action, or the correctness of the response from an ambiguous signal.

Specify exactly what is displayed between response commitment and feedback: cue visibility, response-option visibility, blank screen or other content, and any secondary activity. Keep these features identical across assigned schedule groups and timestamp them. Prior work indicates that working-memory load and anticipatory processing during a delay may matter, while recent EEG work shows that beliefs about action-versus-stimulus feedback attribution can shape feedback-locked responses. These findings motivate precise task semantics and control of interval contents; they do not establish a neural mechanism for NFOT.

The selected primary retrieval outcome remains one-shot recall of the correct cue–action mapping. Recall of an initially incorrect action is not a co-primary outcome.

## 8. Interpretation limits

This task can test a narrowly defined effect of assignment to these schedule regimens on immediate associative recall in this task. It cannot establish a neural mechanism, improve P300-BCI performance, demonstrate clinical benefit, diagnose a learning difference, or justify claims about all neurodivergent learners.

## 9. Human-participant safeguards

No recruitment, human piloting, or data collection is authorized by this draft. Any future study requires applicable institutional/competition review, independent qualified adult supervision, ethics review or determination, consent/assent and guardian permission where applicable, privacy protections, and a data-retention plan before it begins.
