# NFOT-EXP-001: Randomization Design Decision

**Status:** selected primary allocation design for protocol reconciliation and computational validation; not a final protocol, preregistration, ethics approval, or authorization to collect human data  
**Date:** 2026-12-14  
**Applies to:** prospective cue–action associative-recall experiment

## Decision

Use a **participant-randomized, 1:1 parallel-group design** as the primary allocation design.

Each participant is assigned to exactly one schedule for the full session:

- **Low dispersion:** 1.9 s and 2.1 s, equally often; planned mean 2.0 s; population SD 0.1 s.
- **High dispersion:** 0.5 s and 3.5 s, equally often; planned mean 2.0 s; population SD 1.5 s.

Within the assigned group, the two delay values are balanced across that participant's episodes. The episode-level delay value is assigned only after response commitment. Feedback duration remains provisionally 500 ms in both groups.

## Construct boundary and manipulated interval

The treatment interval is **response commitment to feedback presentation onset**. Define \(t_{c,ij}\) as the immutable event at which the selected response is accepted and locked, and \(t_{f,on,ij}\) as feedback presentation onset. The assigned target is \(d_{ij}\); the achieved interval is \(D_{ij}=t_{f,on,ij}-t_{c,ij}\), measured on a declared timebase. A software marker is not a physical display measurement; use and report validated physical timing only when independently measured.

This is a related prospective operational test motivated by NFOT, not a direct manipulation of the historical Write-Back Gap \(L=t_{fb}-t_0\). The historical interval retains its own task-event definition and provenance limitations. EXP-001 cannot validate or retroactively redefine it.

This is the selected primary design, not a claim that it is statistically optimal. Its operating characteristics still require design-specific simulation and review before protocol freeze.

## Rationale

Learning is cumulative. In episode-randomized crossover designs, an episode's outcome may depend on earlier exposure to the other schedule. A simple within-participant contrast can therefore mix current schedule effects with treatment-history effects. Block crossover does not automatically remove this problem because learned associations may persist across blocks; a short pause is not evidence of washout.

Parallel assignment avoids switching schedules within a participant. The primary contrast is consequently the effect of assignment to one complete schedule regimen over the session. This is a regimen-level intention-to-treat estimand, not an isolated history-independent effect of one episode's delay.

## Primary estimand

Let \(\bar Y_i(H)\) and \(\bar Y_i(L)\) denote participant i's mean one-shot recall accuracy over the prespecified session under assignment to the high- and low-dispersion regimens.

\[
\Delta_{\mathrm{regimen}} =
E_i[\bar Y_i(H)] - E_i[\bar Y_i(L)].
\]

The estimator is the difference between the mean participant-level recall proportions in the randomized groups. A negative value favours the low-dispersion regimen.

The primary hypothesis is two-sided: \(H_1:\Delta_{\mathrm{regimen}}\ne0\). The sharp randomization null is no effect of participant-level regimen assignment on any participant-episode outcome. No directional superiority claim is prespecified.

Participants are the independent randomized and analysis units. Episodes are repeated observations nested within participants; they must not be treated as independent participants.

The estimand is the effect of assignment to these complete schedules under the fixed post-feedback recall horizon. The schedules have different support and range as well as different dispersion. The study therefore does not isolate a mathematical variance effect independent of the individual delay values or schedule range.

## Recall clock

The primary recall prompt is scheduled **20 seconds after measured feedback offset**:

\[
t_{\mathrm{recall}} = t_{\mathrm{feedback\ offset}} + 20\,\mathrm{s}.
\]

This fixes the post-feedback retention interval. Commitment-to-recall time varies with the assigned delay. The 22.5-second commitment-anchored clock is not part of the primary protocol.

## Allocation and controls

- Allocate participants using fixed-size complete randomization: for an even planned sample of at least four, apply a seeded random permutation of participant IDs and assign exactly half to each regimen. The current helper does not implement stratification or permuted blocks.
- Preserve input participant-ID order, allocation seed, generated assignment, and protocol version.
- Keep each participant in their assigned schedule for the full session.
- Balance the two delay values within each participant; the selected sequence helper requires an even episode count and uses a seeded shuffle.
- Instantiate the episode delay only after response commitment.
- Counterbalance item sets and serial position across groups.
- Keep feedback content, layout, and intended duration identical.
- Record all deviations and missing outcomes by assigned group.

## Primary analysis requirements

- Analyse by participant-level randomized assignment (intention to treat).
- Calculate each participant's recall proportion across the prespecified episodes.
- Compare mean participant-level proportions between groups, giving each participant equal weight.
- Use a two-sided participant-level randomization test that reproduces the fixed-size complete-randomization procedure, with an uncertainty interval based on participants as the sampling units.
- Report the absolute risk difference, uncertainty interval, participant-level outcome distribution, missingness, and group denominators.
- Do not use episode-level label permutations or a within-participant paired estimator as the primary analysis.

Missing-outcome handling must be specified before any confirmatory data collection. Complete-case participant means must not be presented as an unbiased ITT estimate without justified assumptions and sensitivity analyses.

## Computational validation still required

Before protocol freeze, simulate the selected parallel-group design using its actual allocation and analysis procedures. Examine null and positive/negative effects, participant heterogeneity, item difficulty, practice/fatigue, non-adherence, timing error, and missingness (including differential missingness). Report Type I error, power across plausible effects, bias, interval coverage and width, and participant requirements.

Alternative within-participant designs may be retained as design-comparison benchmarks, but they do not replace the selected primary allocation without a documented decision revision. Power values across designs must not be compared as if they target identical estimands.

## Interpretation limits

A positive result supports a claim about assignment to these two complete schedule regimens in this task. It does not establish a pure variance effect, a neural mechanism, a universal timing law, clinical benefit, or effects for a diagnostic group.

## Ethics gate

This decision authorizes computational design work only. It does not authorize recruitment, piloting with human participants, or data collection. Any future human-participant study requires appropriate institutional review, qualified adult supervision, consent/assent and guardian permission where applicable, safeguarding, and data-protection arrangements before it begins.
