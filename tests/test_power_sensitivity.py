import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "analysis"))
from power_sensitivity import simulate_power


class PowerSensitivityTests(unittest.TestCase):
    def test_reproducible_for_fixed_seed(self):
        args = dict(
            n_participants=20,
            trials_per_participant=12,
            baseline_recall=0.7,
            target_risk_difference=0.08,
            participant_intercept_sd=0.4,
            participant_treatment_sd=0.2,
            n_simulations=250,
            n_permutations=199,
            seed=91,
        )
        self.assertEqual(simulate_power(**args), simulate_power(**args))

    def test_reports_parallel_design_and_monte_carlo_error(self):
        result = simulate_power(
            n_participants=16,
            trials_per_participant=10,
            baseline_recall=0.6,
            target_risk_difference=0.08,
            n_simulations=200,
            n_permutations=199,
            seed=92,
        )
        self.assertEqual(
            result["design"], "participant_randomized_1_to_1_parallel_groups"
        )
        self.assertEqual(
            result["analysis"], "participant_level_two_sided_randomization_test"
        )
        self.assertEqual(result["trials_per_delay_value_per_participant"], 5)
        self.assertTrue(result["within_participant_delay_balance_verified"])
        self.assertAlmostEqual(result["mean_assigned_delay_s"], 2.0)
        self.assertEqual(result["n_simulations"], 200)
        self.assertEqual(result["n_permutations_per_simulation"], 199)
        self.assertIsNone(result["estimated_type_i_error"])
        self.assertGreaterEqual(result["estimated_power"], 0)
        self.assertLessEqual(result["estimated_power"], 1)
        self.assertGreaterEqual(result["monte_carlo_se"], 0)
        self.assertAlmostEqual(
            result["achieved_marginal_baseline_recall_in_calibration"], 0.6, places=5
        )
        self.assertAlmostEqual(
            result["achieved_marginal_risk_difference_in_calibration"], 0.08, places=5
        )

    def test_null_scenario_type_i_error_across_baseline_grid(self):
        for index, baseline in enumerate((0.5, 0.7, 0.85)):
            result = simulate_power(
                n_participants=20,
                trials_per_participant=20,
                baseline_recall=baseline,
                target_risk_difference=0.0,
                participant_intercept_sd=0.5,
                participant_treatment_sd=0.25,
                n_simulations=700,
                n_permutations=199,
                seed=2026 + index,
            )
            self.assertIsNone(result["estimated_power"])
            self.assertEqual(
                result["estimated_type_i_error"], result["estimated_rejection_rate"]
            )
            # Broad tolerance accommodates Monte Carlo uncertainty; this is
            # a smoke test, not proof of calibration for every scenario.
            self.assertLess(result["estimated_type_i_error"], 0.10)

    def test_known_positive_effect_has_high_rejection_rate(self):
        result = simulate_power(
            n_participants=24,
            trials_per_participant=30,
            baseline_recall=0.6,
            target_risk_difference=0.3,
            participant_intercept_sd=0.3,
            participant_treatment_sd=0.1,
            n_simulations=400,
            n_permutations=199,
            seed=2027,
        )
        self.assertGreater(result["estimated_power"], 0.75)

    def test_negative_effect_is_supported(self):
        result = simulate_power(
            n_participants=12,
            trials_per_participant=10,
            baseline_recall=0.7,
            target_risk_difference=-0.05,
            n_simulations=150,
            n_permutations=99,
            seed=93,
        )
        self.assertEqual(result["target_marginal_risk_difference_assumption"], -0.05)
        self.assertIsNotNone(result["estimated_power"])

    def test_rejects_odd_participant_or_trial_counts(self):
        common = dict(
            baseline_recall=0.7,
            target_risk_difference=0.05,
            n_simulations=100,
            n_permutations=99,
        )
        with self.assertRaisesRegex(ValueError, "even integer"):
            simulate_power(n_participants=15, trials_per_participant=10, **common)
        with self.assertRaisesRegex(ValueError, "even integer"):
            simulate_power(n_participants=16, trials_per_participant=9, **common)

    def test_rejects_impossible_baseline_effect_combination(self):
        with self.assertRaises(ValueError):
            simulate_power(
                n_participants=16,
                trials_per_participant=10,
                baseline_recall=0.95,
                target_risk_difference=0.1,
                n_simulations=100,
                n_permutations=99,
            )


if __name__ == "__main__":
    unittest.main()
