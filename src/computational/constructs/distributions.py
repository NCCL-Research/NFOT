"""Descriptive delay-distribution constructs for NFOT v8.

These summaries characterize schedules; they do not assert an outcome effect
or select a confirmatory feature for H3.
"""

from dataclasses import dataclass
import math
from typing import Iterable


@dataclass(frozen=True, slots=True)
class DelayDistribution:
    """A finite set of non-negative assigned or measured delays."""

    name: str
    values: tuple[float, ...]
    unit: str = "s"

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name must be a non-empty string")
        if not isinstance(self.unit, str) or not self.unit.strip():
            raise ValueError("unit must be a non-empty string")
        if not self.values:
            raise ValueError("delay distribution must contain at least one value")
        if any(not math.isfinite(value) or value < 0 for value in self.values):
            raise ValueError("delays must be finite and non-negative")

    @classmethod
    def from_values(cls, name: str, values: Iterable[float], unit: str = "s") -> "DelayDistribution":
        return cls(name=name, values=tuple(float(value) for value in values), unit=unit)

    @property
    def mean(self) -> float:
        return math.fsum(self.values) / len(self.values)

    @property
    def population_variance(self) -> float:
        mean = self.mean
        return math.fsum((value - mean) ** 2 for value in self.values) / len(self.values)

    @property
    def population_sd(self) -> float:
        return math.sqrt(self.population_variance)

    @property
    def minimum(self) -> float:
        return min(self.values)

    @property
    def maximum(self) -> float:
        return max(self.values)


@dataclass(frozen=True, slots=True)
class MatchedMeanVariabilityCheck:
    """Arithmetic check of the v8 matched-target-mean contrast."""

    low_variability_name: str
    high_variability_name: str
    low_mean: float
    high_mean: float
    low_variance: float
    high_variance: float
    mean_tolerance: float

    @property
    def means_match(self) -> bool:
        return math.isclose(self.low_mean, self.high_mean, rel_tol=0.0, abs_tol=self.mean_tolerance)

    @property
    def variance_order_holds(self) -> bool:
        return self.low_variance < self.high_variance

    @property
    def contrast_is_valid(self) -> bool:
        return self.means_match and self.variance_order_holds


def check_matched_mean_variability(
    low_variability: DelayDistribution,
    high_variability: DelayDistribution,
    *,
    mean_tolerance: float = 1e-9,
) -> MatchedMeanVariabilityCheck:
    """Check equal means and strictly ordered population variances.

    This checks schedule arithmetic only. It does not establish successful
    delivery, randomization, a causal effect, or a downstream performance result.
    """

    if low_variability.unit != high_variability.unit:
        raise ValueError("distributions use different time units")
    if not math.isfinite(mean_tolerance) or mean_tolerance < 0:
        raise ValueError("mean_tolerance must be finite and non-negative")
    return MatchedMeanVariabilityCheck(
        low_variability_name=low_variability.name,
        high_variability_name=high_variability.name,
        low_mean=low_variability.mean,
        high_mean=high_variability.mean,
        low_variance=low_variability.population_variance,
        high_variance=high_variability.population_variance,
        mean_tolerance=mean_tolerance,
    )
