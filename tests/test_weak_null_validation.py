import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "analysis"))
from weak_null_validation import (
    simulate_heterogeneity_grid,
    simulate_null_calibration,
)


class WeakNullValidationTests(unittest.TestCase):
    def test_reproducible_for_fixed_seed(self):
        args = dict(
            n_participants=12,
            trials_per_participant=8,
            n_simulations=100,
            n_permutations=99,
            heterogeneity=0.5,
            seed=17,
        )
        self.assertEqual(
            simulate_null_calibration(**args),
            simulate_null_calibration(**args),
        )

    def test_distinguishes_sharp_and_weak_null_scenarios(self):
        common = dict(
            n_participants=12,
            trials_per_participant=8,
            n_simulations=100,
            n_permutations=99,
            seed=18,
        )
        sharp = simulate_null_calibration(heterogeneity=0.0, **common)
        weak = simulate_null_calibration(heterogeneity=0.7, **common)
        self.assertEqual(sharp["null_structure"], "sharp_null")
        self.assertEqual(
            weak["null_structure"], "zero_average_effect_with_heterogeneity"
        )
        self.assertEqual(weak["mean_individual_treatment_effect_within_each_study"], 0.0)
        for result in (sharp, weak):
            self.assertGreaterEqual(
                result["unstudentized_difference_rejection_rate"], 0.0
            )
            self.assertLessEqual(
                result["unstudentized_difference_rejection_rate"], 1.0
            )
            self.assertGreaterEqual(
                result["studentized_welch_statistic_rejection_rate"], 0.0
            )
            self.assertLessEqual(
                result["studentized_welch_statistic_rejection_rate"], 1.0
            )

    def test_heterogeneity_grid_is_reproducible_and_complete(self):
        args = dict(
            heterogeneity_levels=(0.0, 0.5, 1.0),
            n_participants=12,
            trials_per_participant=8,
            n_simulations=100,
            n_permutations=99,
            seed=31,
        )
        first = simulate_heterogeneity_grid(**args)
        second = simulate_heterogeneity_grid(**args)
        self.assertEqual(first, second)
        self.assertEqual(first["scenario_count"], 3)
        self.assertEqual(
            [row["heterogeneity_parameter"] for row in first["scenarios"]],
            [0.0, 0.5, 1.0],
        )
        self.assertEqual(first["scenarios"][0]["null_structure"], "sharp_null")
        self.assertEqual(
            first["scenarios"][1]["null_structure"],
            "zero_average_effect_with_heterogeneity",
        )

    def test_rejects_invalid_design_inputs(self):
        with self.assertRaisesRegex(ValueError, "even and >= 8"):
            simulate_null_calibration(n_participants=9)
        with self.assertRaisesRegex(ValueError, "heterogeneity"):
            simulate_null_calibration(heterogeneity=1.5)

    def test_rejects_invalid_grid(self):
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            simulate_heterogeneity_grid(heterogeneity_levels=())
        with self.assertRaisesRegex(ValueError, "must be unique"):
            simulate_heterogeneity_grid(heterogeneity_levels=(0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
