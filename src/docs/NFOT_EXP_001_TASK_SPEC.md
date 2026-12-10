# NFOT-EXP-001: Task and Protocol Specification

**Status:** design specification in progress; not preregistered; not ethics-approved; not authorized for participant data collection  
**Branch:** `research/exp001-design-validation`  
**Protocol version:** 0.2-draft  
**Purpose:** convert the existing prospective feedback-dispersion proposal into an implementable, testable protocol while making unresolved design decisions explicit.

## 1. Research question

At a matched planned mean post-response feedback delay, does assignment to a low-dispersion versus high-dispersion feedback-delay schedule change subsequent cue–action association recall in the specified learning task?

This is a question about the causal effect of **assigned feedback-delay schedules in this task**. It is not a test of a neural mechanism, a universal law of learning, or clinical benefit.

## 2. Experimental contrast

The current candidate schedules are:

| Schedule | Assigned delays | Planned mean | Population SD | Population variance |
|---|---:|---:|---:|---:|
| Low dispersion | 1.9 s, 2.1 s, equally often | 2.0 s | 0.1 s | 0.01 s² |
| High dispersion | 0.5 s, 3.5 s, equally often | 2.0 s | 1.5 s | 2.25 s² |

Feedback content and intended display duration are to be identical across conditions. The earlier 500 ms duration is a candidate setting, not yet a validated confirmatory setting.

The assigned delay is measured from a precisely specified response-commitment event to a precisely specified feedback event. The implementation must distinguish:
- response commitment;
- feedback command submission;
- software presentation callback/marker;
- measured physical display onset, if available;
- measured physical display offset, if available.

A software callback is not physical display onset. Any physical timing claim requires an appropriate measurement and synchronization procedure, with uncertainty reported.

## 3. Proposed task sequence

Each learning episode is intended to follow this order:

1. Present one cue and a fixed set of response alternatives.
2. Record the participant's response and immutable response-commitment timestamp.
3. Only after commitment, reveal/assign the episode's feedback schedule and delay.
4. Present standardized feedback communicating the correct cue–action association, irrespective of whether the initial response was correct.
5. Present one recall prompt for that cue–action association at the predeclared interval after feedback offset.
6. Record the recall response and score it against a pre-generated answer key.

The current primary-clock proposal is **20.0 seconds after measured feedback offset**. If only software markers can be recorded, the outcome clock must be described as software-marker-anchored. Do not describe it as measured physical offset.

## 4. Primary outcome and candidate estimand

**Primary outcome:** binary correctness (0/1) on the one-shot cue–action association recall prompt.

The existing draft proposes an equal-participant-weighted mean of participant-level high-minus-low recall-proportion differences:

\[
\Delta = \frac{1}{N}\sum_{i=1}^{N}
(\bar Y_{i,H}-\bar Y_{i,L}).
\]

A negative value favours low dispersion.

**Important design qualification:** the current implementation proposal assigns conditions episode-by-episode within participants. In that setting, the estimand and randomization test must account for the actual assignment unit and possible interference between episodes. A participant's outcome on one episode may depend on earlier feedback schedules, learning, fatigue, or item exposure. The formula above is therefore a candidate summary, not a fully justified causal estimand until the sequence-level treatment and interference assumptions are specified.

Before preregistration, choose and justify one of these designs:
- **Episode-randomized within-participant design:** condition is randomized after each response commitment. Specify how prior assignments may affect later outcomes, balance sequence/order, and define the estimand over randomized treatment histories.
- **Block-randomized crossover design:** blocks receive a schedule, with counterbalanced order and an explicit washout/reset rationale. Define period and carryover handling.
- **Participant-randomized parallel design:** each participant receives one schedule. This avoids within-person treatment switching but requires a larger participant-level sample and careful baseline balance.

Do not combine the assumptions or analyses of these designs.

## 5. Task elements that must be frozen

The following are open design decisions, not implementation details to improvise during data collection:

- cue and action set, number of alternatives, and item-generation rules;
- cue exposure duration and response deadline;
- feedback wording, symbols, duration, and legibility criteria;
- recall prompt format, response deadline, and deterministic scoring rule;
- number of episodes, block size, inter-episode interval, and session duration;
- item-to-condition counterbalancing and serial-position balance;
- randomization unit, allocation algorithm, block constraints, and seed/sequence storage;
- missing-outcome handling and technical exclusion rules;
- timing event definitions, device, clock source, synchronization, and measurement uncertainty;
- stopping rule and smallest effect of scientific interest.

The pilot should assess comprehension, feasibility, floor/ceiling performance, timing accuracy, and whether recall prompts or episodes overlap. Pilot observations must not be silently pooled into a confirmatory dataset.

## 6. Timing and episode scheduling constraints

The 20-second post-feedback recall clock is the current primary-clock proposal. It deliberately means that commitment-to-recall time varies with assigned feedback delay. This is part of the chosen intervention contrast and must be stated in interpretation.

The previously suggested 22.5-second commitment-anchored clock answers a different question because the post-feedback retention interval would vary. It must not be mixed with the 20-second post-feedback-clock primary analysis.

The earlier 45-second episode cadence is provisional. Verify that the maximum delay, feedback duration, recall interval, recall response window, and reset period fit without overlap. If they do not, change the cadence before preregistration.

## 7. Randomization and analysis requirements

- Randomize participants to one schedule, using a reproducible allocation procedure with any stratification variables declared in advance.
- Keep the assigned schedule fixed for that participant. Randomize/balance the two delay values within the participant's assigned schedule, only after each response commitment.
- Preserve participant allocation, delay sequence, seeds, and all assignment metadata.
- The primary randomization test must permute participant-level schedule assignments according to the actual participant allocation procedure. Episodes must never be permuted as if they were independent participants.
- Report participant and episode denominators, missingness, achieved delay distributions, feedback duration, timing failures, and participant-level outcome distributions.
- Treat achieved delay as a manipulation/implementation check, not as a replacement for randomized assignment.
- Balance item identity and serial position across groups; account for item difficulty and period/order in prespecified sensitivity analyses.
- Predefine the primary missing-outcome strategy and technical exclusions.
- Report effect estimates and uncertainty, not only p-values.

The current `src/analysis/prospective_analysis.py` implements a within-participant/block analysis and is **not the primary analysis for this parallel-group candidate**. It must be replaced or clearly retained as a separate exploratory utility before confirmatory use.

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
