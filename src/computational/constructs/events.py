"""Protocol-defined event timestamps with explicit measurement provenance."""

from dataclasses import dataclass
from enum import Enum
import math


class TimingLayer(str, Enum):
    """Measurement layer; layers must never be silently conflated."""

    SOFTWARE_RECORDED = "software_recorded"
    ACHIEVED_PRESENTATION = "achieved_presentation"
    PHYSICAL_DISPLAY = "physical_display"


@dataclass(frozen=True, slots=True)
class EventTime:
    """A timestamp for one event in one trial and one clock domain.

    ``timestamp`` is expressed in ``unit``. ``clock_id`` identifies the clock
    domain; equal units do not imply synchronized clocks. ``source`` and
    ``provenance`` identify where the event record came from.
    """

    event_name: str
    trial_id: str
    timestamp: float
    unit: str
    clock_id: str
    layer: TimingLayer
    source: str
    provenance: str

    def __post_init__(self) -> None:
        for field_name in ("event_name", "trial_id", "unit", "clock_id", "source", "provenance"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")
        if not math.isfinite(self.timestamp):
            raise ValueError("timestamp must be finite")
        if not isinstance(self.layer, TimingLayer):
            raise TypeError("layer must be a TimingLayer")
