# Paper I reviewer report — 2026-12-18

**Manuscript:** *Trial-Level Feedback-Event Timing in P300 Brain-Computer Interface Data: A Provenance and Identifiability Audit*  
**Version reviewed:** v0.3  
**Repository:** `NCCL-Research/NFOT`  
**Recommendation:** Major revision before external submission; retain as a working manuscript.

## Overall assessment

The manuscript has a defensible methodological contribution: it separates internal arithmetic consistency from event provenance, demonstrates exact aliasing between the stored interval and flash count, and distinguishes within-participant from between-participant associations. Its strongest result is the structural identifiability boundary, not the exploratory outcome association.

The paper is appropriately cautious about causal interpretation and does not claim to reconstruct raw EDF recordings. The derived-table limitation is made explicit. The participant-level regression values in the figure independently reproduce the reported rounded slope (approximately -0.04797), Pearson correlation (approximately -0.75861), and p-value (approximately 0.00104). The histogram bin counts sum to 444.

## Major revisions

1. **Make the within-participant model fully reproducible.** State the model equation, participant-mean centring, outcome coding, equal-row weighting, exact CR1 sandwich correction, cluster count, degrees of freedom, and confidence-interval reference distribution. The manuscript now includes these details, aligned with `src/analysis/statistical_audit.py`. Before submission, the numerical output must still be regenerated from the committed CSV and script in a clean environment.
2. **Separate provenance evidence classes.** Distinguish what is directly observed in the CSV, what is reported by historical extraction notes, and what is merely the proposed source-validation rule. Do not resolve the `DisplayResult`/`DisplayResults` or phase/edge discrepancy by editorial choice.
3. **Strengthen data lineage.** Add exact CSV checksum, script revision, environment/dependency versions, command line, and a machine-readable output used to generate every table/figure. The source inclusion manifest and raw/trusted event inputs remain unavailable.
4. **Define the estimands and outcome explicitly.** State that `Y` is the derived-table binary correctness field and that the within-participant coefficient is a pooled row-weighted slope on participant-centred interval, not an average participant-specific slope. State that the between-participant regression is unadjusted OLS on 15 participant means.
5. **Preserve the distinction between evidence and inference.** The within-participant p-value and interval are exploratory. The between-participant correlation is a small-`n`, cross-sectional association. Neither is causal, and neither validates feedback timing as a predictor independent of flash count.
6. **Verify citations against primary records.** Bibliographic identity was checked for the dataset and cited BCI/feedback-memory references. The discussion must not imply that P300 feedback-frequency manipulation (Arvaneh et al.) or restorative BCI feedback-update intervals (Darvishi et al.) are identical to post-response feedback delay.

## Minor revisions and presentation

- Add a compact variable/endpoint table for `t0_s`, `tfb_s`, `L_s`, `n_flashes`, and `Y`, with explicit "stored marker" wording.
- Consider reporting exact values at consistent precision (e.g., three decimals for estimates, two or three for p-values) and avoid implying that a rounded p = 0.001 is exact.
- Add a data-flow figure only if the source-level inclusion process can be documented; otherwise do not invent missing flow counts.
- Compile the LaTeX in a clean TeX environment and archive the compiler log. Compilation has not been verified in this review.
- Verify dataset reuse/ethics language from the authoritative dataset documentation before journal submission.

## Verified reference notes

- bigP3BCI v1.0.0: Mainsah et al. (2025), PhysioNet, DOI 10.13026/0byy-ry86.
- Arvaneh et al. (2015): DOI 10.1109/EMBC.2015.7318856; P300 BCI feedback provision/frequency context.
- Darvishi et al. (2017): DOI 10.1098/rsos.170660; restorative motor-imagery BCI feedback-update interval, single-case proof-of-principle.
- Worthy et al. (2013): DOI 10.1016/j.bandc.2012.11.006.
- Smith & Kimball (2010): DOI 10.1037/a0017407.
- Butler et al. (2007): DOI 10.1037/1076-898X.13.4.273.
- Höltje & Mecklinger (2020): DOI 10.3758/s13415-019-00765-5.
- Nguyen & Song (2026): DOI 10.1037/xhp0001426.
- Lu et al. (2021): DOI 10.33423/jhetp.v21i16.4925.

## Release decision

Paper I is a strong working draft and the key identifiability result is clear. It is **not submission-ready** until the analysis is regenerated, provenance gaps are resolved or explicitly accepted as the paper's scope, the citation claims are checked against full texts, and LaTeX compilation and data/code reproducibility are verified.

Paper II should remain a prospective protocol/research programme. Its planned contrast is assignment to two complete mean-matched timing schedules with different support and range, tested against subsequent one-shot cue–action associative recall 20 seconds after measured feedback offset. The design does not isolate variance alone and must not be described as completed research.
