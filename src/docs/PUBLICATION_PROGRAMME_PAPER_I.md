# NFOT publication programme

**Programme decision:** sequential publication; Paper I receives priority.  
**Date established:** 2026-12-11  
**Repository:** https://github.com/NCCL-Research/NFOT

## Publication sequence

1. **Paper I — Historical P300-BCI timing measurement and identifiability audit.** Establish what the available bigP3BCI-derived table can and cannot support. This paper must not claim a causal feedback-timing effect.
2. **Paper II — Mean-matched post-response feedback-delay schedule regimens and subsequent cue–action associative recall.** A prospective participant-randomized comparison manipulating response-commitment-to-feedback-presentation-onset timing, with one primary one-shot cue–action recall outcome 20 seconds after feedback offset. This is a related operational test motivated by NFOT, not a direct manipulation or validation of historical WBG. It remains a protocol/research direction, not completed evidence. Separate feedback-item recognition and learning-event memory outcomes have not been selected as co-primary outcomes.
3. **Paper III — Individual differences in feedback-timing sensitivity.** Proceed only if a distinct, adequately supported individual-differences question emerges from suitable data.
4. **Paper IV — Computational/theoretical development of NFOT.** Integrate falsifiable predictions and evidence from prior work; do not present the theory as established before validation.

The sequence is a programme plan, not a commitment that every proposed paper will necessarily be publishable as a separate article. Each manuscript needs a distinct contribution.

## Paper I: working identity

**Working title:** *Trial-Level Feedback-Event Timing in P300 Brain–Computer Interface Data: A Provenance and Identifiability Audit*

**Article type under consideration:** methodological/observational research article or data-focused methods report. Journal suitability must be reassessed after the evidence gates below.

### Research objective

Describe the operational timing interval in the available bigP3BCI Study M derived table, audit its construction and statistical identifiability, and classify which historical claims are reproducible, exploratory, unresolved, or not testable from the available artifacts.

### Operational definition

Use the interval only with explicit event definitions:

L_i = t_fb,i - t_0,i.

The historical extractor appears to use a first StimulusBegin rising edge as the start and a DisplayResults event as the endpoint. The current validation specification instead calls for a StimulusBegin 0→1 edge within PhaseInSequence == 2 and a DisplayResult 0→1 edge in Phase 3. This singular/plural event-name and extraction-rule discrepancy must be resolved against the authoritative dataset and exact source code before asserting that the proposed specification describes the committed table.

Until validated, call L an **operational interval between stored event markers**. Do not call it neural processing time, physical display latency, response-to-feedback delay, or a direct biological measure.

### Available derived-table facts

The committed derived table contains 444 observations across 15 participant identifiers. Recomputed descriptive values recorded in the repository audit are:

- 368/444 stored outcomes coded correct (82.88%).
- Mean L = 7.060 s; sample SD = 3.321 s.
- Median = 6.125 s; range = 1.875–15.000 s.
- Stored values lie on a 0.125-s grid.
- The stored arithmetic identity L_s = tfb_s - t0_s holds at the audit tolerance.

These are properties of a derived table, not independent validation against raw recordings.

### Critical identifiability result

Every one of the 444 rows satisfies:

L_s = 0.125 × n_flashes

at stored precision. The historical extraction constructs both quantities from the same StimulusBegin rising-edge sequence. Consequently, the available table contains no independent variation with which to estimate separate WBG and flash-count contributions. Adding both to a regression does not solve this rank/identifiability problem.

### Exploratory statistical audit

A separate participant-clustered audit reports:

- Within-participant centred-L linear probability slope: -0.0163 per second; cluster-robust SE 0.0101; t = -1.62; df = 14; exploratory p = 0.127; 95% CI [-0.0380, 0.0053].
- Between-participant regression of participant accuracy on participant mean L: slope -0.0480, r = -0.759, exploratory p = 0.001, n = 15. This is cross-sectional and vulnerable to participant-level confounding; it is not evidence that changing feedback timing within a participant changes accuracy.
- The within-participant slope was negative in 15/15 leave-one-participant-out folds, but sign stability is not statistical significance.
- The tested prior-trial-variance augmentation did not improve held-out discrimination in the reported exploratory comparison. AUC results are unstable with this small participant count and should not be foregrounded as a validated predictive result.

The previously reported v5/v6 regression, LOSO, and AUC claims are **unverified, not refuted**, because the exact original inferential code, raw EDFs/trusted event streams, inclusion manifest, and original prediction outputs are not available in the audited repository.

### Claims Paper I may make

- The derived table contains substantial variation in a precisely stated stored event interval.
- The interval has the descriptive properties listed above.
- The committed table has an exact WBG–flash-count coupling that prevents separate effect estimation.
- A participant-clustered exploratory reanalysis does not establish a detectable within-participant association in this table.
- The between-participant association is exploratory and confounded.
- Event provenance and physical timing require source-level validation.

### Claims Paper I must not make

- That feedback delay caused the correctness of a response already completed.
- That the historical interval measures post-response waiting time, neural processing time, or physical display onset.
- That WBG independently predicts accuracy after controlling for flash count in this table.
- That a p-value from 15 participant means establishes a causal or within-person effect.
- That historical v5/v6 inferential claims have been reproduced.
- That NFOT is an established biological mechanism, optimization law, or clinically validated theory.

## Manuscript structure

1. Abstract
2. Introduction: temporal event measurement in P300 BCI systems
3. Operational definition and provenance of the interval
4. Dataset, extraction history, and analytical sample
5. Descriptive results
6. Identifiability audit: exact WBG–flash-count coupling
7. Participant-aware exploratory analysis
8. Discussion: what is measurable, identifiable, and not inferable
9. Limitations and reproducibility status
10. Data/code availability and declarations

Keep VampireBCI implementation details only where required to explain provenance and limitations; the paper's contribution must be scientific/methodological, not a software manual.

## Mandatory release gates before journal submission

### Gate 1 — source and provenance

- Obtain the exact bigP3BCI version and source EDFs or a complete trusted event-stream export used for the claimed sample.
- Recover converter version/settings, sample-rate/timebase metadata, file/participant inclusion manifest, and the exact VampireBCI commit used.
- Resolve DisplayResult versus DisplayResults, phase segmentation, and the exact start-edge rule.
- Verify target and selected-target semantics against authoritative dataset documentation and source records. Do not substitute StimulusType for a character index without source evidence.
- Clarify the 74 ADdiff records/files lacking CB information: define both fields, their unit of observation, and why CB is absent.

### Gate 2 — extraction reconciliation

- Reconstruct a versioned audit-only sample first, with source row indices and full-precision timestamps.
- Validate time units, source sample rate, event-export row period, phase transitions, event edges, and one-to-one trial pairing. The current extractor now requires an explicit `sample_period_s`; do not infer this from the EEG sampling frequency unless the event-export row structure is verified.
- Create an old-to-new paired audit only where stable identifiers support it.
- Report trial-flow counts, target disagreements, correctness disagreements, timestamp differences, and exclusions by reason.
- If a trusted source export cannot be recovered, explicitly downgrade the paper to a derived-table audit and assess whether that contribution is sufficient for a journal article.

### Gate 3 — analysis freeze

- Freeze one primary descriptive/associational question before any corrected-outcome analysis.
- Keep the participant as the independent unit for between-participant inference.
- Report within- and between-participant estimands separately.
- Do not fit separate WBG and flash-count effects to the perfectly aliased historical table.
- Publish effect sizes, uncertainty intervals, model formulae, and sensitivity analyses; do not lead with p-values.
- Reproduce all final tables and figures from versioned inputs and scripts.

### Gate 4 — manuscript and journal fit

- Replace placeholders in the existing v0.2 manuscript only after the preceding gates are passed or remaining limitations are explicitly accepted.
- Verify all primary literature and dataset citations.
- Add a participant/file flow diagram, interval distribution, participant-level visualisation, and an identifiability illustration if supported by the data.
- Complete ethics/data-use, funding, competing-interest, authorship, and data/code declarations accurately.
- Reassess journal scope, article type, author eligibility, and publication charges before selecting a submission venue.

## Current status

**A complete working draft is committed at `manuscripts/PAPER_I_v0.3_PROVENANCE_IDENTIFIABILITY_AUDIT.tex`.** Three dataset-derived figures are now embedded in the manuscript: the one-second interval histogram, the participant-level mean-interval/accuracy plot, and the exact interval–flash-count identity. Their plotted summaries were computed from the committed 444-row CSV; the histogram bins account for all 444 rows, including the 15-s endpoint. The paper remains a derived-table provenance and identifiability audit, not a source-reconstructed study and not submission-ready. Gate 1 remains open: recover and verify source provenance, resolve the `DisplayResult`/`DisplayResults` and phase-specific event-definition discrepancy, and establish the original inclusion manifest. The draft does not claim raw-EDF reconstruction. LaTeX compilation has not yet been verified.
