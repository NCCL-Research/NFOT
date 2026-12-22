# Neural Feedback Optimization Theory (NFOT)

**Research focus:** feedback-timing distributions in closed-loop learning, tested with prospective interventions.

NFOT's next research step is a prospective experiment with a downstream associative-memory outcome. The historical bigP3BCI analysis is retained as a bounded baseline, not treated as causal evidence.

## Current scientific question

> Does assignment to one of two mean-matched response-commitment-to-feedback-onset schedule regimens change subsequent cue–action associative recall when recall is tested 20 seconds after measured feedback offset?

The selected candidate design is a **1:1 participant-randomized parallel-group comparison**:

- **Low dispersion:** 1.9 s or 2.1 s, equally often (planned mean 2.0 s; population SD 0.1 s).
- **High dispersion:** 0.5 s or 3.5 s, equally often (planned mean 2.0 s; population SD 1.5 s).

Each participant remains in one schedule for the full session. Within that schedule, the two delay values are balanced across episodes and assigned only after response commitment. Feedback duration is provisionally 500 ms in both groups. The recall prompt is scheduled 20 seconds after measured feedback offset.

**Construct boundary:** EXP-001 is a related prospective operational test motivated by NFOT. It manipulates response-commitment-to-feedback-presentation-onset timing; it does not directly manipulate or validate the historical Write-Back Gap (WBG), which retains its own historical event-marker definition. The primary hypothesis is two-sided and non-directional.

**Interpretation:** this estimates the effect of assignment to the two complete schedule regimens under a fixed post-feedback retention interval. The schedules differ in support and range as well as dispersion, so this is not an isolated causal effect of variance.

## Selected decisions and remaining work

- Allocation: participant-randomized 1:1 parallel groups (selected primary design).
- Recall clock: 20 seconds after measured feedback offset (selected primary clock).
- Primary outcome: binary one-shot cue–action associative recall.
- Primary estimand: equal-participant-weighted high-minus-low intention-to-treat difference in participant recall proportions.
- Manipulated interval: response commitment to feedback presentation onset; distinct from historical WBG.
- Primary hypothesis: two-sided, with no prespecified direction.
- Participants, not episodes, are the independent randomized units.

The current `src/analysis/prospective_analysis.py` implements the selected parallel-group intention-to-treat analysis: The helper `generate_parallel_regimen_delay_sequence` creates a reproducible balanced delay sequence within each participant's fixed regimen; it requires an even number of episodes. It produces allocation metadata only and does not implement or validate task timing or concealment. each participant must remain in one assigned condition, group allocation must be 1:1, participant recall proportions receive equal weight, and two-sided randomization inference permutes participant assignments while preserving the fixed group sizes. The allocation helper implements fixed-size complete randomization (seeded permutation, exactly half per group), not stratification or permuted blocks. It refuses incomplete recall outcomes; missing-data handling and sensitivity analyses remain unresolved. The implementation and tests are computationally checked, but the analysis still requires broader operating-characteristic validation before confirmatory use.

The protocol and task materials remain drafts. The cadence, stimulus bank, item counts, response windows, counterbalancing details, missing-data strategy, and timing-validation procedure must be frozen before any confirmatory protocol. `src/analysis/exp001_design_comparison.py` is the current synthetic operating-characteristic simulator for the selected parallel-group design; it includes participant and item heterogeneity, a simple practice trend, regimen-effect assumptions, adherence attenuation, missing-outcome availability, participant randomization inference, and participant bootstrap intervals. Its outputs remain assumption-based and do not establish empirical power or a sample-size recommendation. It does not yet simulate event-level physical timing, timing measurement error, explicit feedback-credit assignment, or the cognitive contents of the delay interval. `src/analysis/power_sensitivity.py` is a simpler, separate trial-level scenario simulator; it should not be confused with the more complete current study-level simulator.

Read:
- [Manipulated-interval / construct-boundary decision](src/docs/NFOT_EXP_001_CONSTRUCT_DECISION.md)
- [Primary allocation decision](src/docs/NFOT_EXP_001_DESIGN_DECISION.md)
- [Primary recall-clock decision](src/docs/NFOT_EXP_001_CLOCK_DECISION.md)
- [Prospective protocol draft](src/docs/PROSPECTIVE_TIMING_EXPERIMENT.md)
- [Abstract-symbol task specification](src/docs/LEARNING_TASK_SPECIFICATION.md)
- [NFOT-EXP-001 task and protocol specification](src/docs/NFOT_EXP_001_TASK_SPEC.md)

## Literature boundary

Prior work already demonstrates that feedback timing and feedback-delay variability can affect learning, and that feedback timing can interact with later memory. NFOT's proposed contribution is narrower: testing two mean-matched discrete timing schedules against subsequent associative recall under a fixed post-feedback horizon. Do not claim that NFOT is the first study of feedback-timing variability or feedback timing and subsequent memory.

Key references:

- Worthy, Markman, & Maddox (2013), [Feedback and stimulus-offset timing effects in perceptual category learning](https://doi.org/10.1016/j.bandc.2012.11.006).
- Foerde & Shohamy (2011), [Feedback timing modulates brain systems for learning in humans](https://doi.org/10.1523/JNEUROSCI.2701-11.2011).
- Höltje & Mecklinger (2018), [Electrophysiological reward signals predict episodic memory for immediate and delayed positive feedback events](https://doi.org/10.1016/j.brainres.2018.07.011).
- Höltje & Mecklinger (2020), [Feedback timing modulates interactions between feedback processing and memory encoding](https://doi.org/10.3758/s13415-019-00765-5).

## Historical data boundary

The included 444-row derived trial table has the exact stored relationship:

`L_s = 0.125 × n_flashes`

with zero residual at stored precision. WBG and flash count are perfectly coupled in that table, so their separate effects are not identifiable from those observations. The table is not raw EEG, and the algebraic relationship does not validate source event semantics. Preserve the CSV unchanged; do not reopen the historical audit without a specific new question.

## Evidence boundaries

- The 444-row file is a derived trial table, not raw EEG.
- Historical event markers are not automatically physical display-onset measurements.
- The prospective experiment has not been conducted.
- No causal effect, biological mechanism, or clinical benefit is established.
- Simulations are synthetic operating-characteristic exercises, not observations about human memory.

## Data and research integrity

Record protocol version, randomization sequence, input checksum, software versions, analysis command, missingness, exclusions, and timing-validation results. Preserve raw timestamps and raw records; keep derived variables separate. Do not commit identifiable participant data or unapproved source data.

Human-participant data collection requires qualified adult supervision and all applicable ethics review, guardian permission, consent/assent, safeguarding, and privacy arrangements before recruitment.

## Citation

See [CITATION.cff](CITATION.cff) and the [Zenodo record](https://zenodo.org/records/23140358).

## Publication programme

- **Paper I — historical measurement audit:** [working manuscript](manuscripts/PAPER_I_v0.3_PROVENANCE_IDENTIFIABILITY_AUDIT.tex) · [review report](src/docs/PAPER_I_REVIEW_2026-12-18.md). The manuscript is a derived-table provenance and identifiability audit; it is not source-reconstructed or submission-ready.
- **Paper II — prospective feedback-schedule and associative-recall study:** [protocol outline](manuscripts/PAPER_II_PROTOCOL_OUTLINE_v0.1.md) · [literature map](src/docs/PAPER_II_LITERATURE_MAP.md). This remains protocol development, not a completed experiment. The schedule comparison does not isolate variance alone because the regimens also differ in support and range.
## Paper I reproducibility

- [Reproducibility record](src/docs/PAPER_I_REPRODUCIBILITY.md) documents the committed derived-table input, analysis commands, recomputed summaries, and known provenance limits.
- [Paper I compiled PDF](https://github.com/NCCL-Research/NFOT/actions/runs/50312694984/artifacts/17233329346) is available as a GitHub Actions artifact (14-day retention); the build and PDF checksum are recorded in the reproducibility document.
- [Paper I reviewer report](src/docs/PAPER_I_REVIEW_2026-12-18.md) records major revisions and submission blockers.
- Run the repository checks from the project root with `python -m unittest discover -s tests -v`. The CI workflow uses this same command on pushes to `main`; verify the latest Actions run before treating it as passed.
- Source-level event extraction now requires `--sample-period-s` after the event-export row period has been verified from the exact converter/export metadata. Do not assume the row period is 1/256 s solely because the source EEG nominal sampling frequency is 256 Hz.
