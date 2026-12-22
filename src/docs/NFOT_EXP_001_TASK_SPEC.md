# NFOT-EXP-001: Task and Protocol Specification

**Status:** design specification in progress; not preregistered; not ethics-approved; not authorized for participant data collection  
**Protocol version:** 0.3-draft  
**Purpose:** convert the existing prospective feedback-dispersion proposal into an implementable, testable protocol while making unresolved design decisions explicit.

## 1. Research question

At a matched planned mean post-response feedback delay, does assignment to a low-dispersion versus high-dispersion feedback-delay schedule change subsequent cue–action association recall in the specified learning task?

This is a question about the causal effect of **assigned feedback-delay schedules in this task**. It is not a test of a neural mechanism, a universal law of learning, or clinical benefit.

**Construct boundary:** the manipulated interval is response commitment to feedback presentation onset. EXP-001 is a related prospective operational test motivated by NFOT; it does not directly operationalize or validate the historical Write-Back Gap, which is defined from its own historical task-event markers. Keep the two intervals separately named in all data, analyses, and manuscripts.

## 2. Experimental contrast

The current candidate schedules are:

| Schedule | Assigned delays | Planned mean | Population SD | Population variance |
|---|---:|---:|---:|---:|
| Low dispersion | 1.9 s, 2.1 s, equally often | 2.0 s | 0.1 s | 0.01 s² |
| High dispersion | 0.5 s, 3.5 s, equally often | 2.0 s | 1.5 s | 2.25 s² |

Feedback content and intended display duration are to be identical across conditions. The earlier 500 ms duration is a candidate setting, not yet a validated confirmatory setting.

The assigned treatment interval begins at the immutable response-commitment event where the selected response is accepted and locked, and ends at feedback presentation onset. Let the assigned target be \(d_{ij}\), and the achieved interval be \(D_{ij}=t_{f,on,ij}-t_{c,ij}\). The implementation record must name the exact commitment event and feedback-onset event, and must distinguish a software presentation marker from a validated physical display-onset measurement. Retain distinct timestamps for:
- cue/stimulus onset and offset;
- response-choice display onset and offset;
- response commitment;
- feedback command submission;
- software presentation callback/marker;
- measured physical display onset, if available;
- measured physical display offset, if available.

Do not assume the relevant stimulus offset is identical to response commitment. Stimulus offset remains a separately measured event and is not the origin of the EXP-001 manipulation. Before protocol freeze, specify which displayed item/array defines stimulus offset, how it is measured, and its temporal relationship to response commitment and feedback across the schedules. This is an unresolved design requirement, not a post hoc adjustment. Worthy et al. (2013) motivates measuring this relationship; it does not change the selected response-commitment origin.

A software callback is not physical display onset. Any physical timing claim requires an appropriate measurement and synchronization procedure, with uncertainty reported.

## 3. Proposed task sequence

Each learning episode is intended to follow this order:

1. Present one cue and a fixed set of response alternatives.
2. Record the participant's response and immutable response-commitment timestamp.
3. Only after commitment, let the task software instantiate the episode's delay from the concealed, balanced sequence within the participant's already assigned regimen; do not expose the upcoming delay to the participant before commitment.
4. Present standardized feedback communicating the correct cue–action association, irrespective of whether the initial response was correct.
5. Present one recall prompt for that cue–action association at the predeclared interval after feedback offset.
6. Record the recall response and score it against a pre-generated answer key.

The current primary-clock proposal is **20.0 seconds after measured feedback offset**. If only software markers can be recorded, the outcome clock must be described as software-marker-anchored. Do not describe it as measured physical offset.

## 4. Primary outcome and candidate estimand

**Primary outcome:** binary correctness (0/1) on the one-shot cue–action association recall prompt.

**Primary hypothesis:** non-directional. The null is the sharp randomization null of no effect of regimen assignment on any participant-episode recall outcome; the alternative is that the participant-average outcome differs between regimens (\(\Delta_{\mathrm{regimen}}\ne0\)). The analysis is two-sided; neither regimen is presumed superior.

### Primary design decision

The selected primary allocation is a **participant-randomized 1:1 parallel-group design**. Each participant is allocated once to either low or high dispersion and remains in that schedule for the full session. Within the assigned schedule, the two delay values are balanced across episodes; each episode's delay is instantiated only after response commitment.

This is preferred over episode-level crossover for the first confirmatory experiment because learning accumulates across episodes. Earlier feedback can influence later recall, making a simple within-participant high-minus-low contrast difficult to interpret. A block crossover does not automatically solve persistent learning carryover.

**Primary estimand:** the participant-average intention-to-treat difference in mean recall probability between assignment to the high- and low-dispersion regimens:

\[
\Delta_{\mathrm{regimen}} =
E_i[\bar Y_i(H)] - E_i[\bar Y_i(L)].
\]

The estimator is the difference between mean participant-level recall proportions in the two randomized groups. A negative value favours low dispersion. Participants are the independent randomization units; episodes are repeated observations and must not be treated as independent participants.

This estimand is the effect of assignment to the complete schedule regimen over the session, including any learning-history consequences of consistently receiving that regimen. It is not an isolated, history-independent effect of a single episode's delay.

The trade-off is potentially lower efficiency and a larger participant requirement than a valid crossover. Computational validation must compare parallel, episode-randomized, and block-crossover designs using design-appropriate estimands and analyses before the final design is frozen.

## ### Feedback credit assignment and delay-interval contents

The feedback must communicate the **correct cue–action association**, independent of whether the participant's initial choice was correct. It must not be reduced to an ambiguous "correct/incorrect" signal. Retain separate fields for the cue, participant's selected action, correct target action, initial-choice correctness, feedback content/version, and later one-shot recall response. This makes the intended stimulus–action association distinguishable from any memory for an initially incorrect response.

The delay interval between response commitment and feedback must also be fully specified. Declare whether the cue, response options, a blank screen, or another display remains visible; whether any task, distractor, rehearsal prompt, or secondary event occurs; and the timing of every such event. Keep these conditions identical across assigned schedule groups. Do not add or remove a distractor after observing outcomes. Working-memory and anticipatory-processing studies show that activity during a feedback delay can alter learning, and recent EEG evidence indicates that beliefs about whether feedback is linked to an action or a stimulus can alter feedback processing. These are reasons to control the task semantics and interval contents, not evidence for a particular NFOT mechanism.

The primary outcome remains one-shot recall of the correct cue–action association. Recall of an initially incorrect response or an error–target association is not a co-primary outcome in the selected design. Any exploratory error-memory outcome would require a separately justified, prespecified measure and analysis before protocol freeze.

5. Task elements that must be frozen

The following are open design decisions, not implementation details to improvise during data collection:

- cue and action set, number of alternatives, and item-generation rules;
- cue exposure duration and response deadline;
- feedback wording, symbols, duration, and legibility criteria;
- recall prompt format, response deadline, and deterministic scoring rule;
- number of episodes (must be even under the selected exact within-participant delay-balance rule), block size, inter-episode interval, and session duration;
- item-to-condition counterbalancing and serial-position balance;
- participant-level fixed-size complete-randomization algorithm, within-participant delay-value balancing, and seed/sequence storage;
- missing-outcome handling and technical exclusion rules;
- timing event definitions for cue/stimulus and choice-display onset/offset, response commitment, feedback, and recall; device, clock source, synchronization, and measurement uncertainty;
- stopping rule and smallest effect of scientific interest.

The pilot should assess comprehension, feasibility, floor/ceiling performance, timing accuracy, and whether recall prompts or episodes overlap. Pilot observations must not be silently pooled into a confirmatory dataset.

## 6. Timing and episode scheduling constraints

The 20-second post-feedback recall clock is the current primary-clock proposal. It deliberately means that commitment-to-recall time varies with assigned feedback delay. This is part of the chosen intervention contrast and must be stated in interpretation.

The previously suggested 22.5-second commitment-anchored clock answers a different question because the post-feedback retention interval would vary. It must not be mixed with the 20-second post-feedback-clock primary analysis.

The earlier 45-second episode cadence is provisional. Verify that the maximum delay, feedback duration, recall interval, recall response window, and reset period fit without overlap. If they do not, change the cadence before preregistration.

## 7. Randomization and analysis requirements

- Randomize participants by fixed-size complete randomization: for an even planned sample of at least four, use a seeded random permutation of participant IDs and assign exactly half to each regimen. The current allocation helper implements no stratification or permuted blocks; any such future change requires coordinated protocol, code, and test updates.
- Keep the assigned schedule fixed for that participant. Generate a balanced, seeded per-participant delay sequence with `generate_parallel_regimen_delay_sequence`; conceal each upcoming value and apply/reveal it to the task only after response commitment.
- Preserve participant allocation, delay sequence, seeds, and all assignment metadata.
- The primary randomization test must permute participant-level schedule assignments according to the actual participant allocation procedure. Episodes must never be permuted as if they were independent participants.
- Report participant and episode denominators, missingness, achieved delay distributions, feedback duration, timing failures, and participant-level outcome distributions.
- Treat achieved delay as a manipulation/implementation check, not as a replacement for randomized assignment.
- Balance item identity and serial position across groups; account for item difficulty and period/order in prespecified sensitivity analyses.
- Predefine the primary missing-outcome strategy and technical exclusions.
- Report effect estimates and uncertainty, not only p-values.

The current `src/analysis/prospective_analysis.py` implements the selected participant-randomized parallel-group analysis. It validates one assigned condition per participant and 1:1 participant allocation, then calculates participant-level recall proportions and performs two-sided participant-level randomization inference. The participant allocation helper uses a seeded permutation and assigns exactly half of the participant IDs to each group; the primary randomization test preserves that fixed group size. The episode-delay sequence is a separate within-participant balancing operation. Neither procedure makes historical WBG the manipulated interval. It refuses incomplete recall outcomes; a missing-data strategy and sensitivity analyses remain to be specified. The code is an initial implementation, not a substitute for broader operating-characteristic validation.

## 8. Sample size

No confirmatory sample size is specified here. Do not treat the 444 historical trial rows as 444 independent participants or use them to invent a treatment effect.

Sample-size planning must use:
- a smallest effect of scientific interest on the absolute recall-probability scale;
- defensible baseline recall and participant/item heterogeneity assumptions;
- the final randomization unit and episode structure;
- plausible missingness, timing failure, and carryover scenarios;
- simulation of the exact planned analysis and randomization test.

Scenario parameters are assumptions until supported by a separate feasibility pilot or suitable external evidence. Publish sensitivity curves rather than a single falsely precise sample-size claim.

## 9. Ethics and safeguarding gate

This document is not ethics approval. No human recruitment, data collection, or testing with children may begin without appropriate institutional/school ethics review, adult research supervision, guardian consent, participant assent, safeguarding arrangements, and data-protection procedures. The protocol must minimize burden and avoid collecting unnecessary sensitive information.

## 10. Go/no-go criteria for a confirmatory protocol

Do not freeze or preregister the protocol until all of the following are true:

1. The randomization unit and allocation algorithm are unambiguous.
2. The task materials, scoring rule, and item counterbalancing are versioned.
3. The timing events and measurement limitations are explicit.
4. The episode schedule has no unintended overlap.
5. The primary estimand and randomization test match the actual assignment mechanism.
6. Null simulations show acceptable Type I error for the planned analysis.
7. Power and interval-width sensitivity analyses cover plausible assumptions.
8. Missingness, exclusions, and stopping rules are prespecified.
9. Required ethics and safeguarding approvals are obtained before any human study.

## 11. Interpretation boundary

A positive result can support only the claim that assignment to the tested feedback-delay schedules changed subsequent recall in this task under the specified timing rule. It does not establish a neural mechanism, a general effect across all timing distributions, improved BCI performance, or benefit for neurodivergent learners as a group.
