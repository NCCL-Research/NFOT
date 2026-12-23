# Study M public-data reconstruction plan for NFOT

**Status:** source identified; reconstruction not yet performed.
**Purpose:** determine whether the historical NFOT Study M analysis can be independently rebuilt from the public source rather than relying on the repository's derived trial table.

## 1. Primary source

Mainsah et al. (2025), *bigP3BCI: An Open, Diverse and Machine Learning Ready P300-based Brain-Computer Interface Dataset*, version 1.0.0, PhysioNet, DOI 10.13026/0byy-ry86.

- Dataset license: Creative Commons Attribution 4.0.
- Study M: 21 participants, one session, 9×8 speller, CD and adaptive-diffuse (ADdiff) paradigms.
- The full release is large (44.6 GB uncompressed); do not mirror or commit raw recordings to this repository.
- The dataset includes EDF+ records with EEG, stimulus/event markers, BCI outputs, feedback markers, and in some files demographic/clinical/eye-tracking fields.

Use the fixed version 1.0.0 source and cite the dataset publication. Do not silently switch to the latest version.

## 2. Event fields relevant to NFOT

The published data dictionary defines:

- `StimulusBegin`: Phase 2 stimulus state, 0 off / 1 on.
- `StimulusType`: 0 non-target / 1 target when the stimulus is on.
- `CurrentTarget`: target-character index.
- `SelectedTarget`: predicted target-character index.
- `DisplayResult`: Phase 3 feedback presentation state, 0 not presented / 1 presented.
- `FakeFeedback`: index of a presented character overriding the predicted target during a character trial.

These definitions establish event/state meanings, but they do not by themselves prove that an event marker equals the physical moment a pixel became visible or that a state transition is the system's internal decision-commit time.

## 3. Reconstruction targets

Rebuild the Study M analysis from source EDF+ files, preserving the distinction between:

1. Source sample/timebase and EDF+ annotation/event timing.
2. Stimulus onset and feedback onset.
3. Software/event-marker timing and physical display timing.
4. Target identity, decoder-selected identity, and displayed/fake feedback.
5. Assigned condition and achieved event timing.

The first safe reconstruction target is the descriptive interval:

`L = t(DisplayResult\uparrow) - t(StimulusBegin\uparrow)`

only where both rising edges can be paired unambiguously within the same trial and recording. Label this as event-marker WBG, not physical display timing.

Do not compute `D = tfb - td` unless a source-validated decision-commit event is identified. Do not substitute a convenient `SelectedTarget` state transition for decision commitment without documentary and event-level validation.

## 4. Required audit trail

For every source file:

- Record PhysioNet version, exact relative path, file size and SHA-256.
- Record participant/session code as a pseudonymous source key only; never export demographic or clinical header fields.
- Record converter/parser name and version, settings, timebase and sample period.
- Preserve raw event labels, source record/sample indices, timestamps and state values.
- Pair event edges using a documented state machine; flag duplicate, missing, overlapping, non-monotonic and ambiguous transitions.
- Produce a file-level inclusion/exclusion manifest with reasons.
- Retain source-to-derived row lineage.
- Run the extractor twice and compare hashes of deterministic outputs.
- Keep raw EDF+ files outside Git; commit only code, metadata manifests that contain no sensitive attributes, and aggregate outputs.

## 5. Outcomes and estimands

The original same-trial correctness field must not be interpreted as an outcome caused by feedback delivered after the decision. For prospective prediction, define a future-trial outcome and its horizon before modelling, and verify that the source records support a defensible trial sequence.

Any observational result is an association/prediction result, not a causal effect of feedback timing. The Study M paradigm is not a randomized intervention on feedback-delay distributions; it cannot by itself establish H4.

## 6. Privacy and governance

The public dataset is anonymised, but its files may contain demographic and clinical metadata in EDF+ headers. This project should extract only the minimum event/timing and task-performance fields required for the stated question. Do not use or reproduce age, sex, race, ethnicity, ALS diagnosis, functional-rating scores, eye-tracking data or other personal/clinical attributes in the NFOT analysis.

The source dataset's ethics approvals do not automatically approve a new analysis or waive competition requirements. Obtain adult sponsor review and check applicable ISEF, school and local requirements before treating the analysis as competition-ready. No contact with participants is planned.

## 7. Go / no-go criteria

Proceed to an empirical reconstruction only if:

- The event parser and timebase can be validated against the published EDF+ dictionary and representative source records.
- Stimulus and feedback edges can be paired with traceable trial identities.
- The target/decoder/output semantics are unambiguous.
- The 21-participant source sample can be reconciled with the 15 IDs in the historical derived table, with exclusions documented rather than guessed.
- The resulting outcome and timing variables support a clearly stated estimand.

If these conditions fail, report the historical dataset as non-reproducible for the affected claim. Do not silently repair labels or infer missing timing semantics.
