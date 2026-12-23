import unittest

from src.computational.constructs import (
    AssignedDelay,
    DelayDistribution,
    check_matched_mean_variability,
    EventTime,
    TimingLayer,
    decompose_trial_timing,
    interval_between,
)


class EventConstructTests(unittest.TestCase):
    def event(self, name, timestamp, **overrides):
        fields = {
            "event_name": name,
            "trial_id": "trial-01",
            "timestamp": timestamp,
            "unit": "s",
            "clock_id": "task-clock",
            "layer": TimingLayer.SOFTWARE_RECORDED,
            "source": "test-fixture",
            "provenance": "synthetic unit test",
        }
        fields.update(overrides)
        return EventTime(**fields)

    def test_v8_decomposition(self):
        timing = decompose_trial_timing(
            self.event("stimulus_onset", 10.0),
            self.event("decision_commit", 12.5),
            self.event("feedback_onset", 13.25),
        )
        self.assertAlmostEqual(timing.write_back_gap.duration, 3.25)
        self.assertAlmostEqual(timing.pre_decision_interval.duration, 2.5)
        self.assertAlmostEqual(timing.post_decision_delay.duration, 0.75)
        self.assertAlmostEqual(
            timing.write_back_gap.duration,
            timing.pre_decision_interval.duration + timing.post_decision_delay.duration,
        )

    def test_rejects_cross_trial_pairing(self):
        with self.assertRaisesRegex(ValueError, "different trials"):
            interval_between(self.event("a", 0), self.event("b", 1, trial_id="trial-02"))

    def test_rejects_clock_mismatch(self):
        with self.assertRaisesRegex(ValueError, "clock domains"):
            interval_between(self.event("a", 0), self.event("b", 1, clock_id="display-clock"))

    def test_rejects_unit_mismatch(self):
        with self.assertRaisesRegex(ValueError, "time units"):
            interval_between(self.event("a", 0), self.event("b", 1, unit="ms"))

    def test_rejects_layer_mismatch(self):
        with self.assertRaisesRegex(ValueError, "measurement layers"):
            interval_between(
                self.event("a", 0),
                self.event("b", 1, layer=TimingLayer.PHYSICAL_DISPLAY),
            )

    def test_rejects_negative_interval(self):
        with self.assertRaisesRegex(ValueError, "precedes"):
            interval_between(self.event("a", 2), self.event("b", 1))

    def test_assigned_delay_is_a_distinct_type(self):
        assigned = AssignedDelay("trial-01", 0.5, "s", "allocation-1", "low-mean")
        self.assertEqual(assigned.value, 0.5)
        self.assertFalse(hasattr(assigned, "clock_id"))

    def test_rejects_broken_event_linkage(self):
        from src.computational.constructs import MeasuredInterval, TrialTiming

        timing = decompose_trial_timing(
            self.event("stimulus_onset", 10.0),
            self.event("decision_commit", 12.5),
            self.event("feedback_onset", 13.25),
        )
        broken_pre = MeasuredInterval(
            start_event="other_start",
            end_event="decision_commit",
            trial_id="trial-01",
            duration=2.5,
            unit="s",
            clock_id="task-clock",
            layer=TimingLayer.SOFTWARE_RECORDED,
            source="test-fixture",
        )
        with self.assertRaisesRegex(ValueError, "share the trial-start event"):
            TrialTiming(
                write_back_gap=timing.write_back_gap,
                pre_decision_interval=broken_pre,
                post_decision_delay=timing.post_decision_delay,
            )

    def test_matched_mean_variability_schedule_check(self):
        low = DelayDistribution.from_values("low", [1.9, 2.1])
        high = DelayDistribution.from_values("high", [0.5, 3.5])
        result = check_matched_mean_variability(low, high)
        self.assertTrue(result.means_match)
        self.assertTrue(result.variance_order_holds)
        self.assertTrue(result.contrast_is_valid)
        self.assertAlmostEqual(result.low_mean, 2.0)
        self.assertAlmostEqual(result.high_mean, 2.0)
        self.assertAlmostEqual(result.low_variance, 0.01)
        self.assertAlmostEqual(result.high_variance, 2.25)

    def test_rejects_unmatched_means(self):
        low = DelayDistribution.from_values("low", [1.0, 2.0])
        high = DelayDistribution.from_values("high", [0.5, 3.5])
        result = check_matched_mean_variability(low, high)
        self.assertFalse(result.means_match)
        self.assertFalse(result.contrast_is_valid)

    def test_rejects_distribution_unit_mismatch(self):
        low = DelayDistribution.from_values("low", [1.0, 2.0], unit="s")
        high = DelayDistribution.from_values("high", [1000.0, 2000.0], unit="ms")
        with self.assertRaisesRegex(ValueError, "different time units"):
            check_matched_mean_variability(low, high)

    def test_rejects_nonfinite_event_time(self):
        with self.assertRaisesRegex(ValueError, "finite"):
            self.event("a", float("nan"))


if __name__ == "__main__":
    unittest.main()
