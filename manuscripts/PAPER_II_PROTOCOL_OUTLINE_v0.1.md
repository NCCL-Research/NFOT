# Paper II — prospective feedback-schedule and associative-recall study

**Working title:** Mean-Matched Feedback-Delay Schedule Regimens and Subsequent Cue–Action Associative Recall: A Prospective Experimental Protocol  
**Document status:** outline for protocol development; not a completed study, preregistration, ethics submission, or authorization for data collection.  
**Related research:** `src/docs/PAPER_II_LITERATURE_MAP.md`, `src/docs/NFOT_EXP_001_DESIGN_DECISION.md`, `src/docs/NFOT_EXP_001_CLOCK_DECISION.md`.

## 1. Proposed contribution

Paper II will describe a prospective experiment asking whether assignment to two complete, mean-matched post-response feedback-delay schedule regimens changes subsequent one-shot cue–action associative recall when the feedback-offset-to-recall interval is held constant. The manipulated interval is response commitment to feedback presentation onset. This is a related operational test motivated by NFOT, not a direct manipulation or validation of historical WBG \(L=t_{fb}-t_0\).

The paper must position this as a narrow task- and estimand-specific question. Prior work already examines feedback delay, timing variability, stimulus-offset timing, category learning, motor learning, and feedback-related memory. Worthy et al. (2013) is particularly relevant because its findings make stimulus-offset-to-feedback timing an explicit measurement concern. The proposed design is not the first study of feedback timing or timing variability.

## 2. Research question

Does assignment to a low-dispersion versus high-dispersion response-commitment-to-feedback-onset schedule regimen change subsequent one-shot cue–action associative recall when the recall prompt is scheduled 20 seconds after measured feedback offset?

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

## 3.1 Primary hypotheses

The primary hypothesis is two-sided and non-directional. The sharp randomization null states that participant-level regimen assignment has no effect on any participant-episode recall outcome. The alternative is that the participant-average outcome differs between regimens (\(\Delta_{\mathrm{regimen}}\ne0\)). The sign of the estimate will describe which regimen has the higher observed recall proportion; neither direction is prespecified.

## 4. Estimand and interpretation

Let \(\bar Y_i(H)\) and \(\bar Y_i(L)\) denote participant \(i\)'s mean one-shot recall accuracy under assignment to the high- and low-dispersion regimens. The target estimand is

\[
\Delta_{\mathrm{regimen}} =
E_i[\bar Y_i(H)] - E_i[\bar Y_i(L)].
\]

The estimator is the difference between the mean participant-level recall proportions in the randomized groups. Participants are the independent randomized and analysis units; episodes are repeated observations nested within participants.

This is the effect of assignment to the two complete schedule regimens under a fixed post-feedback retention interval. Because the recall prompt is fixed 20 seconds after measured feedback offset, response-commitment-to-recall elapsed time varies with the assigned delay; this is not a fixed interval from initial cue exposure or response commitment. The schedules differ in support and range as well as dispersion. The experiment therefore does **not** isolate a pure mathematical variance effect independent of the individual delay values or schedule range.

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

The fixed 20-second interval does not, by itself, specify what happens between feedback offset and recall-prompt onset. The protocol must declare whether the screen is blank, whether the cue/action mapping remains visible, whether any distractor or rehearsal instruction is presented, and whether a subsequent learning episode can begin before recall. This state and event sequence must be identical or otherwise controlled by design across schedule groups. Recall prompts must not overlap. The earlier 45-second episode cadence remains provisional: verify that feedback delay, feedback display duration, the 20-second retention interval, recall-response window, and reset/inter-episode interval fit end-to-end; do not compress the recall window after data collection begins.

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

## 7. Literature positioning and novelty boundary

The expanded, working evidence map is maintained in `src/docs/PAPER_II_LITERATURE_MAP.md`. It is not yet a completed systematic review, and the proposed contribution must remain provisional until primary full texts and forward/backward citations have been screened.

The relevant evidence is heterogeneous rather than uniformly favourable to delayed feedback. Worthy et al. (2013; DOI 10.1016/j.bandc.2012.11.006) directly studied feedback-delay variability and stimulus-offset timing in category learning: Experiment 2 compared SD 75 ms versus 150 ms around a 500 ms mean (40 participants), and Experiment 3 manipulated response-to-offset and offset-to-feedback timing (75 participants). Experiment 3's initial accuracy contrast was attenuated after excluding random responders, and the authors noted that delayed stimulus offset could itself distract participants. Neither timing variability nor the importance of stimulus offset is a new general proposition. Smith and Kimball (2010; DOI 10.1037/a0017407), Butler et al. (2007; DOI 10.1037/1076-898X.13.4.273), and Carpenter and Vul (2011; DOI 10.3758/s13421-011-0092-1) show that delayed feedback can sometimes improve later retention, while other paradigms find immediate feedback advantages or null effects. Höltje and Mecklinger (2018, 2020) report outcome- and task-dependent relationships between feedback timing and later memory. Kandemir et al. (2026; DOI 10.1007/s10648-026-10117-8) found no significant average immediate-versus-delayed effect in a meta-analysis of computer-assisted learning studies, with substantial between-study heterogeneity. This argues against assuming a general benefit or direction of effect.

There is also adjacent prior work on the selected retrieval outcome. Folger and Hausman (2025), in Cognitive Science Society proceedings, separately examined cue–target and error–target recall under immediate versus five-minute-delayed corrective feedback and reported different effects for these two memory objects. Albrecht, Ghio and Bellebaum (2026; DOI 10.1111/ejn.70451) studied 43 analyzed participants with within-participant 1-second and 7-second feedback conditions, with and without tones during the delayed interval; instruction directed participants to attribute feedback to an action or a selected stimulus. Their learning accuracy did not show a general timing main effect, while some test-accuracy and ERP patterns depended on instruction, block and individual attribution. These studies mean that the proposed cue–action recall outcome and feedback semantics cannot themselves be claimed as wholly unprecedented. The protocol must make the intended cue–action mapping explicit and distinguish correct-association recall from memory for an initially incorrect response.

The narrow question under investigation is the effect of assignment to these two specified, mean-matched, participant-level parallel schedule regimens on one-shot cue–action recall under a fixed 20-second post-feedback retention interval. This is a task- and estimand-specific combination, not proof of novelty and not an isolated causal effect of variance: the schedules also differ in support and range. The relevant potential contribution is the randomized comparison of these complete schedules, with delay values assigned after response commitment and recall anchored to measured feedback offset. It must be compared against prior art before making any novelty claim.

The full review must also examine feedback-delay interval contents and working-memory load (e.g., Lieberman et al., 2008; DOI 10.1080/17470210701557506), anticipatory processing during blank delays (Carpenter & Vul, 2011), feedback content/elaboration (van der Kleij et al., 2015; DOI 10.3102/0034654314564881), and stimulus-offset-to-feedback timing. Tasks, timing definitions, populations, delay scales, and outcomes must not be treated as interchangeable.

## 8. Required protocol-freeze work

The following remain open and must be specified from evidence and reviewed before any confirmatory protocol is frozen:

- stimulus bank, cue/action mapping, and item equivalence;
- number of episodes and the basis for selecting it (the current exact within-participant delay-balance rule requires an even episode count);
- episode cadence, response window, and feedback content;
- counterbalancing and serial-position controls;
- fixed-size complete participant randomization, concealment, and reproducibility (the current helper assigns exactly half to each group using a seeded permutation; it does not implement stratification or permuted blocks);
- exact cue/stimulus and response-choice display onset/offset definitions, plus their temporal relationship to response commitment and feedback; keep these distinct from the response-commitment treatment origin;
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