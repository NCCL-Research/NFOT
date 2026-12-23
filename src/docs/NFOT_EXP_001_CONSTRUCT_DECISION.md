# NFOT-EXP-001: Manipulated-interval and construct-boundary decision

**Status:** selected design decision for protocol reconciliation; not a preregistration, ethics approval, or authorization for participant data collection  
**Decision date:** 2026-12-22  
**Applies to:** NFOT-EXP-001 prospective randomized cue–action associative-recall experiment

## Decision

Retain **response commitment to feedback presentation onset** as the manipulated interval in NFOT-EXP-001. Treat the experiment as a related prospective operational test motivated by NFOT, not as a direct operationalization, manipulation, or validation of the historical Write-Back Gap (WBG).

This preserves the selected participant-randomized 1:1 parallel-group design, the two mean-matched schedule regimens, and the fixed 20-second feedback-offset-to-recall clock.

## Operational definitions

For participant \(i\), episode \(j\):

- \(t_{c,ij}\): immutable task timestamp at which the participant's response is accepted and locked (response commitment);
- \(t_{f,on,ij}\): feedback presentation onset, measured on the declared timebase;
- \(d_{ij}\): assigned target delay selected from the participant's regimen;
- \(D_{ij}=t_{f,on,ij}-t_{c,ij}\): achieved response-commitment-to-feedback-onset interval.

The task implementation must name the exact response-commitment event and feedback-onset event. Preserve response commitment, feedback command, software presentation marker, and any independently measured physical display onset as separate raw events. If physical onset is not validated, report the achieved interval as software-marker-anchored and name the marker. Do not substitute command submission for presentation onset without explicitly labelling the proxy.

Stimulus/cue offset and response-choice display offset remain separately timestamped. They are not the treatment origin. Their relationship to response commitment and feedback must be described and controlled or balanced as the task protocol requires; do not assume they coincide.

## Distinction from historical WBG

The historical WBG remains:

\[
L=t_{fb}-t_0.
\]

Its \(t_0\) and \(t_{fb}\) are the historical task-event markers defined for the relevant dataset, with provenance and event-extraction limitations documented separately. The response-commitment timestamp in EXP-001 is not assumed to equal historical \(t_0\). Do not use the names WBG and post-response feedback delay interchangeably.

EXP-001 can test whether assignment to its specified post-response feedback-delay schedules changes a downstream recall outcome. It cannot, by itself, validate the historical event extraction, establish a mechanism for WBG, or demonstrate a neural mechanism.

## Schedule and design

| Regimen | Assigned episode delays | Planned mean | Population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s and 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s and 3.5 s, equally often | 2.0 s | 1.5 s |

Participants are randomized once and remain in one regimen for the full session. The allocation helper implements fixed-size complete randomization: for an even sample of at least four participants, a seeded permutation assigns exactly half to each regimen. It does not implement stratification or permuted blocks. Within each participant, the two delay values are balanced across episodes using `generate_parallel_regimen_delay_sequence`, which requires an even episode count and produces allocation metadata only. The task runtime must conceal each upcoming value and apply it only after response commitment; the helper does not implement that runtime behavior.

The primary outcome is one-shot binary accuracy on cue–action associative recall. The primary clock is 20 seconds after feedback offset. Therefore, commitment-to-recall elapsed time varies with the assigned delay and feedback duration. The two schedules also differ in individual delay support and range, so the contrast is an effect of the complete regimens, not an isolated effect of mathematical variance.

## Primary hypothesis and estimand

The primary hypothesis is two-sided and non-directional:

- \(H_0\): the sharp randomization null that participant-level regimen assignment has no effect on any participant-episode recall outcome;
- \(H_1\): the participant-average recall outcome differs between regimen assignments, \(\Delta_{regimen}\ne0\).

The intention-to-treat estimand is:

\[
\Delta_{regimen}=E_i[\bar{Y}_i(H)]-E_i[\bar{Y}_i(L)].
\]

Participants are the randomization and primary analysis units. Episodes are repeated observations nested within participants. The primary randomization test must reproduce the fixed-size complete-randomization mechanism and be two-sided.

## Required consistency across repository materials

The operational specification, EXP-001 task specification, abstract-symbol task specification, prospective protocol, design and clock decisions, data dictionary, analysis output, README, Paper II outline and literature map, design-comparison plan, and publication programme must all:

1. name response commitment to feedback presentation onset as the manipulated interval;
2. distinguish assigned target delay from achieved delay;
3. identify whether achieved timing uses a validated physical measurement or a software marker;
4. keep cue/stimulus offset distinct from response commitment;
5. describe historical WBG separately and avoid claiming it was directly manipulated;
6. state the two-sided, non-directional primary hypothesis;
7. describe the implemented fixed-size complete-randomization allocation accurately; and
8. retain the 20-second post-feedback recall clock and its implication that commitment-to-recall time varies.

## Remaining protocol blockers

This decision does not resolve:

- the exact software event/callback that constitutes response commitment;
- implementation of task-runtime concealment and application of the pre-generated episode delay only after response commitment;
- the feedback-onset measurement implementation and its physical timing validation, if physical timing is claimed;
- the cue/stimulus and choice-display state during the delay and the relationship of their offsets to response commitment;
- the cue/action stimulus bank, episode count, response windows, feedback display duration, recall format, scoring, and item counterbalancing;
- the missing-outcome and technical-failure strategy;
- end-to-end feasibility of the provisional 45-second cadence;
- the smallest effect of scientific interest, sample size, and stopping rule;
- broader simulator validation for timing error, adherence, and schedule-specific effects; and
- independent review, appropriate ethics approval, qualified adult supervision, consent/assent, guardian permission where applicable, safeguarding, and privacy/data governance.

No participant recruitment, piloting, or data collection is authorized by this decision record.
