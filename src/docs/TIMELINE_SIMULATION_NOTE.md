# NFOT-EXP-001: Timeline simulation note

**Status:** deterministic arithmetic check; not participant data  
**Model version:** 0.1  
**Clock convention:** response commitment to next response commitment

## Purpose

This calculation checks whether the proposed delay schedule, 500 ms feedback display, and recall prompt 20 seconds after feedback offset can fit within a 45-second commitment-to-commitment cadence. It does not simulate learning, memory, attention, or participant behavior.

## Equations

Let:

- (d) = assigned post-commitment feedback delay;
- (f=0.5) s = feedback duration;
- (r=20) s = interval from feedback offset to recall prompt;
- (C=45) s = proposed commitment-to-next-commitment cadence.

Then:

- feedback offset after commitment: (t_{off}=d+f);
- recall prompt after commitment: (t_{recall}=d+f+r);
- time remaining after recall prompt: (B=C-t_{recall}).

The participant's recall-response window plus any reset time must be no greater than (B). Since those values have not yet been frozen, the simulator reports available time and leaves feasibility undecided unless a response window is supplied.

## Deterministic results

| Schedule | Delay | Feedback offset | Recall prompt | Remaining to next commitment |
|---|---:|---:|---:|---:|
| Low | 1.9 s | 2.4 s | 22.4 s | 22.6 s |
| Low | 2.1 s | 2.6 s | 22.6 s | 22.4 s |
| High | 0.5 s | 1.0 s | 21.0 s | 24.0 s |
| High | 3.5 s | 4.0 s | 24.0 s | 21.0 s |

Both schedules have a planned mean delay of 2.0 seconds. Their population standard deviations are 0.1 seconds (low) and 1.5 seconds (high).

## Interpretation

**Supported by arithmetic:** if cadence is commitment-to-commitment, the latest recall prompt occurs 24 seconds after commitment, leaving 21 seconds before the next commitment.

**Not yet determined:** whether the 45-second cadence is actually anchored to response commitment; whether the recall response window and reset fit; whether real software/display timing can achieve the planned values; and whether participants can complete the task as intended.

If the 45-second cadence is anchored to episode onset, stimulus onset, or another event rather than response commitment, this calculation must be re-parameterized. The event anchor must be specified before treating the cadence as feasible.

## Reproducibility

Run from the repository root:

```bash
python -m src.analysis.timeline_simulator
python -m src.analysis.timeline_simulator --recall-window 15 --reset 2
python -m src.analysis.timeline_simulator --json
python -m unittest tests.test_timeline_simulator -v
```

The 15-second recall window in the example command is illustrative only, not a protocol decision or recommendation. The simulator does not select a response window for the study.
