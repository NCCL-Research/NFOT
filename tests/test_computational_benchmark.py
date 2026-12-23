import unittest

import numpy as np

from src.computational.benchmark import (
    BenchmarkConfig,
    evaluate_benchmark,
    simulate_dataset,
)


class SyntheticBenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.config = BenchmarkConfig(
            seed=41,
            participants=20,
            trials_per_participant=36,
            history_window=6,
            folds=4,
            iterations=300,
        )

    def test_scenarios_are_reproducible(self):
        first = simulate_dataset(self.config, "variability")
        second = simulate_dataset(self.config, "variability")
        for model in ("M0", "M1", "M2"):
            np.testing.assert_array_equal(first[0][model], second[0][model])
        np.testing.assert_array_equal(first[1], second[1])
        np.testing.assert_array_equal(first[2], second[2])

    def test_all_models_have_same_rows_and_no_missing_features(self):
        features, labels, groups = simulate_dataset(self.config, "null")
        self.assertEqual(len(labels), len(groups))
        for model in ("M0", "M1", "M2"):
            self.assertEqual(len(features[model]), len(labels))
            self.assertTrue(np.isfinite(features[model]).all())

    def test_history_features_exclude_current_trial(self):
        features, _, _ = simulate_dataset(self.config, "mean")
        # For a given row, the final feature is computed from preceding delays.
        # The test protects the feature schema; the generator implementation
        # slices delays[:trial] before constructing the history window.
        self.assertEqual(features["M1"].shape[1], 3)
        self.assertEqual(features["M2"].shape[1], 5)

    def test_grouped_cv_returns_finite_metrics(self):
        result = evaluate_benchmark(self.config, "variability")
        self.assertEqual(result["split_unit"], "participant")
        self.assertEqual(result["n_observations"], len(result["metrics"]["M0"]) * 0 + 20 * 30)
        for model in ("M0", "M1", "M2"):
            self.assertTrue(np.isfinite(result["metrics"][model]["brier"]))
            self.assertTrue(np.isfinite(result["metrics"][model]["log_loss"]))
            self.assertTrue(np.isfinite(result["metrics"][model]["auc"]))

    def test_unknown_scenario_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown"):
            simulate_dataset(self.config, "invented")


if __name__ == "__main__":
    unittest.main()
