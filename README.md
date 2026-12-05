# Neural Feedback Optimization Theory (NFOT)

<p align="center">
  <strong>The Write-Back Gap as a Trial-Level Temporal Variable in Closed-Loop Learning Systems</strong>
</p>

<p align="center">
  <img
    src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=24&duration=2800&pause=900&color=2D8CFF&center=true&vCenter=true&width=850&lines=Investigating+trial-level+feedback+dynamics.;Beyond+aggregate+latency+measures.;Studying+temporal+structure+in+closed-loop+learning.;From+observational+analysis+to+prospective+validation."
    alt="NFOT animated research tagline"
  />
</p>

**Current working manuscript:** NFOT v6  
**Research areas:** Computational Neuroscience · Brain–Computer Interfaces · Closed-Loop Learning Systems · Temporal Dynamics  
**Researcher:** Folarera Kassim — Neural Computation and Cognition Lab (NCCL)

---

## Overview

Neural Feedback Optimization Theory (NFOT) investigates whether the timing and distribution of feedback in closed-loop learning systems contain trial-level information about system performance that may be obscured by aggregate latency measures.

The central construct is the **Write-Back Gap (WBG)**, defined for the historical analysis as:

```text
L = t_fb - t_0
```

where:

- `t_0` is the timestamp of the defined stimulus-onset event.
- `t_fb` is the timestamp of the rising edge of the corresponding feedback-display event.

The Write-Back Gap is an operational event-to-feedback interval. It must not automatically be interpreted as neural processing time, physical display latency, or a direct biological measurement.

## Research Question

**Does the trial-level Write-Back Gap, including its distributional characteristics, contain information about BCI performance beyond what is captured by its mean?**

A related prospective research question investigates whether controlled changes in feedback timing produce measurable changes in learning or task performance.

Answering the prospective question requires controlled intervention, validated instrumentation, and appropriate outcome measurement.

## Evidence Status

The repository contains historical analyses, a v6 manuscript draft, provenance and validation documentation, a timing prototype, and a prospective experimental planning track.

The following distinctions are essential when interpreting the research:

- **Historical results:** Statistics reported in the historical v5 analysis are reported historical results, not independently reproduced inferential findings.
- **Provenance validation:** The v6 source-level provenance audit remains a separate validation task.
- **Source reconstruction:** Independent reconstruction requires access to the raw EDF recordings or complete trusted event streams, converter metadata, and the source-level inclusion manifest.
- **Instrumentation:** The timing prototype supports instrumentation and workflow testing. It does not independently validate the historical BCI findings.
- **Causal evidence:** Prospective causal effects have not been established.
- **Mechanistic interpretation:** A biological mechanism has not been established.

NFOT should not be described as a demonstrated breakthrough. All reporting must distinguish observed associations, predictive relationships, causal evidence, and proposed mechanisms.

## Repository Structure

| Directory / File | Purpose |
|---|---|
| `manuscript/` | Current v6 working manuscript |
| `docs/` | Research status, methods, hypotheses, audits, protocols, and evidence ledger |
| `analysis/` | Analysis and audit scripts |
| `data/` | Historical derived data and prototype trial data |
| `src/` | Reusable project code, including VampireBCI integration code |
| `demos/` | Interactive timing demonstration |
| `formal/` | Lean formalization and verification notes |
| `tests/` | Automated checks |
| `research/` | Research source notes |
| `publications/` | Released manuscript and preprint artifacts |

### Documentation

- [Documentation Index](docs/INDEX.md) — Navigation through the project's research documentation.
- [Data README](data/README.md) — Data organization and handling notes.
- [Citation Metadata](CITATION.cff) — Repository citation information.

## Reproducibility

### Installation

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

### Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
```

### Analytical Validation

Before interpreting or reproducing any result, verify:

1. Exact event definitions and event provenance.
2. Dataset version and source integrity.
3. Inclusion and exclusion criteria.
4. Timestamp units and conversion procedures.
5. Target reconstruction and trial correspondence.
6. Analysis specifications and statistical procedures.

Raw source data should remain unchanged. All cleaning, transformation, and exclusion decisions should be documented and reproducible.

Do not commit identifiable or sensitive participant information.


## Citation

For repository citation information, consult:

- [`CITATION.cff`](CITATION.cff)
- [Zenodo Record](https://zenodo.org/records/23140358)

---

## Research Disclaimer

This repository documents independent exploratory research.

NFOT is a testable research programme, not established clinical evidence. Its proposed relationships, predictive value, causal implications, and biological interpretations remain subject to further validation and independent replication.
