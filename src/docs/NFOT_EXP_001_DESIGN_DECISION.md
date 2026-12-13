# NFOT-EXP-001: Randomization Design Decision

**Status:** provisional design decision for computational evaluation; not a final preregistration  
**Date:** 2026-12-10  
**Decision owner:** Folarera Kassim                                                                                            
**Applies to:** prospective cue–action recall experiment

## Decision

Use a **participant-randomized parallel-group design as the primary candidate** for computational validation. Do not proceed on the assumption that episode-level crossover randomization is primary.

Participants are allocated 1:1 to either the low-dispersion or high-dispersion schedule. Each participant remains in that schedule for the full session. Within the assigned schedule, the two delay values are balanced across that participant's episodes, and the delay for an episode is assigned only after response commitment.

| Group | Delay values | Planned mean | Planned population SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s and 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s and 3.5 s, equally often | 2.0 s | 1.5 s |

## Rationale

The experiment asks whether a feedback-delay distribution changes subsequent memory. Learning is cumulative: an episode's outcome can depend on feedback from earlier episodes. In an episode-randomized crossover, the current condition is interleaved with prior conditions, and a simple within-participant high-minus-low contrast can mix immediate schedule effects with treatment-history effects. A block crossover does not solve this automatically; learned associations may persist across blocks, and a short pause is not evidence of a washout.

Parallel assignment avoids switching the schedule within a participant. It therefore avoids the most direct source of cross-condition carryover and gives the primary contrast a clear interpretation: the effect of assignment to one complete schedule regimen over the session.

This choice is conservative, not guaranteed optimal. It may require more independently randomized participants and may be less statistically efficient than a correctly analysed crossover. That trade-off must be quantified rather than hand-waved.

## Primary estimand

Let \(\bar Y_i(H)\) and \(\bar Y_i(L)\) denote participant i's mean episode-level recall accuracy under assignment to the high- and low-dispersion regimens, respectively, over the prespecified session task.

The target is the participant-average intention-to-treat effect:

\[
\Delta_{\mathrm{regimen}} =
E_i[\bar Y_i(H)] - E_i[\bar Y_i(L)].
\]

The estimator is the difference between the mean participant-level recall proportions in the randomized groups. A negative value favours the low-dispersion regimen.

Participants are the independent randomized units. Episodes are repeated measurements nested within participants; they must not be treated as independent participants. This estimand is the effect of the whole schedule regimen, including any learning-history consequences of consistently receiving that regimen. It is not an isolated, history-independent effect of one episode's delay.

## Allocation and masking

- Allocate participants 1:1 using a reproducible random procedure.
- If stratification is used, declare the variables and block sizes before allocation; do not create post hoc strata.
- Preserve the allocation seed, allocation sequence, and protocol version.
- The assigned schedule remains fixed for the participant.
- Within each participant, balance the two delay values in the assigned schedule across episodes.
- Reveal/instantiate the episode's delay only after the response-commitment event.
- Keep cue/action identity, item difficulty, and serial position balanced across groups.
- Keep feedback content, intended duration, and recall clock identical across groups.

## Primary analysis

- Analyse by participant-level randomized assignment (intention-to-treat).
- Calculate each participant's recall proportion across the prespecified eligible episodes.
- Compare participant-level proportions between randomized groups.
- Use participant-level randomization inference that reproduces the actual allocation procedure, or a prespecified regression with participant as the analysis unit and only pre-treatment covariates.
- Report the absolute risk difference, uncertainty interval, participant-level outcome distribution, missingness, and group denominators.
- Do not use episode-level label permutations or the current within-participant paired estimator as the primary analysis for this design.

Item and period effects should be balanced by design. Prespecified sensitivity analyses may adjust for item composition or session position, but they must not replace the primary analysis based on whichever result looks more favourable.

## Required design comparison before final selection

Computational validation must compare at least:

1. participant-randomized parallel groups;
2. episode-randomized within-participant assignment;
3. block-randomized crossover with counterbalanced order.

For each design, implement its actual allocation algorithm and a design-appropriate estimator/test. Simulate:
- no direct schedule effect;
- plausible direct effects in both directions;
- participant baseline heterogeneity;
- item difficulty and practice/fatigue trends;
- carryover/history effects;
- timing non-adherence and measurement error;
- missing outcomes, including condition-dependent missingness stress tests.

Report Type I error under each design's stated null, power across a range of effects, bias, interval coverage/width, and participant requirements. Because the designs target different causal contrasts (episode-proximal effect versus whole-regimen effect), do not compare their power numbers as if they estimate an identical estimand. State each estimand explicitly.

The parallel-group candidate should remain primary unless simulation shows unacceptable operating characteristics or a crossover alternative demonstrates valid inference under plausible carryover assumptions and a meaningful efficiency advantage.

## Timing and interpretation

The primary recall clock remains 20 seconds after feedback offset. It deliberately fixes the post-feedback interval, so commitment-to-recall duration varies with the assigned delay. Do not mix this with the alternative 22.5-second commitment-anchored clock.

A positive result supports a claim about assignment to these two schedule regimens in this task. It does not establish a neural mechanism, a universal timing law, clinical benefit, or effects for a diagnostic group.

## Ethics gate

This is a design decision for computational work only. It does not authorize participant recruitment or data collection. Any human-participant study requires appropriate institutional review, qualified adult supervision, consent/assent and guardian permission where applicable, safeguarding, and data-protection arrangements before it begins.
