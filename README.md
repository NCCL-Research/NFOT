# Neural Feedback Optimization Theory (NFOT)

**Research focus:** feedback-timing distributions in closed-loop learning, tested with prospective interventions.

NFOT's next research step is not another cycle of historical summaries. The historical bigP3BCI table is retained as a baseline; the central new direction is a randomized post-response feedback-timing experiment with a downstream learning/recall outcome.

## Current scientific direction

The proposed experiment asks:

> At the same planned mean feedback delay, does greater trial-to-trial variability in post-response feedback timing change subsequent cue–action recall?

The proposed within-participant conditions have matched planned means:

- **Low dispersion:** 1.9 s or 2.1 s, equally often (mean 2.0 s).
- **High dispersion:** 0.5 s or 3.5 s, equally often (mean 2.0 s).

Feedback content and duration are held constant. The delay is assigned after response commitment, and the primary outcome is one-shot cue–action recall 20 seconds after measured feedback offset. This tests the effect of the timing schedule on a downstream outcome; it cannot explain the correctness of a response already committed.

Read the full [prospective protocol](src/docs/PROSPECTIVE_TIMING_EXPERIMENT.md) before implementing or collecting any data. It is a proposal, not ethics approval or evidence of an effect.

## What the historical table can and cannot answer

The included file `src/data/bigp3bci/pooled_trials_full (1).csv` contains 444 derived observations. In the committed table, every row satisfies:

`L_s = 0.125 × n_flashes`

with zero residual at stored precision. Thus WBG and flash count are perfectly coupled in this table. Their separate effects are not identifiable from these observations, regardless of model complexity. The table is not raw EEG, and this algebraic relationship does not validate the source event semantics.

Preserve the CSV unchanged. Do not keep rerunning descriptive historical analyses unless a specific new question requires them.

## Evidence boundaries

- The 444-row file is a derived trial table, not raw EEG.
- The historical event markers are not automatically physical display-onset measurements.
- The deterministic WBG–flash-count relationship prevents separate effect estimation in this table.
- The prospective experiment is not yet conducted.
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

## Run the prospective analysis

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Prepare a trial-level CSV using the schema documented in the protocol, then run:

```bash
python src/analysis/prospective_analysis.py path/to/prospective_trials.csv
```

The script estimates the intention-to-treat high-dispersion minus low-dispersion recall difference, with equal participant weighting, a participant bootstrap interval, and a randomization test that permutes assignments within participant-by-block randomization units. Achieved delay is reported as a manipulation check, not treated as randomized.

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the same test suite on pushes and pull requests.

## Data and research integrity

Record the protocol version, randomization sequence, input checksum, software versions, analysis command, missingness, exclusions, and timing-validation results. Preserve raw timestamps and raw records; keep derived variables separate. Do not commit identifiable participant data or unapproved source data.

Human-participant data collection requires the appropriate institutional review, supervision, consent/assent, and privacy safeguards before recruitment.

## Citation

See [CITATION.cff](CITATION.cff) and the [Zenodo record](https://zenodo.org/records/23140358).
