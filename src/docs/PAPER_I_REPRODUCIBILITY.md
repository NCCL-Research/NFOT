# Paper I reproducibility record

**Manuscript:** `manuscripts/PAPER_I_v0.3_PROVENANCE_IDENTIFIABILITY_AUDIT.tex`  
**Record date:** 2026-12-18  
**Status:** derived-table analysis reproducibility record; not source-level extraction validation.

## 1. Frozen inputs and code

The following Git object IDs identify the files used for the committed-table audit. These are Git blob SHAs, not SHA-256 file checksums.

| Artifact | Repository path | Git blob SHA |
|---|---|---|
| Derived trial table | `src/data/bigp3bci/pooled_trials_full (1).csv` | `d627e53ebae7c6e448f6b7198c4ca7e5afd93183` |
| Statistical audit | `src/analysis/statistical_audit.py` | `20791c170e074de0eecd8419e599c077141085ea` |
| Identifiability audit | `src/analysis/identifiability_audit.py` | `c0e07cf48941c6c41da51807a76ce96c625f5330` |
| Paper I manuscript (after provenance clarification) | `manuscripts/PAPER_I_v0.3_PROVENANCE_IDENTIFIABILITY_AUDIT.tex` | `bdacfd2662243568b96f0f73a1a786e72408617d` |
| Extraction timebase and Phase-2 pairing guard | `src/analysis/extract.py` | `269c3aeb5f71e1da0e82659c59c7ba6ba9251e7c` |
| Pooling interface | `src/analysis/pool.py` | `3aca109717d79136c92b8935d2e15384623a086d` |
| Dataset-integrity tests | `tests/test_paper_i_dataset_integrity.py` | `903b5587f0c107b77cff345c2708b2615fa6b433` |
| Statistical reproduction tests | `tests/test_paper_i_statistical_reproduction.py` | `f2deb31e1ad6420e673b33214d848074698f89fa` |
| Extraction timebase, first-flash, and ambiguous-pairing tests | `tests/test_extract_timebase.py` | `d6cabf279df88961abb1a1f0a9d69c7117daaa0b` |

The derived CSV is a historical analysis artifact. It is not re-extracted from EDF files by the commands below. The raw EDFs, trusted intermediate event exports, converter settings, source-level inclusion manifest, and historical execution environment are not present in the audited repository.

## 2. Reproduction commands

Run from the repository root in a Python environment satisfying `requirements.txt`:

```bash
python src/analysis/statistical_audit.py \
  "src/data/bigp3bci/pooled_trials_full (1).csv" \
  --reps 2000 \
  --seed 20261103 \
  --outdir nfot_statistical_audit

python src/analysis/identifiability_audit.py \
  "src/data/bigp3bci/pooled_trials_full (1).csv" \
  --output nfot_identifiability_audit.json

python -m unittest discover -s tests -v
```

The statistical audit writes a JSON report and prints its principal results. The identifiability audit writes a separate JSON report. Generated outputs are not source data and should not be committed unless deliberately versioned as analysis results.

## 3. Derived-table values independently checked

Independent parsing and recomputation of the committed CSV gave:

| Quantity | Recomputed value |
|---|---:|
| Rows | 444 |
| Participants | 15 |
| Recording files | 74 |
| Correct outcomes | 368 / 444 (82.8829%) |
| Mean `L_s` | 7.06024775 s |
| Sample SD `L_s` | 3.32090168 s |
| Median `L_s` | 6.125 s |
| Range | 1.875–15.000 s |
| Distinct interval values | 90 |
| Timestamp identity | `L_s = tfb_s - t0_s`, all rows |
| Flash-count identity | `L_s = 0.125 × n_flashes`, all rows |
| Outcome-column agreement | `Y = 1[selected_cell == true_target]`, all rows |

The last three checks demonstrate internal agreement among fields in the derived CSV. They do not validate event identity, source target labels, physical display events, timebase conversion, or source-level trial inclusion.

## 4. Exploratory model reproduction

The within-participant model is an OLS linear-probability regression of `Y` on participant-centred `L_s`, with an intercept and participant-clustered CR1 covariance. The correction factor is

`c = [G/(G-1)] [(N-1)/(N-K)]`

with (N=444), (G=15), (K=2), and (G-1=14) reference degrees of freedom.

Independent recomputation yielded:

| Quantity | Value |
|---|---:|
| Within-participant slope | -0.01633320 per second |
| CR1 standard error | 0.01008006 |
| t statistic | -1.62035 |
| 95% CI | [-0.03795278, 0.00528639] |

The unadjusted between-participant OLS regression of participant accuracy on participant mean `L_s` yielded:

| Quantity | Value |
|---|---:|
| Participants | 15 |
| Slope | -0.04796649 |
| Pearson (r) | -0.75858374 |

Both analyses are exploratory and observational. The between-participant association is cross-sectional and potentially confounded. Neither result is causal.

## 5. Identifiability result

All 444 rows satisfy `L_s = 0.125 × n_flashes` at stored precision. Therefore, the design matrix with an intercept, `L_s`, and `n_flashes` has rank 2 rather than 3. Separate regression coefficients for the two predictors are not identifiable from this table.

This is a property of the committed derived data, not evidence that feedback timing has no effect in other designs or datasets.

## 6. Histogram check

The fourteen one-second histogram bins from 1 s through 15 s contain:

`[1, 12, 64, 61, 67, 61, 45, 25, 19, 23, 20, 8, 9, 29]`

They sum to 444. The final bin includes the 15 s upper endpoint.

## 7. Provenance and sample-frame limitations

The committed table contains `M_04`, `M_05`, `M_06`, and `M_09`–`M_20`. Both `M_07` and `M_08` are absent. The official bigP3BCI Study M description lists 21 participants overall. The exact subset-selection path and reasons for the difference require the source inclusion manifest and must not be inferred from the derived CSV.

The official dataset's nominal EEG sample rate does not by itself establish the row period of an intermediate event-export CSV. The extraction helper now requires an explicit `sample_period_s`, uses the first `StimulusBegin` edge in a unique contiguous Phase-2 block, and rejects multiple candidate Phase-2 blocks. The historical table's original row-to-time mapping and event pairing remain unverified.

## 8. LaTeX build and PDF verification

The exact manuscript blob listed above was compiled by GitHub Actions from commit `4cd01a97f019899f59b4150963acd05414e0e2d7`.

- Workflow: [Paper I LaTeX build #2](https://github.com/NCCL-Research/NFOT/actions/runs/50312694984) — **success**.
- The first build attempt failed because the TeX image did not include `siunitx.sty`; the workflow was corrected by installing `texlive-science`. The second build then completed successfully.
- LaTeX toolchain: pdfTeX / TeX Live 2025, `latexmk`.
- Compiler command: `latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build/paper-i manuscripts/PAPER_I_v0.3_PROVENANCE_IDENTIFIABILITY_AUDIT.tex`.
- Output: 12-page, A4 PDF (306,020 bytes in the Actions artifact; 354,236 bytes after local extraction).
- GitHub Actions artifact: `paper-i-pdf`, artifact ID `17233329346`, ZIP SHA-256 `7f278ac86a6dafbfb73f766a64bff5f10f3815e6a6f1336cd39453eb197b840e`. The artifact is retained for 14 days by the workflow.
- Extracted PDF SHA-256: `3523eb5329e7566a4e4e120f2f729454a9db6bb3709aa8619dc990b6eecc5d82`.
- Visual review: all 12 pages rendered at 120 dpi and inspected. The figures and text fit within the A4 pages; no obvious clipping, broken glyphs, or overlapping content was observed. Fonts are embedded.
- The compiler completed a second pdfLaTeX pass; the initially undefined citations/references were resolved on the rerun.

## 10. Verification state

- Derived-table arithmetic, summary statistics, participant-level summaries, and the within-participant CR1 calculation have been independently recomputed.
- Unit tests now cover the table's dimensions, observed participant IDs, incomplete M_19 block, timestamp identity, interval/flash alias, stored outcome agreement, histogram bin counts, extraction timebase handling, statistical estimates, and rank deficiency.
- GitHub Actions run [#50314997806](https://github.com/NCCL-Research/NFOT/actions/runs/50314997806), for commit `077619951146b122d4dcc2f12d9eb45c5cf85fbd`, completed successfully. The `Run unit tests` step passed using `python -m unittest discover -s tests -v`. This run includes the dataset-integrity, CR1/statistical-reproduction, identifiability, extraction timebase, first-flash selection, and ambiguous Phase-2 pairing tests. The LaTeX build and tests are verified on their respective successful commits; subsequent updates to reproducibility/review prose do not change manuscript source or analysis code.
- The LaTeX manuscript compiled successfully in GitHub Actions build [#50312694984](https://github.com/NCCL-Research/NFOT/actions/runs/50312694984); the resulting 12-page PDF was downloaded, rendered and visually checked.
- No source-level EDF reconstruction or inclusion-manifest reconciliation has been completed.

This record is intended to make the analysis rerunnable without overstating what the available source artifacts establish.
