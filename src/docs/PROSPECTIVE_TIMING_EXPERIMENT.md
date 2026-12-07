# NFOT prospective experiment: randomized feedback-delay dispersion

**Status:** protocol proposal; not a completed or approved human-subjects study.  
**Version:** 1.2  
**Primary question:** At the same planned mean feedback delay, does greater trial-to-trial variability in post-response feedback timing change subsequent cue–action recall?

## Why this experiment

The historical derived table contains 444 rows, and every row satisfies:

`L_s = 0.125 × n_flashes`

with zero residual at the stored precision. In that table, WBG and flash count are perfectly coupled. It therefore cannot estimate their separate contributions. The prospective intervention changes feedback timing *after* the response has been committed, independently of the number of flashes. The primary outcome is measured after feedback, not the correctness of the response that preceded it.

## Design

Randomized, within-participant comparison of two feedback-delay distributions. Keep feedback content, feedback duration, task difficulty, and planned mean delay identical across conditions.

| Condition | Assigned post-commit delay values | Planned mean | Planned SD |
|---|---:|---:|---:|
| Low dispersion | 1.9 s or 2.1 s, equally often | 2.0 s | 0.1 s |
| High dispersion | 0.5 s or 3.5 s, equally often | 2.0 s | 1.5 s |

- Randomization unit: one completed response/episode.
- Randomize condition within participant and block, with equal numbers of low- and high-dispersion episodes per block.
- Within each condition, balance the two delay values.
- Assign the delay only after the participant has committed the response. Do not allow the assignment to change the response or its correctness.
- Feedback display duration: 500 ms in both conditions.
- Primary recall test: one-shot cue–action recall 20 seconds after measured feedback offset.
- Target episode cadence: 45 seconds, leaving a fixed schedule between episodes and avoiding overlap with the longest planned delay and recall interval.

The timing schedule is a proposed manipulation, not a claim about an established optimal biological interval.

## Primary estimand

The intention-to-treat effect of assignment to high versus low feedback-delay dispersion on the probability of correct one-shot cue–action recall, with equal weight given to each participant.

`effect = mean_participant(recall_high_dispersion - recall_low_dispersion)`

This estimand concerns the *dispersion schedule* at a matched planned mean delay. It is not the effect of a single additional second of delay, and it does not identify a neural mechanism.

### Clock definition

The primary test occurs 20 seconds after feedback offset. This fixes the post-feedback retention interval. Consequently, commitment-to-test elapsed time varies with the assigned delay. The primary estimand therefore includes the effect of the full schedule under a fixed post-feedback horizon.

A fixed commitment-to-test horizon (for example, 22.5 seconds) would answer a different question because it makes the post-feedback retention interval vary. Do not combine the two clocks in one primary analysis. If the fixed-commitment clock is later studied, register it as a separate experiment or explicitly secondary estimand before data collection.

## Timing and measurement requirements

Record separate timestamps for:
1. response commitment;
2. randomized feedback command;
3. software feedback marker;
4. physical feedback onset and offset, if the study makes claims about physical presentation;
5. recall prompt onset and response.

A software marker is not a physical display measurement. If physical onset/offset is part of the estimand, validate it with a display-synchronised measurement such as a photodiode. Store raw timestamps and the conversion from device clocks to the analysis timebase. Do not infer physical timing from a GUI callback alone.

## Outcomes and analysis

**Primary outcome:** binary accuracy of the one-shot cue–action recall test at the prespecified post-feedback interval.

**Primary analysis:** intention-to-treat comparison by randomized condition. Use the implementation in `src/analysis/prospective_analysis.py`:

- equal-participant-weighted high-minus-low recall difference;
- participant bootstrap interval;
- randomization test that permutes condition labels within the original participant-by-block randomization units;
- achieved-delay summaries as manipulation checks, not as a replacement for assigned condition.

Do not use the correctness of the already-committed response as the primary outcome: feedback delay occurs after that response and cannot cause its correctness. Do not adjust the primary estimate for achieved delay as though it were randomized.

**Manipulation checks:** compare achieved mean delay and achieved delay SD across conditions; confirm the planned means remain close and that the dispersion separation was delivered. Report missed/late feedback, missing recall responses, and timing-validation failures by assigned condition.

**Predeclared exclusions:** only technical failures defined before unblinding (for example, absent commitment marker, absent recall response due to documented software failure, or invalid timing record). Report all exclusions by condition. Do not exclude participants or trials based on outcome values.

## Task and stimulus controls to freeze before piloting

The current protocol defines the timing contrast and primary outcome, but the learning task itself still needs a versioned operational specification before confirmatory collection. Do not treat the following checklist as already implemented:

- Define the cue–action stimulus pool, number of response alternatives, response modality, cue exposure duration, response deadline, and feedback display content.
- Use the same feedback information and visual layout in both timing conditions; only the assigned post-commit delay distribution should differ.
- Counterbalance cue–action item sets across conditions and participants. Avoid presenting the same learned pair repeatedly to one participant unless repetition is an explicit, balanced factor.
- Balance item difficulty and serial position across conditions. Record `stimulus_id`, `item_set_id`, and `serial_position` in the raw trial log.
- Keep the interval between feedback offset and recall free of additional learning feedback. If a neutral interval is used, keep it identical across conditions.
- Fix the recall response window and scoring rules before data collection. Do not give condition-dependent correctness feedback during the primary recall test.
- Pilot for floor/ceiling performance, item difficulty imbalance, fatigue, and carryover across episodes.

These controls matter because a timing-condition difference could otherwise reflect item difficulty, practice, fatigue, or interference rather than the timing schedule.

## Required trial-level data

The primary analysis script expects these columns:

- `participant_id`
- `block_id`
- `episode_id` (unique within participant)
- `assigned_condition` (`low_spread` or `high_spread`)
- `assigned_delay_s` (the randomized delay value assigned after response commitment; low: 1.9 or 2.1, high: 0.5 or 3.5)
- `feedback_delay_s` (achieved delay, measured on the declared timebase; never substitute this for assigned delay in the intention-to-treat analysis)
- `feedback_duration_s`
- `recall_correct` (0/1)

The analysis loader checks that assigned values belong to the schedule for their randomized condition and that the two assigned delay values are balanced within each participant-by-block-by-condition cell. It reports assigned and achieved delay summaries separately, including absolute assignment error. These checks establish schedule bookkeeping, not physical timing validity. For a full audit trail, also retain all raw event timestamps, physical timing measurements if collected, recall response, stimulus and item-set identifiers, serial position, protocol version, randomization seed/sequence identifier, and reason codes for missingness or exclusions. Never overwrite raw records with derived values.

## Sample size and stopping

Do not choose a sample size from the historical 444 trials as if those trials were independent experimental units.

A scenario-based sensitivity simulator is provided at `src/analysis/power_sensitivity.py`. It simulates a paired within-participant design with:
- participant-specific baseline recall probabilities (logistic-normal random intercept);
- optional participant-specific treatment-effect heterogeneity (random treatment slope on the log-odds scale);
- a specified absolute high-minus-low recall difference, calibrated to the assumed participant distribution;
- a specified number of trials per condition;
- a two-sided paired t test on participant-level recall-rate differences.

Example:

```bash
python src/analysis/power_sensitivity.py --simulations 5000 --output nfot_power_scenarios.csv
```

The default grid is deliberately a sensitivity grid, not a recommended design. It varies participant count, baseline recall, target absolute risk difference, and random-effect assumptions. Every input is an assumption until supported by a separate feasibility pilot or defensible external evidence. The simulator's paired t-test approximation should be compared with the exact planned randomization procedure in a more complete design simulation before confirmatory registration. Inspect Monte Carlo standard errors; increase simulations where precision is inadequate.

Before selecting a sample size:
1. Define the smallest effect of practical/scientific interest without looking at confirmatory outcomes.
2. Estimate baseline recall, participant-level variability, and treatment-effect heterogeneity from a separate pilot or relevant external data.
3. Choose the number of trials per condition based on task burden, learning/carryover, and precision—not merely to maximize nominal power.
4. Evaluate power and interval width across plausible parameter ranges, including ceiling/floor and missingness scenarios.
5. Freeze target sample, block size, missing-data handling, and stopping rule before confirmatory collection.

A small feasibility pilot should test timing, task comprehension, missingness, and ceiling/floor effects; it should not be presented as confirmatory evidence.

## Ethics and participant protection

This protocol is a proposal, not ethics approval. Before recruiting or collecting data, obtain the required institutional/guardian approvals and informed consent/assent for the participants' ages and setting. Minimize collected identifiers, protect recordings and response data, and provide a clear withdrawal process. Do not run a human-participant study without the appropriate review and supervision.

## Falsifiable interpretations

- **Support for a dispersion effect:** the randomized high-minus-low recall contrast is meaningfully different from zero, with the timing manipulation delivered and no major differential technical failure.
- **No detectable effect:** the interval is sufficiently narrow to rule out the prespecified effect of interest; otherwise the result is inconclusive rather than evidence of no effect.
- **Failed manipulation:** achieved means or dispersions do not separate as planned; the experiment does not test the intended contrast.
- **Alternative explanation:** differential missingness, recall timing errors, ceiling/floor performance, or condition-specific task disruption could explain an apparent contrast and must be reported.

A positive result would support an effect of this randomized timing schedule on this downstream recall task. It would not by itself validate NFOT as a general theory, establish a neural mechanism, or demonstrate clinical benefit.
