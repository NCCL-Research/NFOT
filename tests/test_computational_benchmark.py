import unittest

import numpy as np

from src.computational.benchmark import (
    BenchmarkConfig,
    evaluate_benchmark,
    simulate_dataset,
    run_benchmark_suite,
    summarize_replicates,
    _past_delay_features,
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

    def test_history_features_exclude_current_and_future_delays(self):
        delays_a = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
        delays_b = np.array([1.0, 2.0, 3.0, 40.0, 50.0, 60.0])
        features_a = _past_delay_features(delays_a, current_index=3, window=3)
        features_b = _past_delay_features(delays_b, current_index=3, window=3)
        self.assertEqual(features_a, features_b)

    def test_grouped_cv_returns_finite_metrics(self):
        result = evaluate_benchmark(self.config, "variability")
        self.assertEqual(result["split_unit"], "participant")
        self.assertEqual(result["n_observations"], len(result["metrics"]["M0"]) * 0 + 20 * 30)
        for model in ("M0", "M1", "M2"):
            self.assertTrue(np.isfinite(result["metrics"][model]["brier"]))
            self.assertTrue(np.isfinite(result["metrics"][model]["log_loss"]))
            self.assertTrue(np.isfinite(result["metrics"][model]["auc"]))

    def test_replicates_use_distinct_seeds_and_summarize(self):
        results = run_benchmark_suite(self.config, replicates=2)
        self.assertEqual(len(results), 8)
        self.assertEqual({item["seed"] for item in results}, {41, 42})
        summary = summarize_replicates(results)
        self.assertEqual(summary["null"]["M0"]["auc"]["n_seeds"], 2)
        self.assertTrue(np.isfinite(summary["variability"]["M2"]["brier"]["mean"]))

    def test_delay_schedules_preserve_the_matched_mean_design(self):
        # Both variability regimes must be centered on the same target mean.
        valid = BenchmarkConfig(
            target_mean_delay=3.0,
            low_delay=2.9,
            high_delay=3.1,
            high_variability_low=1.0,
            high_variability_high=5.0,
        )
        valid.validate()

        with self.assertRaisesRegex(ValueError, "low-variability.*centered"):
            BenchmarkConfig(high_delay=2.2).validate()

        with self.assertRaisesRegex(ValueError, "high-variability.*centered"):
            BenchmarkConfig(high_variability_high=3.7).validate()

    def test_delay_schedules_require_finite_positive_ordered_values(self):
        with self.assertRaisesRegex(ValueError, "finite"):
            BenchmarkConfig(high_delay=float("inf")).validate()
        with self.assertRaisesRegex(ValueError, "positive"):
            BenchmarkConfig(low_delay=0.0).validate()
        with self.assertRaisesRegex(ValueError, "low_delay must be less"):
            BenchmarkConfig(low_delay=2.1, high_delay=1.9).validate()
        with self.assertRaisesRegex(ValueError, "high_variability_low must be"):
            BenchmarkConfig(
                high_variability_low=3.5,
                high_variability_high=0.5,
            ).validate()

    def test_unknown_scenario_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown"):
            simulate_dataset(self.config, "invented")


if __name__ == "__main__":
    unittest.main()
