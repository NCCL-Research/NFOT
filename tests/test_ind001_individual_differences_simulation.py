import unittest

import numpy as np

from src.analysis.ind001_individual_differences_simulation import (
    DEFAULT_DELAYS_S,
    SCENARIOS,
    Scenario,
    calibrate_null_threshold,
    run_grid,
    run_slope_recovery_grid,
    simulate_once,
)


class TestIND001Simulation(unittest.TestCase):
    def test_default_delay_grid_has_four_positive_levels(self):
        self.assertEqual(len(DEFAULT_DELAYS_S), 4)
        self.assertTrue(all(delay > 0 for delay in DEFAULT_DELAYS_S))

    def test_simulation_is_reproducible(self):
        kwargs = {
            "n_participants": 12,
            "items_per_delay_per_half": 3,
            "scenario": SCENARIOS[2],
            "seed": 12345,
        }
        first = simulate_once(**kwargs)
        second = simulate_once(**kwargs)
        self.assertEqual(first, second)

    def test_null_scenario_has_no_true_slope_variance(self):
        result = simulate_once(
            n_participants=20,
            items_per_delay_per_half=4,
            scenario=SCENARIOS[0],
            seed=7,
        )
        self.assertAlmostEqual(result["true_slope_variance"], 0.0)
        self.assertGreaterEqual(result["deattenuated_slope_variance"], 0.0)

    def test_two_independent_halves_are_reported(self):
        result = simulate_once(
            n_participants=16,
            items_per_delay_per_half=4,
            scenario=SCENARIOS[2],
            seed=8,
        )
        self.assertIn("independent_half_slope_correlation", result)
        self.assertLessEqual(result["participants_with_both_halves_estimable"], 16)

    def test_invalid_design_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_once(n_participants=4)
        with self.assertRaises(ValueError):
            simulate_once(items_per_delay_per_half=1)
        with self.assertRaises(ValueError):
            simulate_once(delays_s=(0.5, 0.5, 2.0))

    def test_non_finite_delay_and_scenario_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_once(delays_s=(0.5, 1.0, float("nan")))
        with self.assertRaises(ValueError):
            simulate_once(scenario=Scenario("bad", slope_sd=float("inf")))
        with self.assertRaises(ValueError):
            simulate_once(scenario=Scenario("bad", slope_sd=-0.1))

    def test_extreme_missingness_returns_unavailable_diagnostics_cleanly(self):
        result = simulate_once(
            n_participants=12,
            items_per_delay_per_half=2,
            scenario=Scenario("near_all_missing", slope_sd=0.0, missing_rate=0.999),
            seed=12,
        )
        self.assertEqual(result["participants_with_both_halves_estimable"], 0)
        self.assertTrue(np.isnan(result["observed_slope_variance"]))
        self.assertTrue(np.isnan(result["deattenuated_slope_variance"]))


    def test_null_calibration_is_reproducible_and_uses_independent_streams(self):
        kwargs = {
            "n_participants": 12,
            "items_per_delay_per_half": 3,
            "calibration_repetitions": 20,
            "evaluation_repetitions": 20,
            "seed": 54321,
        }
        first = calibrate_null_threshold(**kwargs)
        second = calibrate_null_threshold(**kwargs)
        self.assertEqual(first, second)
        self.assertGreaterEqual(first["threshold"], 0.0)
        self.assertGreaterEqual(first["null_false_positive_rate"], 0.0)
        self.assertLessEqual(first["null_false_positive_rate"], 1.0)
        self.assertGreaterEqual(first["alternative_rejection_rate"], 0.0)
        self.assertLessEqual(first["alternative_rejection_rate"], 1.0)
        self.assertEqual(first["null_evaluation_repetitions"], 20)

    def test_null_calibration_reports_monte_carlo_uncertainty(self):
        result = calibrate_null_threshold(
            n_participants=12,
            items_per_delay_per_half=3,
            calibration_repetitions=20,
            evaluation_repetitions=20,
            seed=65432,
        )
        for key, estimate_key in (
            ("null_false_positive_rate_wilson_95_ci", "null_false_positive_rate"),
            ("alternative_rejection_rate_wilson_95_ci", "alternative_rejection_rate"),
        ):
            lower, upper = result[key]
            self.assertLessEqual(0.0, lower)
            self.assertLessEqual(lower, result[estimate_key])
            self.assertLessEqual(result[estimate_key], upper)
            self.assertLessEqual(upper, 1.0)

    def test_null_calibration_rejects_invalid_settings(self):
        with self.assertRaises(ValueError):
            calibrate_null_threshold(
                n_participants=12,
                items_per_delay_per_half=3,
                calibration_repetitions=10,
                evaluation_repetitions=20,
            )
        with self.assertRaises(ValueError):
            calibrate_null_threshold(
                n_participants=12,
                items_per_delay_per_half=3,
                alpha=0.0,
            )

    def test_slope_recovery_grid_covers_requested_design_cells(self):
        results = run_slope_recovery_grid(
            participant_counts=(12,),
            items_per_delay_values=(2, 3),
            slope_sds=(0.0, 0.5),
            repetitions=2,
            seed=101,
        )
        self.assertEqual(len(results), 4)
        self.assertEqual(
            {(r["n_participants"], r["items_per_delay_per_half"], r["true_slope_sd"])
             for r in results},
            {(12, 2, 0.0), (12, 2, 0.5), (12, 3, 0.0), (12, 3, 0.5)},
        )
        self.assertTrue(all(r["true_vs_estimated_slope_correlation_valid_repetitions"] <= 2
                            for r in results))

    def test_slope_recovery_grid_rejects_invalid_dimensions(self):
        with self.assertRaises(ValueError):
            run_slope_recovery_grid(repetitions=1)
        with self.assertRaises(ValueError):
            run_slope_recovery_grid(participant_counts=(4,), repetitions=2)
        with self.assertRaises(ValueError):
            run_slope_recovery_grid(slope_sds=(-0.1,), repetitions=2)

    def test_grid_reports_all_scenarios(self):
        results = run_grid(
            n_participants=12,
            items_per_delay_per_half=3,
            repetitions=2,
            seed=99,
            scenarios=(Scenario("tiny", slope_sd=0.0),),
        )
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["scenario"], "tiny")
        self.assertEqual(results[0]["repetitions"], 2)


if __name__ == "__main__":
    unittest.main()
