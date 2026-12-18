# NFOT-EXP-001: Prospective Feedback-Dispersion Experiment

**Document:** Operational specification  
**Version:** 0.1 (design draft)  
**Status:** Proposed; not preregistered, not ethics-approved, and not ready for participant data collection  
**Protocol family:** Prospective randomized intervention  
**Primary clock:** 20 seconds after measured feedback offset  
**Supersedes:** Nothing. This document operationalizes the existing prospective timing proposal without replacing the historical analysis or changing its data.

## 1. Research question

When the planned mean post-response feedback delay is held at 2.0 seconds, does assigning a participant to a high-dispersion rather than low-dispersion feedback-delay schedule change the probability that they correctly recall the cue–action association 20 seconds after feedback ends?

The intervention is the **assigned distribution of post-response feedback delays**, not a biological timing variable. The experiment tests the effect of these two concrete schedules in this task. It does not, by itself, test every possible form of temporal variability or establish a neural mechanism.

## 2. Confirmatory hypothesis

Let \(Y_{ij}=1\) when participant \(i\) correctly recalls the cue–action association on episode \(j\), and 0 otherwise. Let \(Z_i\) denote the randomized schedule assignment for that episode.

- **H1 (directional):** The participant-average probability of correct recall is higher under the low-dispersion schedule than under the high-dispersion schedule.
- **H0 (sharp randomization null):** Participant-level assignment to low versus high dispersion has no effect on any episode's recall outcome under the specified allocation.
- **Estimand:** The difference in mean participant-level recall proportions between randomized groups:
  
  \[
  \Delta_{\mathrm{regimen}} = E_i[\bar Y_i(H)] - E_i[\bar Y_i(L)].
  \]
  
  A negative value favours the low-dispersion schedule. This is the intention-to-treat effect of assignment to the complete schedule regimen over the session, under the fixed post-feedback recall clock.

The directional hypothesis is a prediction, not an observed result. No effect size is asserted from the historical dataset.

## 3. Randomized schedules

Each participant is randomized once, before the session, to the low- or high-dispersion schedule and remains in that group throughout the session. Within the assigned schedule, each eligible episode's delay value is selected according to a pre-generated balanced sequence only after the participant has committed their response. The future delay must not be disclosed before commitment.

| Schedule | Assigned delay values | Planned mean | Planned population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s, 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s, 3.5 s, equally often | 2.0 s | 1.5 s |

The assigned delay is measured from the predeclared response-commitment event to the named feedback event. Separately record cue/stimulus onset and offset and response-choice display onset and offset. Do not assume that a relevant stimulus offset coincides with response commitment. Worthy et al. (2013) found stimulus-offset-to-feedback timing to be important in a category-learning task, so this task must identify which display offset is scientifically relevant and specify its relationship to response commitment before protocol freeze. The exact software event and any physical display measurement must be named in the implementation record; a software callback must not be described as physical display onset.

Feedback content and intended display duration are held constant across schedules. The existing proposal specifies a 500 ms feedback duration. The task must verify that the content is legible and equivalently presented before this duration is frozen for confirmatory use.

Participant allocation is 1:1 between groups using a reproducible procedure. Any stratification variables and allocation block sizes must be declared in advance. Within each participant, the two delay values in the assigned schedule are balanced across episodes. Store the participant allocation and within-participant delay sequence, including seeds and protocol version. Do not randomize participants by episode or switch their schedule between blocks.

## 4. Primary outcome and clock

**Primary outcome:** binary accuracy (0/1) on a one-shot cue–action association recall test.

**Primary clock:** the recall prompt is presented 20.0 seconds after the measured offset of that episode's feedback. This preserves the existing protocol decision. It holds the post-feedback interval constant; therefore, commitment-to-recall time necessarily differs according to the assigned feedback delay.

The measured feedback offset must be operationally defined before data collection. If the study only records a software marker, the report must call it a software-marker-anchored interval. If the claim requires physical display offset, use a validated synchronized measurement of actual display presentation and record its uncertainty. Do not silently treat the two as equivalent.

The 22.5-second commitment-anchored clock is **not** part of this primary protocol and must not be mixed into the primary analysis. It would answer a different question because the time from feedback to recall would then vary.

## 5. Proposed task structure (to be frozen after a supervised pilot)

The task is a repeated series of discrete cue–action learning episodes:

1. Present one cue and a fixed set of response alternatives.
2. Record the participant's response and an immutable response-commitment timestamp.
3. Only after commitment, reveal the randomized feedback delay.
4. Present the same pre-specified feedback format and intended duration in both conditions. Feedback communicates the correct cue–action association, regardless of whether the initial response was correct.
5. Present a one-shot recall prompt for that episode's cue–action association 20.0 seconds after the measured feedback offset.
6. Score the response against the pre-generated answer key using a deterministic rule.

The cue set, action set, number of alternatives, cue exposure, response deadline, feedback wording/symbols, recall response format, recall deadline, scoring rule, and item counterbalancing are **not yet frozen**. They must be specified in a versioned task appendix before confirmatory data collection. The pilot must check comprehension, floor/ceiling performance, legibility, and timing feasibility; pilot outcomes must not be pooled into the confirmatory dataset unless that pooling is explicitly justified and preregistered.

### 5.1 Item and episode independence

Cue–action items must be counterbalanced across schedule conditions so that particular cues, actions, difficulty levels, and serial positions are not systematically associated with one schedule. Item identities and assignment history must be retained.

The implementation must prevent overlapping recall prompts and must define whether the next episode begins only after the current recall response and the minimum inter-episode interval. The existing 45-second cadence is provisional until this sequence is tested end-to-end. If the 20-second post-feedback recall prompt, response window, and reset period cannot reliably fit within 45 seconds, revise the cadence before preregistration rather than compressing the recall window after data collection begins.

Learning and practice across episodes remain part of the repeated-task environment, but participants do not switch schedules. Balance item identity, difficulty, and serial position across randomized groups. Predeclare sensitivity analyses for session-position and item effects without replacing the primary intention-to-treat estimand.

## 5.2 Feedback meaning and interval contents

Feedback must explicitly present the correct cue–action mapping, whether or not the participant's initial response was correct. A binary correctness symbol alone is insufficient unless the mapping is also unambiguously available to the learner. Record the cue ID, selected action, correct action, initial-choice correctness, feedback content/version, and one-shot recall response separately.

Define the full visual and cognitive state during the post-commit feedback delay: whether the cue remains visible, whether the choice set remains visible, whether the display is blank, and whether any task, distractor, rehearsal instruction, or other event is presented. These must be identical across assigned schedules and explicitly timestamped. Do not introduce an unplanned activity into one delay condition. The literature shows that working-memory load, anticipatory activity, and action-versus-stimulus credit assignment can affect learning or feedback processing; this makes interval content a controlled design feature.

The selected primary outcome is recall of the correct cue–action association. Memory for an initially incorrect response is not a primary endpoint in this protocol.

## 6. Timing and data provenance

Record raw timestamps rather than only derived delays. At minimum, retain:

- participant, session, block, and episode identifiers;
- protocol and task version;
- item/cue/action identifiers and serial position;
- assigned schedule and assigned delay;
- cue/stimulus onset and offset timestamps;
- response-choice display onset and offset timestamps;
- response commitment timestamp and response;
- feedback command timestamp, software presentation marker(s), and feedback duration;
- physical presentation onset/offset measurements when available, with device, synchronization method, and measurement uncertainty;
- recall prompt timestamp, recall response, response timestamp, and scored accuracy;
- randomization seed/sequence identifier;
- missingness, interruption, and technical-failure indicators with reason codes.

Derived delay variables must state their start and end events explicitly. Preserve original records unchanged; corrections must be appended with provenance. Never infer a physical display event from a software marker alone.

## 7. Primary analysis

1. Analyse participants according to randomized group assignment (intention-to-treat), regardless of achieved delay.
2. Compute one prespecified recall proportion per participant across eligible episodes.
3. Estimate the difference between mean participant-level recall proportions in the high- and low-dispersion groups.
4. Use participant-level randomization inference that reproduces the actual participant allocation procedure. Do not permute episodes or treat them as independent participants.
5. Report the absolute risk difference, participant-level uncertainty interval, group denominators, missingness, and the distribution of participant-level recall proportions.
6. Report achieved delay distributions, mean separation, SD separation, feedback duration, and timing failures as manipulation/implementation checks. Achieved delay is not a substitute for randomized assignment in the primary causal analysis.

A participant bootstrap interval may be reported as a descriptive uncertainty interval. The randomization test must match the actual allocation algorithm. If the implemented randomization differs from the assumed balanced scheme, the analysis code and protocol must be updated before unblinding.

### 7.1 Missing data and exclusions

Predefine technical exclusion criteria before confirmatory collection. Do not exclude an episode because the participant answered incorrectly or because its outcome is inconvenient. Report missing recall outcomes and technical failures by assigned condition. The primary missing-outcome strategy must be specified before preregistration; complete-case analysis alone is not automatically unbiased if missingness differs by condition.

## 8. Sample size and decision criteria

No confirmatory sample size is set in this document. The historical 444-row dataset is not a source of independent participants or a valid basis for treating trials as independent. Before choosing a sample size:

- define the smallest effect of scientific interest on the absolute recall-probability scale;
- obtain a defensible baseline recall rate and participant heterogeneity from a separate feasibility pilot or suitable external evidence;
- specify episodes per participant and per condition, expected missingness, and the allocation structure;
- simulate the exact planned randomization test and analysis, including participant and episode structure;
- set the stopping rule before confirmatory data collection.

A result should not be called evidence of a practically meaningful effect solely because a p-value crosses a threshold. Interpret the estimate and uncertainty interval relative to the predeclared smallest effect of interest. A null result is informative about absence of effects of that size only if the interval is sufficiently narrow.

## 9. Alternative explanations and falsification checks

Interpretation is weakened if any of the following occur:

- achieved delay means or dispersions do not separate as planned;
- feedback duration, legibility, or technical failure rates differ by schedule;
- recall prompts overlap or are delivered at inconsistent post-feedback intervals;
- cue/action identity, serial position, block order, or difficulty is imbalanced;
- recall performance is at floor or ceiling;
- missing outcomes differ materially by assigned schedule;
- timing uncertainty is large relative to the 0.2-second low-dispersion contrast.

A positive result supports only the claim that assignment to these two schedules changed recall in this task under this timing rule. It does not establish a neural mechanism, a universal law of feedback timing, clinical benefit, or an effect on the correctness of a response already committed before assignment.

## 10. Ethics and participant protection

This document is a research-design draft, not ethics approval. No participant recruitment or data collection may begin until the appropriate institution has reviewed and approved the study, a qualified adult supervisor is responsible for the work, and all required participant consent/assent, guardian permission (where applicable), privacy, data-security, and safeguarding requirements are met. Do not collect identifiable or sensitive data unnecessarily.

## 11. Pre-registration gate: unresolved items

The following are explicit blockers, not details to improvise during confirmatory collection:

- [ ] Freeze cue/action stimulus pool, alternatives, item difficulty, and counterbalancing.
- [ ] Freeze cue exposure, response modality/deadline, feedback format, and feedback duration after feasibility testing.
- [ ] Freeze recall prompt format, response window, scoring, and missing-outcome strategy.
- [ ] Resolve the 45-second episode cadence against the full prompt/response/reset timeline.
- [ ] Specify cue/stimulus and choice-display onset/offset, response commitment, feedback and recall events; define the relevant stimulus-offset-to-feedback interval and its relation to response commitment; specify measurement hardware/software and quantify timing uncertainty.
- [ ] Freeze randomization algorithm, block structure, seed handling, and allocation constraints.
- [ ] Define smallest effect of interest, sample size, simulation assumptions, and stopping rule.
- [ ] Complete independent review of the protocol and analysis plan.
- [ ] Obtain required institutional approval and adult supervision before any human-participant activity.

## 12. Version history

- **0.1:** Formalizes the primary question, directional hypothesis, equal-participant-weighted ITT estimand, fixed 20-second post-feedback recall clock, schedule contrast, proposed episode sequence, provenance requirements, and pre-registration blockers. It deliberately does not claim that the task is fully operationalized or ready for participant data collection.
