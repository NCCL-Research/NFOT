import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "analysis"))
from power_sensitivity import simulate_power


class PowerSensitivityTests(unittest.TestCase):
    def test_reproducible_for_fixed_seed(self):
        args = dict(
            n_participants=20,
            trials_per_condition=12,
            baseline_recall=0.7,
            target_risk_difference=0.1,
            participant_intercept_sd=0.4,
            participant_treatment_sd=0.2,
            n_simulations=300,
            seed=91,
        )
        first = simulate_power(**args)
        second = simulate_power(**args)
        self.assertEqual(first, second)

    def test_reports_assumptions_and_monte_carlo_error(self):
        result = simulate_power(
            n_participants=16,
            trials_per_condition=10,
            baseline_recall=0.6,
            target_risk_difference=0.08,
            n_simulations=300,
            seed=92,
        )
        self.assertEqual(result["n_participants"], 16)
        self.assertEqual(result["n_simulations"], 300)
        self.assertGreaterEqual(result["estimated_power"], 0)
        self.assertLessEqual(result["estimated_power"], 1)
        self.assertGreaterEqual(result["monte_carlo_se"], 0)
        self.assertAlmostEqual(
            result["achieved_marginal_baseline_recall_in_calibration"], 0.6, places=6
        )
        self.assertAlmostEqual(
            result["achieved_marginal_risk_difference_in_calibration"], 0.08, places=6
        )

    def test_rejects_impossible_baseline_effect_combination(self):
        with self.assertRaises(ValueError):
            simulate_power(
                n_participants=16,
                trials_per_condition=10,
                baseline_recall=0.95,
                target_risk_difference=0.1,
                n_simulations=300,
            )


if __name__ == "__main__":
    unittest.main()
