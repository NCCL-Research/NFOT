# Neural Feedback Optimization Theory (NFOT)

**Research focus:** feedback-timing distributions in closed-loop learning, tested with prospective interventions.

NFOT's current prospective experiment, EXP-001, tests the effect of assignment to two mean-matched response-commitment-to-feedback-onset schedule regimens on subsequent associative recall. The next research direction is IND-001, a separate computational programme investigating individual differences in the delay–recall relationship. EXP-001 remains unchanged.

## Current EXP-001 question

> Does assignment to one of two mean-matched response-commitment-to-feedback-onset schedule regimens change subsequent cue–action associative recall when recall is tested 20 seconds after measured feedback offset?

The selected candidate design is a **1:1 participant-randomized parallel-group comparison**:

- **Low dispersion:** 1.9 s or 2.1 s, equally often (planned mean 2.0 s; population SD 0.1 s).
- **High dispersion:** 0.5 s or 3.5 s, equally often (planned mean 2.0 s; population SD 1.5 s).

Each participant remains in one schedule for the full session. Within that schedule, the two delay values are balanced across episodes and assigned only after response commitment. Feedback duration is provisionally 500 ms in both groups. The recall prompt is scheduled 20 seconds after measured feedback offset.

**Construct boundary:** EXP-001 is a related prospective operational test motivated by NFOT. It manipulates response-commitment-to-feedback-presentation-onset timing; it does not directly manipulate or validate the historical Write-Back Gap (WBG), which retains its own historical event-marker definition. The primary hypothesis is two-sided and non-directional.

**Interpretation:** this estimates the effect of assignment to the two complete schedule regimens under a fixed post-feedback retention interval. The schedules differ in support and range as well as dispersion, so this is not an isolated causal effect of variance.

## Next direction: NFOT-IND-001

IND-001 is a separate research question:

> Do individuals differ reliably in the relationship between assigned response-commitment-to-feedback-onset delay and subsequent one-shot cue–action associative recall?

The candidate design is within-participant and item-randomized, using multiple delay levels across distinct items. Its primary target is between-person variance in timing-sensitivity slopes, separated from baseline recall ability and item difficulty. Independent item-set halves are included to evaluate whether individual slope estimates are reproducible.

The first implementation is a **synthetic design-recovery simulator**, not a human task or a claim that individual differences exist. It tests null and heterogeneous-slope scenarios, nonlinear response patterns, order effects, timing measurement error, missing outcomes, and split-half reliability. Its per-person linear-probability slope is only a transparent diagnostic; a calibrated hierarchical model is required before confirmatory inference or sample-size decisions.

Read:
- [IND-001 research question and estimands](src/docs/NFOT_IND_001_RESEARCH_QUESTION.md)
- [IND-001 computational design-recovery plan](src/docs/NFOT_IND_001_COMPUTATIONAL_PLAN.md)
- [IND-001 simulator](src/analysis/ind001_individual_differences_simulation.py)

## EXP-001 selected decisions and remaining work

- Allocation: participant-randomized 1:1 parallel groups (selected primary design).
- Recall clock: 20 seconds after measured feedback offset (selected primary clock).
- Primary outcome: binary one-shot cue–action associative recall.
- Primary estimand: equal-participant-weighted high-minus-low intention-to-treat difference in participant recall proportions.
- Manipulated interval: response commitment to feedback presentation onset; distinct from historical WBG.
- Primary hypothesis: two-sided, with no prespecified direction.
- Participants, not episodes, are the independent randomized units.

The current `src/analysis/prospective_analysis.py` implements the selected parallel-group intention-to-treat analysis. The helper `generate_parallel_regimen_delay_sequence` creates a reproducible balanced delay sequence within each participant's fixed regimen; it requires an even number of episodes. It produces allocation metadata only and does not implement or validate task timing or concealment. Each participant must remain in one assigned condition, group allocation must be 1:1, participant recall proportions receive equal weight, and two-sided randomization inference permutes participant assignments while preserving the fixed group sizes. The allocation helper implements fixed-size complete randomization (seeded permutation, exactly half per group), not stratification or permuted blocks. It refuses incomplete recall outcomes; missing-data handling and sensitivity analyses remain unresolved. The implementation and tests are computationally checked, but the analysis still requires broader operating-characteristic validation before confirmatory use.

The protocol and task materials remain drafts. The cadence, stimulus bank, item counts, response windows, counterbalancing details, missing-data strategy, and timing-validation procedure must be frozen before any confirmatory protocol. `src/analysis/exp001_design_comparison.py` is the current synthetic operating-characteristic simulator for the selected parallel-group design; it includes participant and item heterogeneity, a simple practice trend, regimen-effect assumptions, adherence attenuation, missing-outcome availability, participant randomization inference, and participant bootstrap intervals. Its outputs remain assumption-based and do not establish empirical power or a sample-size recommendation. It does not yet simulate event-level physical timing, timing measurement error, explicit feedback-credit assignment, or the cognitive contents of the delay interval. `src/analysis/power_sensitivity.py` is a simpler, separate trial-level scenario simulator; it should not be confused with the more complete current study-level simulator.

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
- EXP-001 has not been conducted; IND-001 is computational design development only.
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

## Reproducibility

Run the repository checks from the project root:

```bash
python -m unittest discover -s tests -v
```

The CI workflow runs this command on pushes to `main`; verify the latest Actions run before treating it as passed.
