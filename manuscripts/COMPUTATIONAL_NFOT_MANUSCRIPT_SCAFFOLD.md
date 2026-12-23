# Neural Feedback Optimization Theory: computational evaluation of feedback-delay distributions

## Manuscript scaffold — not submission-ready

### Abstract
[Write only after the benchmark and validation suite have completed. State that the present study is synthetic if no eligible human dataset is used. Report exact sample sizes, seeds, models, metrics and uncertainty.]

### 1. Introduction
- Define NFOT using the canonical theoretical source.
- Explain the distinction between WBG, pre-decision interval and post-decision delay.
- State the narrow computational question: do prespecified summaries of past post-decision delays add predictive information beyond conventional task variables and mean delay?
- Separate the predictive H3 question from causal H4 and biological-mechanism claims.

### 2. Theory and operational definitions
- Define t0, td, tfb, L, C and D.
- State L = C + D and its event-order/clock assumptions.
- Explain assigned versus achieved timing and software versus physical presentation.
- Summarize the H1–H5 claim hierarchy.

### 3. Computational methods
- Describe synthetic data-generating processes and their purpose.
- Specify M0, M1 and M2 before results.
- Describe participant-level grouping, past-only history windows, fold-local standardization, deterministic seeds and all metrics.
- State software versions, hardware only if material, configuration and execution procedure.

### 4. Results
- Report the full synthetic scenario × model results.
- Include uncertainty across repeated seeds, not just a single seed.
- Report null-scenario false-positive/incremental-performance behaviour.
- Include calibration and failure diagnostics.
- Do not call synthetic results empirical confirmation.

### 5. Discussion
- Explain what the benchmark validates about the implementation.
- Explain what it cannot establish about human learning, memory or neural function.
- Discuss feature selection, task dependence, identifiability and limitations.
- Compare results with relevant literature only after checking primary sources.

### 6. Conclusion
- State the narrow result and evidence class.
- Identify what independent data or experiment would be required next.

### Reproducibility statement
[Exact repository URL, commit SHA, workflow run, artifact identifier, random seeds, command, environment and data/software licensing.]

### Ethics and data statement
No human participants or identifiable human data are used in the synthetic benchmark. Any future participant study requires appropriate adult supervision and prior approvals.
