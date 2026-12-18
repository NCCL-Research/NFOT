# Paper I reviewer report — 2026-12-18

**Manuscript:** *Trial-Level Feedback-Event Timing in P300 Brain-Computer Interface Data: A Provenance and Identifiability Audit*  
**Version reviewed:** v0.3  
**Repository:** `NCCL-Research/NFOT`  
**Recommendation:** Major revision before external submission; retain as a working manuscript.

## Overall assessment

The manuscript has a defensible methodological contribution: it separates internal arithmetic consistency from event provenance, demonstrates exact aliasing between the stored interval and flash count, and distinguishes within-participant from between-participant associations. Its strongest result is the structural identifiability boundary, not the exploratory outcome association.

The paper is appropriately cautious about causal interpretation and does not claim to reconstruct raw EDF recordings. The derived-table limitation is made explicit. The committed CSV was independently parsed and its key quantities recomputed. The 444-row table has 15 observed IDs (`M_04`, `M_05`, `M_06`, `M_09`–`M_20`), 74 recording files, 368 correct outcomes, mean interval 7.060248 s, sample SD 3.320902 s, median 6.125 s, and range 1.875–15 s. The exact relation `L_s = 0.125 × n_flashes` and the stored timestamp arithmetic hold for all rows. The stored `Y` indicator agrees with `selected_cell == true_target` for all rows. Independent recomputation of the clustered within-participant model gives slope -0.0163332, CR1 SE 0.0100801, t = -1.62035, and 95% CI [-0.037953, 0.005286], matching the rounded manuscript values. The participant-level regression values in the figure independently reproduce slope -0.04797, Pearson correlation -0.75861, and p approximately 0.00104. The 14 one-second histogram bins sum to 444, with the 15-s endpoint included in the final bin.

## Additional provenance finding

The official PhysioNet dataset summary lists 21 participants for Study M, while the committed derived CSV includes 15 IDs: `M_04`, `M_05`, `M_06`, and `M_09`–`M_20`. Both `M_07` and `M_08` are absent. This may reflect the intended ADdiff/test subset, but the inclusion manifest is unavailable and the selection reason must not be inferred. The evidence ledger now records this as an unresolved sample-frame question.

The repository's extraction helper also previously treated event-row indices as seconds (or milliseconds) by multiplying by a unit scale, with no explicit seconds-per-row mapping. The dataset documentation reports 256-Hz EEG acquisition, but this does not establish the row period of a derived event CSV. The helper and pooling utility have been updated to require `sample_period_s`, and tests have been added. This is a guard for future source-level extraction; the historical table's timestamps remain unvalidated.

## Major revisions

1. **Make the within-participant model fully reproducible.** State the model equation, participant-mean centring, outcome coding, equal-row weighting, exact CR1 sandwich correction, cluster count, degrees of freedom, and confidence-interval reference distribution. The manuscript now includes these details, aligned with `src/analysis/statistical_audit.py`. The key coefficient, CR1 standard error and interval have also been independently recomputed from the committed CSV in this audit. A clean-environment execution of the full `statistical_audit.py` JSON-report command, with its output archived alongside a pinned runtime environment, remains outstanding. The CI regression tests now reproduce the key model estimates and identifiability result.
2. **Separate provenance evidence classes.** Distinguish what is directly observed in the CSV, what is reported by historical extraction notes, and what is merely the proposed source-validation rule. Do not resolve the `DisplayResult`/`DisplayResults` or phase/edge discrepancy by editorial choice.
3. **Strengthen data lineage.** Add exact CSV checksum, script revision, environment/dependency versions, command line, and a machine-readable output used to generate every table/figure. The source inclusion manifest and raw/trusted event inputs remain unavailable. In particular, the 15 observed IDs must be reconciled with the dataset's 21-person Study M summary.
4. **Define the estimands and outcome explicitly.** State that `Y` is the derived-table binary correctness field and that the within-participant coefficient is a pooled row-weighted slope on participant-centred interval, not an average participant-specific slope. State that the between-participant regression is unadjusted OLS on 15 participant means.
5. **Preserve the distinction between evidence and inference.** The within-participant p-value and interval are exploratory. The between-participant correlation is a small-`n`, cross-sectional association. Neither is causal, and neither validates feedback timing as a predictor independent of flash count.
6. **Verify citations against primary records.** Bibliographic identity was checked for the dataset and cited BCI/feedback-memory references. The discussion must not imply that P300 feedback-frequency manipulation (Arvaneh et al.) or restorative BCI feedback-update intervals (Darvishi et al.) are identical to post-response feedback delay.

## Minor revisions and presentation

- Add a compact variable/endpoint table for `t0_s`, `tfb_s`, `L_s`, `n_flashes`, and `Y`, with explicit "stored marker" wording.
- Consider reporting exact values at consistent precision (e.g., three decimals for estimates, two or three for p-values) and avoid implying that a rounded p = 0.001 is exact.
- Add a data-flow figure only if the source-level inclusion process can be documented; otherwise do not invent missing flow counts.
- The LaTeX manuscript has now compiled successfully in GitHub Actions build [#50312694984](https://github.com/NCCL-Research/NFOT/actions/runs/50312694984), and the 12-page PDF was rendered and visually checked. The latest unit-test run [#50314997806](https://github.com/NCCL-Research/NFOT/actions/runs/50314997806) passes the dataset-integrity, statistical-reproduction, identifiability, and extraction-pairing tests.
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

## LaTeX build verification

The manuscript compiles successfully in the repository's GitHub Actions environment after adding the missing `texlive-science` package (needed for `siunitx`). [Build #2](https://github.com/NCCL-Research/NFOT/actions/runs/50312694984) completed successfully on 2026-12-18. The output is a 12-page A4 PDF; all pages were rendered and visually inspected, with no obvious clipping or overlap. The PDF build is a technical verification only: it does not resolve the source-provenance, sample-frame, citation-substance, or scientific interpretation limitations above. The reproducibility record contains the artifact and PDF checksums.

## Release decision

Paper I is a strong working draft and the key identifiability result is clear. Technical compilation and key regression tests are now verified. It is **not submission-ready** until the source event timebase and pairing are validated, the participant inclusion manifest is recovered or the derived-table scope is explicitly accepted, the citation claims are checked against primary full texts, the standalone analysis report is regenerated, and the data-use/ethics conditions are verified.

Paper II should remain a prospective protocol/research programme. Its planned contrast is assignment to two complete mean-matched timing schedules with different support and range, tested against subsequent one-shot cue–action associative recall 20 seconds after measured feedback offset. The design does not isolate variance alone and must not be described as completed research.
