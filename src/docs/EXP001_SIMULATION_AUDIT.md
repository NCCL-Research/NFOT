# NFOT-EXP-001: Current simulation audit

**Status:** code-review note for the current synthetic operating-characteristic simulator. This is not empirical evidence, a validated model of human memory, a confirmatory power calculation, or a sample-size recommendation.  
**Current implementation:** `src/analysis/exp001_design_comparison.py`  
**Unit tests:** `tests/test_exp001_design_comparison.py`  
**Selected design:** participant-randomized 1:1 parallel groups, with balanced episode-level delay values within the assigned regimen.

**Construct boundary:** the experimental treatment is assignment to response-commitment-to-feedback-presentation-onset schedule regimens. It is a related prospective operational test motivated by NFOT, not a direct manipulation or validation of historical WBG \(L=t_{fb}-t_0\).

## 1. What the current script implements

The current script simulates the **selected participant-randomized parallel-group design**, not the earlier three-design comparison described in prior versions of this note.

- Participants are assigned in an exactly balanced 1:1 split and remain in one schedule group.
- The low-dispersion group uses 1.9 s and 2.1 s delays, balanced within each participant.
- The high-dispersion group uses 0.5 s and 3.5 s delays, balanced within each participant.
- Each participant completes repeated binary recall episodes. The participant is the randomization and analysis unit; episodes are averaged within participant.
- A logistic-normal participant intercept represents between-participant baseline heterogeneity.
- Item difficulty is represented by an illustrative shared pool of item-logit draws, permuted for each participant.
- A linear episode-position term represents a simple practice trend.
- The assigned regimen effect is calibrated from a nominal marginal risk-difference input to a log-odds shift. Participant-level treatment-effect heterogeneity can also be included.
- The adherence parameter deterministically attenuates the assigned treatment shift.
- Episode-level missingness can be non-differential or differ by assigned group. If any recall outcome is missing, the current primary-analysis rule makes that synthetic study non-estimable; the simulator does not quietly replace it with complete-case participant means.
- The primary estimator is the high-minus-low difference in mean participant recall proportions.
- Inference uses a two-sided participant-label randomization test preserving the 1:1 group sizes and a percentile bootstrap interval that resamples participants within assigned groups.
- Repeated simulation reports rejection rate among estimable studies, Monte Carlo uncertainty, bias against the generated finite-sample contrast, bootstrap interval coverage and width, and the proportion of non-estimable studies.

The script name still contains `design_comparison`, but this current implementation does not execute a three-design comparison. The selected parallel-group design is the only design currently implemented in this simulation.

## 2. Default scenario assumptions

The `Scenario` defaults are:

| Parameter | Default |
|---|---:|
| Participants | 40 |
| Episodes per participant | 40 |
| Baseline recall probability | 0.65 |
| Nominal high-minus-low risk difference | 0.05 |
| Participant intercept SD (logit scale) | 0.70 |
| Item difficulty SD (logit scale) | 0.25 |
| Practice logit increment per episode | 0.005 |
| Episode missingness probability | 0.00 |
| Additional high-group missingness | 0.00 |
| Deterministic adherence multiplier | 1.00 |
| Monte Carlo repetitions | 2,000 |
| Randomization permutations per study | 999 |
| Participant bootstrap repetitions | 1,000 |
| Alpha | 0.05 |
| Seed | 20261210 |

These are uncalibrated scenario inputs, not estimates of actual learner performance or variability. In particular, the default risk difference, baseline recall, heterogeneity, item difficulty, practice trend, and adherence assumptions have not been calibrated from data for this task. Changing these defaults is sensitivity analysis, not discovery of a likely human effect.

The simulator's nominal risk-difference input is translated to a logit shift at the baseline probability. Heterogeneity and adherence can make the resulting marginal and finite-sample contrast differ from the nominal input; the script reports its generated finite-sample truth for bias and coverage calculations.

## 3. What the simulator does not establish

1. **No empirical outcome model is validated.** The logistic data-generating process is illustrative. It is not a validated model of associative memory, feedback learning, or NFOT.
2. **The treatment and recall clocks are not event-level timing simulations.** The operational treatment interval runs from response commitment to feedback presentation onset; the primary recall clock is 20 seconds after feedback offset. The code does not simulate display onset/offset, clock drift, scheduling jitter, or raw event timestamps. Neither interval is physically verified by this simulator.
3. **Assigned versus achieved response-commitment-to-feedback-onset timing is not fully simulated.** The code generates the assigned episode delay values, but it does not model episode-level non-adherence, measured delay error, dropped display frames, or physical display-onset/offset uncertainty. The `adherence` parameter is deterministic effect attenuation, not a measured compliance process. It cannot validate the event mapping or historical WBG.
4. **The delay values do not have separate outcome effects.** The current generator applies a regimen-level effect. It does not estimate or simulate distinct effects for 0.5, 3.5, 1.9, and 2.1 seconds.
5. **Feedback semantics and interval content are not represented.** The code does not simulate whether feedback denotes the selected action, correct action, or cue–action mapping; nor does it model cue/choice visibility, blank-screen intervals, anticipatory processing, or distractors. The protocol must specify and control these features independently.
6. **Item structure is simplified.** A shared item-difficulty pool is independently permuted for each participant. The generator does not yet implement a fixed crossed item bank, explicit cue/action counterbalancing, foil similarity, or item-specific learning histories.
7. **Practice is a simple linear trend.** There is no nonlinear learning curve, fatigue term, condition-by-time interaction, or episode-history effect.
8. **Adherence is simplified.** Deterministic attenuation does not reproduce participants missing, delaying, or receiving the wrong feedback event on particular episodes.
9. **Missingness makes the current analysis unavailable.** Because the estimator refuses any missing recall outcome, a scenario with missing episodes mainly estimates the probability that the dataset remains analysable. It does not estimate power under a missing-data remedy. A missing-outcome plan and sensitivity analyses remain required before confirmatory use.
10. **The bootstrap interval is a specific choice, not guaranteed to have nominal coverage.** Its coverage must be assessed across a broad scenario grid, especially with small group sizes and heterogeneous participant outcomes.
11. **No confirmatory sample size follows from the defaults.** Any operating-characteristic result is conditional on assumptions and the implementation tested.

## 4. Recommended computational validation sequence

Before interpreting any simulated rejection rate:

1. Verify the generator and estimator against hand-computable small examples.
2. Validate Type I error across a scenario grid with zero regimen effect.
3. Evaluate positive and negative assumed regimen effects, participant heterogeneity, item difficulty, and practice/fatigue.
4. Add episode-level timing deviation and non-adherence models that distinguish assigned delay, achieved software delay, and measured physical display timing.
5. Evaluate feedback-semantic and delay-interval-content variants only as explicit, prespecified scenarios; do not silently fold them into one effect.
6. Vary the episode-count grid (8, 10, 12, 16, and 20) and participant counts without interpreting any one scenario as a recommended sample size.
7. Examine analysis availability, Type I error, power under assumptions, bias, interval coverage and width, and Monte Carlo standard errors.
8. Freeze a missing-outcome strategy and perform sensitivity analyses rather than treating complete-data-only runs as the sole realistic case.
9. Record the code revision, full scenario configuration, random seed, and output checksum for every simulation report.

The primary recall clock must remain 20 seconds after measured feedback offset. A 22.5-second commitment-anchored clock is not an alternative branch of the selected primary protocol unless the design decision is formally revised.

## 5. Current disposition

The selected parallel-group implementation is a useful, testable synthetic-analysis foundation. It is not yet a full event-timing simulation or a calibrated model of human associative memory. Its outputs must remain labelled as synthetic operating-characteristic exercises. No human participant data are involved or authorized by this simulation.
