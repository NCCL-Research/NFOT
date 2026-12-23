import unittest

from src.computational.sensitivity import (
    run_sensitivity_grid,
    summarize_sensitivity,
)


class SensitivityGridTests(unittest.TestCase):
    def test_grid_dimensions_and_summary_are_consistent(self):
        records = run_sensitivity_grid(
            base_seed=7,
            participant_counts=(10,),
            effect_sizes=(0.5,),
            history_windows=(3,),
            replicates=2,
            iterations=80,
        )
        self.assertEqual(len(records), 8)  # 1 cell x 2 seeds x 4 scenarios
        summary = summarize_sensitivity(records)
        self.assertEqual(summary["n_runs"], 8)
        self.assertEqual(summary["n_grid_cells"], 4)
        for cell in summary["summary"]:
            self.assertEqual(cell["replicates"], 2)
            self.assertIn("M2_minus_M0", cell["paired_deltas"])

    def test_repeated_run_is_deterministic(self):
        kwargs = dict(
            base_seed=19,
            participant_counts=(10,),
            effect_sizes=(0.4,),
            history_windows=(3,),
            replicates=1,
            iterations=60,
        )
        first = run_sensitivity_grid(**kwargs)
        second = run_sensitivity_grid(**kwargs)
        self.assertEqual(first, second)

    def test_invalid_dimensions_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-empty"):
            run_sensitivity_grid(participant_counts=(), replicates=1)
        with self.assertRaisesRegex(ValueError, "at least three"):
            run_sensitivity_grid(history_windows=(2,), replicates=1)


if __name__ == "__main__":
    unittest.main()
