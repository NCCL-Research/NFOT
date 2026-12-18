# Paper II — prospective feedback-schedule and associative-recall study

**Working title:** Mean-Matched Feedback-Delay Schedule Regimens and Subsequent Cue–Action Associative Recall: A Prospective Experimental Protocol  
**Document status:** outline for protocol development; not a completed study, preregistration, ethics submission, or authorization for data collection.  
**Related research:** `src/docs/PAPER_II_LITERATURE_MAP.md`, `src/docs/NFOT_EXP_001_DESIGN_DECISION.md`, `src/docs/NFOT_EXP_001_CLOCK_DECISION.md`.

## 1. Proposed contribution

Paper II will describe a prospective experiment asking whether assignment to two complete, mean-matched post-response feedback-delay schedule regimens changes subsequent one-shot cue–action associative recall when the feedback-offset-to-recall interval is held constant.

The paper must position this as a narrow task- and estimand-specific question. Prior work already examines feedback delay, timing variability, stimulus-offset timing, category learning, motor learning, and feedback-related memory. Worthy et al. (2013) is particularly relevant because its findings make stimulus-offset-to-feedback timing an explicit measurement concern. The proposed design is not the first study of feedback timing or timing variability.

## 2. Research question

Does assignment to a low-dispersion versus high-dispersion post-response feedback-delay schedule regimen change subsequent one-shot cue–action associative recall when the recall prompt is scheduled 20 seconds after measured feedback offset?

## 3. Design decisions already selected

| Element | Selected decision | Status |
|---|---|---|
| Allocation | Participant-randomized 1:1 parallel groups | Selected primary design |
| Low-dispersion regimen | 1.9 s and 2.1 s, equally often | Selected schedule |
| High-dispersion regimen | 0.5 s and 3.5 s, equally often | Selected schedule |
| Planned mean | 2.0 s in both regimens | Arithmetic property |
| Feedback duration | 500 ms in both groups | Provisional |
| Delay assignment | Episode delay assigned only after response commitment | Selected requirement |
| Recall clock | 20 s after measured feedback offset | Selected primary clock |
| Primary outcome | Binary one-shot cue–action associative recall | Selected outcome |
| Primary estimand | Equal-participant-weighted high-minus-low intention-to-treat difference in participant recall proportions | Selected estimand |

## 4. Estimand and interpretation

Let \(\bar Y_i(H)\) and \(\bar Y_i(L)\) denote participant \(i\)'s mean one-shot recall accuracy under assignment to the high- and low-dispersion regimens. The target estimand is

\[
\Delta_{\mathrm{regimen}} =
E_i[\bar Y_i(H)] - E_i[\bar Y_i(L)].
\]

The estimator is the difference between the mean participant-level recall proportions in the randomized groups. Participants are the independent randomized and analysis units; episodes are repeated observations nested within participants.

This is the effect of assignment to the two complete schedule regimens under a fixed post-feedback retention interval. The schedules differ in support and range as well as dispersion. The experiment therefore does **not** isolate a pure mathematical variance effect independent of the individual delay values or schedule range.

## 5. Measurement and temporal definitions

The protocol must retain distinct timestamps for:

- cue/stimulus onset and offset;
- response-choice display onset and offset;
- response commitment;
- feedback command;
- software feedback marker;
- measured physical feedback onset and offset, if physical timing is claimed;
- recall-prompt onset; and
- recall response.

A software callback or display command must not be described as a physical display measurement. If physical timing is part of the claim, the measurement method and clock synchronization must be validated and documented.

The primary recall clock is

\[
t_{\mathrm{recall}} =
t_{\mathrm{measured\ feedback\ offset}} + 20\,\mathrm{s}.
\]

Do not substitute the rejected 22.5-second commitment-anchored clock into the primary protocol.

## 5.1 Feedback attribution and delay-interval contents

Feedback must explicitly present the correct cue–action mapping regardless of initial-choice correctness. Record the selected action, correct action, initial-choice correctness, feedback content/version, and later recall response separately. Define whether the cue or choice set remains visible during the assigned delay, whether a blank screen is shown, and whether any secondary activity occurs. Keep this state identical across schedule groups and timestamp it. Prior work on working-memory load, anticipatory processing, and action-versus-stimulus credit assignment shows why these details cannot be assumed neutral.

The primary outcome remains recall of the correct cue–action association. Error–target recall is not a co-primary outcome.

## 6. Planned analysis

The primary analysis is intention-to-treat by participant assignment:

1. Calculate each participant's recall proportion across the prespecified eligible episodes.
2. Calculate the difference between the mean participant-level proportions in the two assigned groups, giving each participant equal weight.
3. Use participant-level randomization inference that reproduces the actual 1:1 allocation procedure.
4. Report the absolute risk difference, uncertainty interval, participant-level outcome distribution, group denominators, and missingness.
5. Keep episode-level observations nested within participants; do not treat episodes as independent randomized units.

The missing-outcome strategy and sensitivity analyses are unresolved. Complete-case participant means must not be presented as an unbiased intention-to-treat estimate without justified assumptions and sensitivity analyses.

## 7. Literature positioning

The literature map is maintained separately in `src/docs/PAPER_II_LITERATURE_MAP.md`. The review must cover at least:

- feedback delay and retention;
- feedback timing variability and learning;
- feedback processing and memory encoding;
- cue–action associative learning and one-shot retrieval;
- the effect of feedback-to-test interval and temporal confounding; and
- measurement validity for software and physical feedback timestamps.

Worthy et al. (2013) is direct prior work on feedback-delay manipulation in category learning. Smith and Kimball (2010) and Butler et al. (2007) inform delayed-feedback and retention effects. Höltje and Mecklinger (2020) inform feedback-related memory encoding. Nguyen and Song (2026) provide recent motor-learning evidence involving variable visual feedback delay. Lu et al. (2021) are relevant to holding feedback-to-test interval constant. These studies differ in tasks, outcomes, timing manipulations, and estimands; none should be presented as a direct replication of the proposed design.

## 8. Required protocol-freeze work

The following remain open and must be specified from evidence and reviewed before any confirmatory protocol is frozen:

- stimulus bank, cue/action mapping, and item equivalence;
- number of episodes and the basis for selecting it;
- episode cadence, response window, and feedback content;
- counterbalancing and serial-position controls;
- allocation generation, concealment, and reproducibility;
- exact cue/stimulus and response-choice display onset/offset definitions, plus their temporal relationship to response commitment;
- exact response-commitment and feedback-offset measurement;
- physical display-timing validation, if claimed;
- missing-outcome definitions and sensitivity analyses;
- non-adherence and timing-deviation handling;
- design-specific operating-characteristic simulations, including heterogeneity, item difficulty, practice/fatigue, timing error, and differential missingness;
- data minimization, storage, access, and retention; and
- appropriate ethics review, qualified adult supervision, consent/assent, guardian permission where applicable, safeguarding, and privacy arrangements.

No participant recruitment, piloting, or data collection is authorized by this outline.

## 9. Reporting boundaries

The paper must not:

- report results before the experiment is conducted;
- invent an effect direction, empirical power, sample-size recommendation, or biological mechanism;
- claim the schedule contrast isolates variance alone;
- claim a universal timing law or clinical benefit; or
- imply that Paper I's historical 444-row derived table establishes causality.

## 10. Intended manuscript structure

1. Abstract (protocol summary only; no results)
2. Introduction and prior-work synthesis
3. Research question and estimand
4. Experimental design and schedule definitions
5. Task, stimuli, and counterbalancing
6. Timing instrumentation and validation
7. Outcomes and missing-data definitions
8. Statistical analysis plan
9. Simulation-based design validation
10. Ethics, safeguarding, privacy, and data governance
11. Discussion of scope and limitations

**Current status:** research question, primary allocation, schedule values, primary outcome, and recall clock are selected. The operational protocol, missing-data plan, design validation, and ethics review are not complete.