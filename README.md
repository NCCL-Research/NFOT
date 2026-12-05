# Neural Feedback Optimization Theory (NFOT)

**Research focus:** the Write-Back Gap (WBG) as an operational timing variable in closed-loop systems.

NFOT investigates whether trial-level feedback timing and its distribution contain information about performance beyond aggregate latency summaries. The current repository supports exploratory analysis of a derived bigP3BCI trial table and software-timing workflow development. It does not establish a causal effect, a biological mechanism, or a validated neural timing measure.

## Operational definition

For the historical derived table:

`L_s = t_{fb} - t_0`

Here, `t_0` and `t_fb` are dataset event markers. Their interpretation depends on the extraction procedure and source-export semantics. They are not automatically physical display-onset times or direct measurements of neural processing.

Do not conflate this historical interval with a prospective post-response feedback delay. A prospective study must separately timestamp commitment/response, feedback command, and—if claimed—physical presentation.

## Evidence status

- **Derived-table analyses:** exploratory descriptions and reanalyses of the included CSV only.
- **Source reconstruction:** not independently established from raw EDF recordings and a verified conversion/inclusion pipeline.
- **Event provenance:** target-label and timestamp semantics remain audit requirements.
- **Timing demo:** a software workflow prototype; it does not measure EEG, learning, or physical display onset.
- **Causality and mechanism:** not established.

The repository should report null, ambiguous, and failed validation results alongside positive findings. Do not describe NFOT as a demonstrated breakthrough.

## Repository map

```text
CITATION.cff
LICENSE
README.md
requirements.txt
src/
  analysis/       Analysis and audit scripts
  data/           Derived historical table and prototype trial records
  demos/          Software-timing demonstration
  docs/           Data dictionary and competing hypotheses
```

See [analysis guide](src/analysis/README.md), [data dictionary](src/docs/DATA_DICTIONARY.md), and [competing hypotheses](src/docs/HYPOTHESES.md).

## Environment

```bash
python -m pip install -r requirements.txt
```

There is currently no repository test suite. Do not run a test command until tests have been added and documented.

## Data and reproducibility

The included bigP3BCI CSV is a **derived table**, not raw EEG. Preserve it unchanged. Before making inferential claims, record the source dataset version, converter and settings, event definitions, sample/timebase, target reconstruction, inclusion/exclusion flow, and exact analysis command. Never infer event semantics from column names alone.

Do not commit identifiable participant information or unapproved source data.

## Citation

See [CITATION.cff](CITATION.cff) and the [Zenodo record](https://zenodo.org/records/23140358).

## Scope

NFOT is an exploratory, testable research programme. Its predictive value, causal implications, and biological interpretation require further validation and independent replication.
