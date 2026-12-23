# NFOT ISEF-readiness register

**Current status:** research-development project; not ready for final ISEF submission.
**Workstream:** computational-nfot-foundation.

This register separates completed computational infrastructure from scientific evidence still required. A green CI run is not a scientific result.

## Completed / in progress

- [x] Source-to-computation claim ledger based on the NFOT v8 framework.
- [x] Event timestamp and measurement-layer constructs.
- [x] Explicit L/C/D decomposition and interval validation.
- [x] Assigned and measured delay types kept distinct.
- [x] Matched-mean schedule arithmetic checks.
- [x] Synthetic H3 benchmark with M0/M1/M2 reference models.
- [x] Participant-grouped cross-validation in synthetic data.
- [x] Past-only timing-history features and training-fold-only standardization.
- [x] Reproducible seed/configuration and CI artifact workflow.
- [ ] Confirm v8 source document identity, version history, authorship and canonical status.
- [x] Complete a successful ten-seed CI run and inspect its archived benchmark artifact (workflow 51397589243; see C-NFOT-2 report).
- [ ] Independent code review and full reproducibility rerun.
- [x] Complete initial ten-seed reproducibility analysis; [ ] extend sensitivity analysis across sample sizes, effect sizes and model misspecification.
- [ ] Model-recovery and calibration diagnostics across null and alternative data-generating processes.
- [x] Identify an openly licensed primary source for Study M (bigP3BCI v1.0.0; CC-BY-4.0; 21 participants in the published study summary).
- [ ] Reconstruct Study M from the primary EDF+ files and reconcile the source sample with the historical derived table; event semantics and provenance remain unverified.
- [ ] Adult sponsor review, school/fair approval, and all applicable ISEF forms and category-specific requirements before any regulated activity or data collection.
- [ ] Final paper, abstract, display, source/data archive, and limitations reviewed for consistency.

## Evidence boundaries

1. Unit tests establish that selected code behaviours match their tests.
2. Synthetic recovery establishes that the pipeline can recover selected artificial signals under selected assumptions.
3. Neither establishes that the human behavioural effect exists.
4. An observational association does not establish a causal timing effect.
5. A causal effect in one task does not establish a universal law or biological mechanism.
6. No new participant research should be undertaken without qualified adult supervision and required ethics review, permissions, consent/assent, privacy and safeguarding procedures.

## Competition-facing project description

A defensible current description is:

> A computational investigation of whether distributional summaries of past feedback delays can add predictive information beyond mean delay in controlled synthetic closed-loop learning benchmarks, with participant-grouped validation and explicit timing-provenance constraints.

Do not describe this as demonstrating improved human learning, memory, BCI performance, or a neural mechanism.

## Go / no-go gates

- **Gate A — software validity:** all tests pass on the exact submission commit; benchmark artifact is archived and rerunnable.
- **Gate B — computational validity:** recovery, null behaviour, calibration, uncertainty, sensitivity and model-recovery checks are reported.
- **Gate C — scientific validity:** research question, theoretical claims, assumptions and evidence class are internally consistent; negative findings remain visible.
- **Gate D — fair compliance:** adult sponsor and fair officials confirm category, eligibility, paperwork, data/source permissions and any required approvals.

A project is not ISEF-ready merely because Gate A passes. The ten-seed synthetic benchmark completes an initial method-validation milestone, but broader sensitivity/model-recovery work and independent scientific review remain. Gates B–D must be completed before presenting it as a finished research study.
