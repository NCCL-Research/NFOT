# Analysis guide

This directory contains exploratory analysis and validation utilities for NFOT. The included bigP3BCI CSV is a derived trial table; it is not a raw EEG recording or a source export.

## Current inputs

The committed historical table is:

`src/data/bigp3bci/pooled_trials_full (1).csv`

Its columns include `file`, `trial`, `t0_s`, `tfb_s`, `L_s`, `Y`, `n_flashes`, and participant/session identifiers.

## Scripts

- `two_clock_schedule.py` — descriptive summaries of the derived table; checks that `L_s = tfb_s - t0_s`.
- `identifiability_audit.py` — checks whether WBG and flash count can be separately estimated from this derived table.
- `statistical_audit.py` — exploratory within-/between-participant and held-out-participant analyses.
- `cross_paradigm.py` — compares grouped patterns across task paradigms; inspect its assumptions before use.
- `audit_v5.py` — generic integrity checks for a supplied table; column names do not validate event meaning.
- `nfot_dataset_audit.py` — structural screening of candidate data files, not scientific validation.
- `ptsp_power.py` — simulation-based planning utility; outputs depend on its assumed data-generating model.
- `extract.py` and `pool.py` — legacy source-export extraction workflow. **Do not use for scientific reconstruction yet:** the extraction code currently converts row indices into time values without a verified sample-rate/timebase argument, and the pooling wrapper does not match the current extractor interface/output schema. These must be repaired against an authoritative source export before use.
- `analyze.py` — generic pipeline for a different input schema (`participant_id`, `recording_id`, `L`, `Y`, `trial`); it does not directly accept the committed historical table without a documented schema conversion.

## Reproducibility status

The scripts analyze supplied tables. They do not recreate the historical dataset from EDF, establish the physical meaning of event markers, or independently reproduce every previously reported inferential result.

Before interpreting any output, verify:

1. Dataset version and source-file provenance.
2. Timebase, sample rate, units, and event-edge definitions.
3. Trial-to-feedback correspondence and target reconstruction.
4. Inclusion/exclusion criteria and missingness.
5. Model specification, participant grouping, and uncertainty estimates.

Keep raw/source files unchanged and write derived outputs to a separate, clearly named directory. Report the exact command, software versions, input checksum, and script revision.

## Important interpretation limits

- A software event marker is not automatically physical display onset.
- A derived `L_s` value is not automatically a post-response waiting time.
- If `L_s` is deterministically linked to flash count, their separate effects are not identifiable in that dataset.
- An association with correctness does not show that delaying feedback caused the correctness of the already completed response.
- Prospective feedback-timing effects require a randomized intervention and a downstream outcome measured after feedback.
