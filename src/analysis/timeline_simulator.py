"""Deterministic timing arithmetic for NFOT-EXP-001.

This is a schedule-feasibility calculator, not a model of cognition or participant
performance. It uses planned delays; actual presentation timing must be measured.
"""
from __future__ import annotations

import argparse
import json
import math
from numbers import Real
from dataclasses import asdict, dataclass
from typing import Optional, Sequence


@dataclass(frozen=True)
class Schedule:
    name: str
    delays_s: tuple[float, ...]


DEFAULT_SCHEDULES = (
    Schedule("low_dispersion", (1.9, 2.1)),
    Schedule("high_dispersion", (0.5, 3.5)),
)


@dataclass(frozen=True)
class TrialTiming:
    schedule: str
    assigned_delay_s: float
    feedback_offset_after_commit_s: float
    recall_prompt_after_commit_s: float
    next_commitment_after_recall_prompt_s: float
    required_post_prompt_time_s: Optional[float]
    fits_cadence: Optional[bool]


def _finite_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a finite number.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be a finite number.")
    return result


def _validated_delays(schedule: Schedule) -> tuple[float, ...]:
    if not schedule.delays_s:
        raise ValueError("Schedule must contain at least one delay.")
    delays = tuple(_finite_number(value, "Assigned delay") for value in schedule.delays_s)
    if any(delay < 0 for delay in delays):
        raise ValueError("Assigned delays must be non-negative.")
    return delays


def population_sd(values: Sequence[float]) -> float:
    if not values:
        raise ValueError("At least one delay is required.")
    checked = tuple(_finite_number(value, "Delay") for value in values)
    mean = sum(checked) / len(checked)
    return math.sqrt(sum((x - mean) ** 2 for x in checked) / len(checked))


def simulate_schedule(
    schedule: Schedule,
    *,
    feedback_duration_s: float = 0.5,
    recall_after_feedback_offset_s: float = 20.0,
    commitment_cadence_s: float = 45.0,
    recall_response_window_s: Optional[float] = None,
    reset_s: float = 0.0,
) -> list[TrialTiming]:
    """Return one deterministic timing row per assigned delay value.

    Cadence is interpreted as commitment-to-next-commitment. A None response
    window means feasibility is not decided; the available time is still shown.
    """
    delays = _validated_delays(schedule)
    feedback_duration_s = _finite_number(feedback_duration_s, "Feedback duration")
    recall_after_feedback_offset_s = _finite_number(
        recall_after_feedback_offset_s, "Recall interval"
    )
    commitment_cadence_s = _finite_number(commitment_cadence_s, "Commitment cadence")
    reset_s = _finite_number(reset_s, "Reset time")
    if recall_response_window_s is not None:
        recall_response_window_s = _finite_number(
            recall_response_window_s, "Recall response window"
        )
    if feedback_duration_s < 0 or recall_after_feedback_offset_s < 0:
        raise ValueError("Feedback and recall intervals must be non-negative.")
    if commitment_cadence_s <= 0:
        raise ValueError("Commitment cadence must be positive.")
    if recall_response_window_s is not None and recall_response_window_s < 0:
        raise ValueError("Recall response window must be non-negative.")
    if reset_s < 0:
        raise ValueError("Reset time must be non-negative.")

    required = (
        None
        if recall_response_window_s is None
        else recall_response_window_s + reset_s
    )
    rows = []
    for delay in delays:
        feedback_offset = delay + feedback_duration_s
        recall_prompt = feedback_offset + recall_after_feedback_offset_s
        available = commitment_cadence_s - recall_prompt
        fits = None if required is None else available >= required
        rows.append(
            TrialTiming(
                schedule=schedule.name,
                assigned_delay_s=delay,
                feedback_offset_after_commit_s=feedback_offset,
                recall_prompt_after_commit_s=recall_prompt,
                next_commitment_after_recall_prompt_s=available,
                required_post_prompt_time_s=required,
                fits_cadence=fits,
            )
        )
    return rows


def summarize_schedule(schedule: Schedule) -> dict:
    delays = _validated_delays(schedule)
    return {
        "schedule": schedule.name,
        "n_delay_values": len(delays),
        "planned_mean_s": sum(delays) / len(delays),
        "planned_population_sd_s": population_sd(delays),
        "delay_values_s": list(delays),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cadence", type=float, default=45.0,
                        help="Commitment-to-next-commitment cadence in seconds (default: 45).")
    parser.add_argument("--feedback-duration", type=float, default=0.5,
                        help="Feedback display duration in seconds (default: 0.5).")
    parser.add_argument("--recall-after-offset", type=float, default=20.0,
                        help="Recall prompt delay after feedback offset (default: 20).")
    parser.add_argument("--recall-window", type=float, default=None,
                        help="Optional recall response window in seconds.")
    parser.add_argument("--reset", type=float, default=0.0,
                        help="Optional reset time after recall response in seconds.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args()

    rows = []
    for schedule in DEFAULT_SCHEDULES:
        rows.extend(
            simulate_schedule(
                schedule,
                feedback_duration_s=args.feedback_duration,
                recall_after_feedback_offset_s=args.recall_after_offset,
                commitment_cadence_s=args.cadence,
                recall_response_window_s=args.recall_window,
                reset_s=args.reset,
            )
        )

    payload = {
        "model_scope": "deterministic schedule arithmetic; not empirical data",
        "cadence_anchor": "response commitment to next response commitment",
        "schedule_summaries": [summarize_schedule(s) for s in DEFAULT_SCHEDULES],
        "trial_timings": [asdict(row) for row in rows],
        "feasibility": (
            "not_decided_no_recall_window_supplied"
            if args.recall_window is None
            else (
                "all_rows_fit"
                if all(row.fits_cadence for row in rows)
                else "one_or_more_rows_do_not_fit"
            )
        ),
    }
    if args.json:
        print(json.dumps(payload, indent=2))
        return

    print("NFOT-EXP-001 timing schedule simulator")
    print("Cadence anchor: response commitment -> next response commitment")
    print("Values are planned schedule arithmetic, not measured timing.")
    print()
    print("schedule         delay   feedback off   recall prompt   time remaining")
    for row in rows:
        print(
            f"{row.schedule:16s} {row.assigned_delay_s:5.1f}s"
            f" {row.feedback_offset_after_commit_s:10.1f}s"
            f" {row.recall_prompt_after_commit_s:12.1f}s"
            f" {row.next_commitment_after_recall_prompt_s:12.1f}s"
        )
    print()
    print("Feasibility:", payload["feasibility"])
    if args.recall_window is None:
        print("Supply --recall-window (and optionally --reset) to test fit.")
    else:
        print(
            f"Required after prompt: {args.recall_window + args.reset:.1f}s "
            f"(response window + reset)."
        )


if __name__ == "__main__":
    main()
