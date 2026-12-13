# Neural Feedback Optimization Theory (NFOT)

**Research focus:** feedback-timing distributions in closed-loop learning, tested with prospective interventions.

NFOT's next research step is a prospective, randomized feedback-timing experiment with a downstream memory outcome. The historical bigP3BCI analysis is retained as a bounded baseline, not treated as causal evidence.

## Current scientific question

> Does assignment to a mean-matched feedback-delay schedule with greater trial-to-trial dispersion change subsequent cue–action associative recall when the recall prompt is presented 22.5 seconds after response commitment?

The current working schedules are:

- **Low dispersion:** 1.9 s or 2.1 s, equally often (planned mean 2.0 s; population SD 0.1 s).
- **High dispersion:** 0.5 s or 3.5 s, equally often (planned mean 2.0 s; population SD 1.5 s).

Feedback duration is provisionally 500 ms in both conditions. Delay assignment occurs after response commitment. The primary outcome is one-shot cue–action recall at a fixed commitment-to-recall interval of 22.5 seconds.

**Important:** this is a working checkpoint, not a frozen protocol. A fixed commitment-to-recall interval means the feedback-offset-to-recall interval varies with the assigned delay. The primary estimand is therefore the effect of the complete timing schedule under this clock, not an isolated effect of feedback-delay variance independent of post-feedback retention time.

## Protocol reconciliation required

The repository currently contains conflicting versions of the prospective design:

- `PROSPECTIVE_TIMING_EXPERIMENT.md` and `LEARNING_TASK_SPECIFICATION.md` still specify recall 20 seconds after feedback offset and within-participant episode randomization.
- `NFOT_EXP_001_DESIGN_DECISION.md` specifies participant-randomized parallel groups but still uses the 20-second feedback-offset clock.
- `src/analysis/prospective_analysis.py` implements within-participant blocked randomization and cannot analyse a parallel-group allocation.
- `src/analysis/exp001_design_comparison.py` simulates a parallel-group candidate but does not yet compare all candidate designs.

The leading design candidate is participant-randomized parallel groups because learning may carry over across episodes. This remains provisional pending design-appropriate computational comparison. **Do not implement the current analysis script or collect human-participant data until the protocol, allocation design, timing clock, and analysis plan are reconciled.**

Read [the 12 December literature and protocol reconciliation checkpoint](src/docs/CHECKPOINT_2026-12-12_PROTOCOL_RECONCILIATION.md) for the current evidence boundary, timing calculations, repository conflicts, and remaining decisions.

## Literature boundary

Prior work already demonstrates that feedback timing and feedback-delay variability can affect learning, and that feedback timing can interact with later memory. NFOT's proposed contribution is narrower: testing mean-matched discrete timing schedules against subsequent associative recall under a fixed commitment-to-recall horizon. Do not claim that NFOT is the first study of feedback-timing variability or feedback timing and subsequent memory.

Key references:

- Worthy, Markman, & Maddox (2013), [Feedback and stimulus-offset timing effects in perceptual category learning](https://doi.org/10.1016/j.bandc.2012.11.006).
- Foerde & Shohamy (2011), [Feedback timing modulates brain systems for learning in humans](https://doi.org/10.1523/JNEUROSCI.2701-11.2011).
- Höltje & Mecklinger (2018), [Electrophysiological reward signals predict episodic memory for immediate and delayed positive feedback events](https://doi.org/10.1016/j.brainres.2018.07.011).
- Höltje & Mecklinger (2020), [Feedback timing modulates interactions between feedback processing and memory encoding](https://doi.org/10.3758/s13415-019-00765-5).

## What the historical table can and cannot answer

The included file `src/data/bigp3bci/pooled_trials_full (1).csv` contains 444 derived observations. In the committed table, every row satisfies:

`L_s = 0.125 × n_flashes`

with zero residual at stored precision. Thus WBG and flash count are perfectly coupled in this table. Their separate effects are not identifiable from these observations, regardless of model complexity. The table is not raw EEG, and this algebraic relationship does not validate the source event semantics.

Preserve the CSV unchanged. Do not keep rerunning descriptive historical analyses unless a specific new question requires them.

## Evidence boundaries

- The 444-row file is a derived trial table, not raw EEG.
- Historical event markers are not automatically physical display-onset measurements.
- The deterministic WBG–flash-count relationship prevents separate effect estimation in this table.
- The proposed prospective experiment has not been conducted.
- No causal effect, biological mechanism, or clinical benefit is established.

## Repository map

```text
CITATION.cff
LICENSE
README.md
requirements.txt
src/
  analysis/       Historical analysis and prospective analysis code
  data/           Derived historical table and software prototype records
  demos/          Software-timing demonstration
  docs/
    CHECKPOINT_2026-12-12_PROTOCOL_RECONCILIATION.md
    DATA_DICTIONARY.md
    HYPOTHESES.md
    PROSPECTIVE_TIMING_EXPERIMENT.md
    POWER_SENSITIVITY_EXAMPLE.md
tests/
  test_prospective_analysis.py
  test_power_sensitivity.py
.github/workflows/
  tests.yml
```

## Analysis code status

The current `src/analysis/prospective_analysis.py` assumes that every participant contributes both conditions and permutes condition labels within participant-by-block units. It is not valid for the leading parallel-group design. Do not use it for confirmatory analysis until the allocation design and analysis implementation are aligned.

The parallel-group simulation in `src/analysis/exp001_design_comparison.py` is synthetic operating-characteristic work only. It is not a model of observed human memory and does not provide empirical evidence.

## Data and research integrity

Record the protocol version, randomization sequence, input checksum, software versions, analysis command, missingness, exclusions, and timing-validation results. Preserve raw timestamps and raw records; keep derived variables separate. Do not commit identifiable participant data or unapproved source data.

Human-participant data collection requires qualified adult supervision and all applicable ethics review, guardian permission, consent/assent, safeguarding, and privacy arrangements before recruitment.

## Citation

See [CITATION.cff](CITATION.cff) and the [Zenodo record](https://zenodo.org/records/23140358).
