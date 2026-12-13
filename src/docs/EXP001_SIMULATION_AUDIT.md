# NFOT-EXP-001: Existing simulation audit

**Status:** code-review note; based on `src/analysis/exp001_design_comparison.py` on `main` as inspected for this review. This is not validation of the model or its assumptions.  
**Branch:** `research/exp001-clock-decision-review`  
**Scope:** document what the current simulation does and does not evaluate before extending it.

## 1. What the current script does

The script is a synthetic Monte Carlo simulation of a **participant-randomized, two-arm parallel-group design**.

- Participants are allocated in an exactly balanced 1:1 split.
- Each participant receives a synthetic binary recall outcome over repeated episodes.
- Participant-level logit intercepts represent between-participant heterogeneity.
- Episode item-difficulty values are drawn from a shared synthetic pool and independently permuted for each participant.
- A linear episode-position term represents a simple practice trend.
- The treatment input is converted from a nominal risk difference at the baseline probability to a log-odds shift.
- The `adherence` parameter attenuates that shift deterministically.
- Episode-level missingness can differ by assigned group.
- Each participant's observed episode outcomes are averaged; the high-minus-low difference is estimated with a Welch interval and test.
- Repeated Monte Carlo studies summarize rejection rate, Monte Carlo standard error, bias against the generated finite-sample contrast, interval coverage, interval width, missingness, and non-estimable runs.

The participant is the randomized unit. The script correctly does not count episodes as independent randomized participants.

## 2. Defaults are scenario assumptions, not empirical facts

The current defaults are:

| Parameter | Default |
|---|---:|
| Participants | 40 |
| Episodes per participant | 40 |
| Baseline recall probability | 0.65 |
| Nominal treatment risk difference | 0.05 |
| Participant logit SD | 0.70 |
| Item logit SD | 0.25 |
| Practice logit increment per episode | 0.005 |
| Episode missingness | 0.02 |
| Differential missingness | 0.00 |
| Adherence multiplier | 1.00 |
| Monte Carlo repetitions | 2,000 |

These values are uncalibrated illustrative inputs. In particular, the script does not establish that baseline recall is 0.65, that the treatment effect is 0.05, or that the heterogeneity, practice, missingness, and adherence values resemble any real population or task.

The CLI currently exposes participant count, episode count, nominal risk difference, repetition count, seed, and output path. It does not expose all scenario fields.

## 3. Important limitations before interpreting results

1. **No clock is represented.** The script does not model either 22.5 seconds from commitment to recall or 20 seconds from feedback offset to recall. It cannot compare their implications.
2. **No actual delay schedule is generated.** It does not assign the 0.5/3.5-second and 1.9/2.1-second episode delays, verify their balance, or model measured feedback onset/offset.
3. **No competing randomization designs are implemented.** The script does not compare parallel groups with episode-randomized within-participant or block-crossover designs.
4. **No treatment-history or carryover process is modeled.** This matters especially for any within-participant or crossover candidate.
5. **Practice is one simple linear logit trend.** There is no fatigue term, nonlinear learning curve, or interaction between practice and condition.
6. **Adherence is deterministic attenuation.** It is not an episode-level process involving missed, late, or mistimed feedback.
7. **Missingness is simplified.** The complete-case participant means can be affected by outcome-dependent or history-dependent missingness, which the current generator does not model. Differential missingness is only a group-level change in episode missing probability.
8. **Item effects are simplified.** The generator uses a shared pool of item-difficulty draws, permuted for each participant; it does not represent a richer crossed participant-by-item structure or item-level learning histories.
9. **The nominal risk difference is not generally the marginal risk difference.** It calibrates a logit shift at the baseline probability. With participant/item heterogeneity, the resulting marginal contrast can differ. The code appropriately calculates a generated finite-sample contrast for its bias/coverage summaries, but this does not validate the assumed data-generating process.
10. **The analysis is one specific estimator.** A participant-level Welch comparison is used. The script does not compare prespecified regression or randomization-inference alternatives.
11. **No confirmatory sample size follows from these defaults.** Operating characteristics are conditional on the assumed generator and must not be presented as empirical properties of human memory.

## 4. Work required before extending the code

The next simulation version should be designed only after the protocol clock and estimand are selected. It should then:

- encode the exact participant-level allocation and episode-level delay schedule separately;
- model event times explicitly, distinguishing response commitment, feedback command, measured physical feedback onset/offset, recall-prompt onset, and response;
- implement each candidate randomization design with its own valid assignment mechanism and estimand;
- include null and positive/negative schedule effects, participant and item heterogeneity, practice and fatigue, history/carryover where applicable, non-adherence, timing measurement error, and several missingness mechanisms;
- evaluate the agreed episode-count grid (8, 10, 12, 16, 20) rather than assuming 40 episodes is the only relevant setting;
- assess Type I error, power, bias, interval coverage and width, Monte Carlo uncertainty, and non-estimable study frequency;
- retain explicit labels that all generated observations are synthetic.

## 5. Disposition

**Do not interpret current output as a power calculation for the final experiment.** The current script is a useful starting point for a parallel-group synthetic model, but it does not yet simulate the full NFOT-EXP-001 timing intervention or compare the candidate designs. No human data are involved or authorized by this simulation.
