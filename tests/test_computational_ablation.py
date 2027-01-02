import unittest

import numpy as np

from src.computational.ablation import (
    ABLATION_FEATURES,
    _ablation_matrices,
    evaluate_ablation,
    run_ablation_suite,
    summarize_ablation,
)
from src.computational.benchmark import BenchmarkConfig, simulate_dataset


class FeatureAblationTests(unittest.TestCase):
    def setUp(self):
        self.config = BenchmarkConfig(
            seed=71,
            participants=20,
            trials_per_participant=36,
            history_window=6,
            folds=4,
            iterations=300,
        )

    def test_ablation_models_are_nested_and_use_expected_columns(self):
        features, _, _ = simulate_dataset(self.config, "variability")
        matrices = _ablation_matrices(features)
        np.testing.assert_array_equal(matrices["M0"], features["M0"])
        np.testing.assert_array_equal(matrices["M1_MEAN"], features["M1"])
        np.testing.assert_array_equal(matrices["M2_SD"], features["M2"][:, :4])
        np.testing.assert_array_equal(matrices["M2_LAG1"], features["M2"][:, [0, 1, 2, 4]])
        np.testing.assert_array_equal(matrices["M2_FULL"], features["M2"])
        self.assertEqual(set(matrices), set(ABLATION_FEATURES))

    def test_all_models_share_identical_rows_and_grouped_split(self):
        result = evaluate_ablation(self.config, "sequence")
        self.assertEqual(result["split_unit"], "participant")
        self.assertEqual(result["n_observations"], 20 * 30)
        self.assertEqual(set(result["metrics"]), set(ABLATION_FEATURES))
        for metrics in result["metrics"].values():
            self.assertTrue(np.isfinite(metrics["auc"]))
            self.assertTrue(np.isfinite(metrics["brier"]))
            self.assertTrue(np.isfinite(metrics["log_loss"]))

    def test_suite_and_summary_cover_all_scenarios(self):
        records = run_ablation_suite(self.config, replicates=2)
        self.assertEqual(len(records), 8)
        self.assertEqual({r["seed"] for r in records}, {71, 72})
        summary = summarize_ablation(records)
        self.assertEqual(summary["n_runs"], 8)
        for scenario in ("null", "mean", "variability", "sequence"):
            self.assertIn("M2_SD", summary["summary"][scenario])
            self.assertIn("M2_LAG1", summary["summary"][scenario])
            self.assertIn("M2_FULL", summary["summary"][scenario])
            self.assertIn(
                "paired_deltas_vs_M1_MEAN",
                summary["summary"][scenario],
            )


if __name__ == "__main__":
    unittest.main()
