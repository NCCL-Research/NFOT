"""Validated event and interval constructs for NFOT."""

from .events import EventTime, TimingLayer
from .distributions import DelayDistribution, MatchedMeanVariabilityCheck, check_matched_mean_variability
from .intervals import AssignedDelay, MeasuredInterval, TrialTiming, interval_between, decompose_trial_timing

__all__ = [
    "EventTime", "TimingLayer", "DelayDistribution", "MatchedMeanVariabilityCheck",
    "check_matched_mean_variability", "AssignedDelay", "MeasuredInterval",
    "TrialTiming", "interval_between", "decompose_trial_timing",
]
