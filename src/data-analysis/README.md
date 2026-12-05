# Data Analysis

The existing `src/analysis/` directory remains the canonical location for executable NFOT analysis code. This directory provides a research-facing index and analysis documentation.

## Canonical code

See [src/analysis/](src/analysis/) for extraction, audit, statistical, and experiment-analysis scripts.

## Reproducibility requirements

- Record the dataset version and provenance.
- Define each variable and timing marker explicitly.
- Separate participant-level and trial-level analyses.
- Report missingness, exclusions, assumptions, uncertainty, and sensitivity analyses.
- Preserve scripts and machine-readable outputs used to produce reported results.
- Do not treat software event markers as direct measurements of biological timing unless independently validated.
