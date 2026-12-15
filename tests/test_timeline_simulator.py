import unittest

from src.analysis.timeline_simulator import (
    DEFAULT_SCHEDULES,
    Schedule,
    population_sd,
    simulate_schedule,
    summarize_schedule,
)


class TimelineSimulatorTests(unittest.TestCase):
    def test_low_schedule_prompt_times(self):
        rows = simulate_schedule(DEFAULT_SCHEDULES[0])
        self.assertEqual(
            [row.recall_prompt_after_commit_s for row in rows],
            [22.4, 22.6],
        )

    def test_high_schedule_prompt_times(self):
        rows = simulate_schedule(DEFAULT_SCHEDULES[1])
        self.assertEqual(
            [row.recall_prompt_after_commit_s for row in rows],
            [21.0, 24.0],
        )

    def test_time_remaining_under_45_second_commitment_cadence(self):
        rows = simulate_schedule(DEFAULT_SCHEDULES[1])
        self.assertEqual(
            [row.next_commitment_after_recall_prompt_s for row in rows],
            [24.0, 21.0],
        )

    def test_feasibility_is_undecided_without_response_window(self):
        rows = simulate_schedule(DEFAULT_SCHEDULES[1])
        self.assertTrue(all(row.fits_cadence is None for row in rows))

    def test_explicit_response_window_is_checked(self):
        rows = simulate_schedule(
            DEFAULT_SCHEDULES[1],
            recall_response_window_s=20.0,
            reset_s=2.0,
        )
        self.assertEqual([row.fits_cadence for row in rows], [True, False])

    def test_equal_means_and_expected_population_spreads(self):
        low = summarize_schedule(DEFAULT_SCHEDULES[0])
        high = summarize_schedule(DEFAULT_SCHEDULES[1])
        self.assertAlmostEqual(low["planned_mean_s"], 2.0)
        self.assertAlmostEqual(high["planned_mean_s"], 2.0)
        self.assertAlmostEqual(low["planned_population_sd_s"], 0.1)
        self.assertAlmostEqual(high["planned_population_sd_s"], 1.5)

    def test_invalid_negative_delay_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_schedule(Schedule("invalid", (-1.0, 2.0)))

    def test_invalid_empty_schedule_is_rejected(self):
        with self.assertRaises(ValueError):
            population_sd(())

    def test_non_finite_schedule_delays_are_rejected(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "finite number"):
                    simulate_schedule(Schedule("invalid", (value, 2.0)))

    def test_non_finite_timing_parameters_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "finite number"):
            simulate_schedule(DEFAULT_SCHEDULES[0], commitment_cadence_s=float("nan"))
        with self.assertRaisesRegex(ValueError, "finite number"):
            simulate_schedule(DEFAULT_SCHEDULES[0], reset_s=float("inf"))

    def test_empty_schedule_summary_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "at least one delay"):
            summarize_schedule(Schedule("empty", ()))


if __name__ == "__main__":
    unittest.main()
