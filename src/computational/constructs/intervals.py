"""Typed interval calculations for the NFOT v8 timing decomposition."""

from dataclasses import dataclass
import math

from .events import EventTime, TimingLayer


@dataclass(frozen=True, slots=True)
class MeasuredInterval:
    """An interval derived from two compatible event timestamps."""

    start_event: str
    end_event: str
    trial_id: str
    duration: float
    unit: str
    clock_id: str
    layer: TimingLayer
    source: str

    def __post_init__(self) -> None:
        if not math.isfinite(self.duration) or self.duration < 0:
            raise ValueError("duration must be finite and non-negative")


@dataclass(frozen=True, slots=True)
class AssignedDelay:
    """A protocol-assigned delay, intentionally distinct from measured timing."""

    trial_id: str
    value: float
    unit: str
    assignment_id: str
    condition: str

    def __post_init__(self) -> None:
        if not math.isfinite(self.value) or self.value < 0:
            raise ValueError("assigned delay must be finite and non-negative")
        for field_name in ("trial_id", "unit", "assignment_id", "condition"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")


@dataclass(frozen=True, slots=True)
class TrialTiming:
    """The v8 decomposition L = C + D for one trial."""

    write_back_gap: MeasuredInterval
    pre_decision_interval: MeasuredInterval
    post_decision_delay: MeasuredInterval

    def __post_init__(self) -> None:
        intervals = (self.write_back_gap, self.pre_decision_interval, self.post_decision_delay)
        trial_ids = {x.trial_id for x in intervals}
        units = {x.unit for x in intervals}
        clocks = {x.clock_id for x in intervals}
        layers = {x.layer for x in intervals}
        if len(trial_ids) != 1 or len(units) != 1 or len(clocks) != 1 or len(layers) != 1:
            raise ValueError("L, C and D must share trial, unit, clock and measurement layer")
        if self.write_back_gap.start_event != self.pre_decision_interval.start_event:
            raise ValueError("WBG and pre-decision interval must share the trial-start event")
        if self.pre_decision_interval.end_event != self.post_decision_delay.start_event:
            raise ValueError("pre-decision and post-decision intervals must meet at decision commit")
        if self.write_back_gap.end_event != self.post_decision_delay.end_event:
            raise ValueError("WBG and post-decision interval must share the feedback-onset event")
        if not math.isclose(
            self.write_back_gap.duration,
            self.pre_decision_interval.duration + self.post_decision_delay.duration,
            rel_tol=1e-10,
            abs_tol=1e-10,
        ):
            raise ValueError("timing decomposition failed: L must equal C + D")


def interval_between(start: EventTime, end: EventTime) -> MeasuredInterval:
    """Derive an interval only when trial, unit, clock and layer are compatible."""

    if start.trial_id != end.trial_id:
        raise ValueError("events belong to different trials")
    if start.unit != end.unit:
        raise ValueError("events use different time units")
    if start.clock_id != end.clock_id:
        raise ValueError("events use different clock domains; reconcile clocks first")
    if start.layer != end.layer:
        raise ValueError("events use different measurement layers")
    duration = end.timestamp - start.timestamp
    if duration < 0:
        raise ValueError("end event precedes start event")
    return MeasuredInterval(
        start_event=start.event_name,
        end_event=end.event_name,
        trial_id=start.trial_id,
        duration=duration,
        unit=start.unit,
        clock_id=start.clock_id,
        layer=start.layer,
        source=f"{start.source} | {end.source}",
    )


def decompose_trial_timing(t0: EventTime, td: EventTime, tfb: EventTime) -> TrialTiming:
    """Compute WBG L, pre-decision C and post-decision delay D from v8 events."""

    return TrialTiming(
        write_back_gap=interval_between(t0, tfb),
        pre_decision_interval=interval_between(t0, td),
        post_decision_delay=interval_between(td, tfb),
    )
