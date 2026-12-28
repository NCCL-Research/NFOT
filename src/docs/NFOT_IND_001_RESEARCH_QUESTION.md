# NFOT-IND-001: Research Question and Estimands

**Status:** computational research specification; not a human-participant protocol, preregistration, ethics approval, or authorization to collect data  
**Protocol family:** individual differences; separate from NFOT-EXP-001  
**Version:** 0.1-draft

## 1. Research question

Do individuals differ reliably in the relationship between assigned response-commitment-to-feedback-onset delay and subsequent one-shot cue–action associative recall?

The primary target is between-person heterogeneity in a person-specific timing-sensitivity parameter. The study does not assume that shorter or longer delays are universally better, and it does not treat baseline recall ability as timing sensitivity.

## 2. Separation from EXP-001

EXP-001 remains unchanged. It estimates the participant-average intention-to-treat effect of assignment to one of two complete timing-schedule regimens in a parallel-group design.

IND-001 asks a different question: whether the within-person relationship between delay and later recall varies across people. Its candidate design therefore uses multiple delay levels within each participant, balanced and randomized across distinct items. Results from IND-001 must not be pooled with EXP-001 or represented as a replication of its regimen-level estimand.

The manipulated interval remains response commitment to feedback presentation onset. It is not the historical Write-Back Gap. No historical Study M result establishes person-specific timing sensitivity.

## 3. Constructs

- **Baseline associative recall:** a participant's general probability of correctly recalling a learned cue–action association in the task.
- **Timing sensitivity:** the within-person change in recall probability associated with assigned feedback delay, under a prespecified functional form.
- **Between-person heterogeneity:** variation across participants in the timing-sensitivity parameter after separating baseline differences and item-level variation.
- **Within-person reliability:** stability of a participant's estimated timing-sensitivity parameter across independent item sets or sessions.

A low baseline recall score is not evidence of high or low timing sensitivity. A noisy individual estimate is not evidence of a stable personal characteristic.

## 4. Candidate design for simulation

Use a within-participant, item-randomized design as a candidate for computational evaluation only. Each participant receives all delay levels, assigned across different arbitrary cue–action items. The initial candidate delay grid is 0.5, 1.0, 2.0, and 3.5 seconds. These are design values for simulation, not empirically optimized or approved task settings.

The candidate design should use at least two independently generated item-set halves so that split-half reliability can be evaluated. Within each half, each delay level should occur equally often for each participant. Item difficulty and serial position must be balanced or modeled. Delay assignment must not be predictable from item identity or order.

The task's feedback content, delay-interval display, feedback duration, recall prompt, and post-feedback recall horizon must be held constant or explicitly modeled. The outcome remains one-shot cue–action associative recall. The exact recall clock and task semantics require a separate design decision; EXP-001's clock must not be silently imported without justification.

## 5. Primary estimand and model

Let (Y_{ij}) be binary recall correctness for participant (i), item (j), and (D_{ij}) the assigned delay. A candidate hierarchical model is:

\[
\operatorname{logit} P(Y_{ij}=1)
= \beta_0 + u_{0i}
+ (\beta_1 + u_{1i}) f(D_{ij})
+ \boldsymbol{\gamma X}_{ij}
+ v_j .
\]

Here, (u_{0i}) is the participant baseline deviation, (u_{1i}) is the participant-specific timing slope, (f(D)) is a prespecified delay transformation, (X_{ij}) contains prespecified order/task covariates, and (v_j) represents item difficulty where item structure supports its estimation.

The primary scientific target is the population variance of (u_{1i}), not an average treatment contrast. The primary null is zero between-person variance in timing slopes. The average timing slope and nonlinear delay effects are secondary targets. A log-delay slope is a candidate parameterization, not a settled biological law. A nonlinear model should be considered only under a prespecified comparison plan.

This specification does not yet select a final estimator. The simulator's current per-person linear-probability slope is a transparent diagnostic estimator, not the final confirmatory model.

## 6. Reliability requirement

A claim about stable individual differences requires more than detecting nonzero slope variance in one pooled dataset. At minimum, evaluate:
- split-half agreement across independent item sets;
- correlation between known and estimated individual slopes in synthetic data;
- uncertainty and shrinkage of person-level estimates;
- stability across sessions in a future design, if repeated sessions are ever justified.

If individual estimates are unreliable, IND-001 may still estimate population heterogeneity, but it must not claim to classify or characterize individual participants.

## 7. Interpretation boundaries

A positive computational recovery result means only that a specified estimator can recover parameters under the simulated data-generating assumptions. It does not establish that such heterogeneity exists in people.

A future human result could support task-specific individual variation in the delay–recall relationship. It would not establish a fixed cognitive trait, neural mechanism, diagnostic marker, educational recommendation, or universal feedback-timing rule.

## 8. Ethics and data boundary

This repository phase is computational and uses synthetic data only. It does not authorize recruitment, piloting with people, or participant data collection. Any later human study requires qualified adult supervision, appropriate institutional ethics review, consent/assent and guardian permission where applicable, safeguarding, and data-protection arrangements before it begins.
