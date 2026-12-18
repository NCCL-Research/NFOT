import sys
import unittest
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src" / "analysis"))

from statistical_audit import (  # noqa: E402
    between_participant_model,
    load,
    within_participant_model,
)
from identifiability_audit import audit_identifiability  # noqa: E402


CSV_PATH = REPO / "src" / "data" / "bigp3bci" / "pooled_trials_full (1).csv"


class PaperIStatisticalReproductionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frame = load(CSV_PATH)

    def test_within_participant_clustered_model_reproduces_reported_values(self):
        result = within_participant_model(self.frame, "committed Paper I table")
        self.assertEqual(result["n_obs"], 444)
        self.assertEqual(result["n_clusters"], 15)
        self.assertAlmostEqual(
            result["coefficient_for_centred_L"], -0.016333198562176795, places=12
        )
        self.assertAlmostEqual(
            result["cluster_robust_se"], 0.010080063378167517, places=12
        )
        self.assertEqual(result["df_clusters_minus_1"], 14)
        self.assertAlmostEqual(
            result["ci95_exploratory"][0], -0.03795278430885879, places=12
        )
        self.assertAlmostEqual(
            result["ci95_exploratory"][1], 0.005286387184505196, places=12
        )

    def test_between_participant_regression_reproduces_reported_estimate(self):
        result = between_participant_model(self.frame)
        self.assertEqual(result["n_participants"], 15)
        self.assertAlmostEqual(result["slope"], -0.04796649244050662, places=12)
        self.assertAlmostEqual(result["r"], -0.7585837382219855, places=12)

    def test_interval_and_flash_count_are_not_separately_identifiable(self):
        result = audit_identifiability(self.frame)
        self.assertEqual(result["status"], "PERFECT_LINEAR_ALIASING")
        self.assertEqual(
            result["design_identifiability"]["rank_of_[intercept_delay_flash_count]"],
            2,
        )
        self.assertFalse(
            result["design_identifiability"][
                "separate_delay_and_flash_coefficients_estimable"
            ]
        )


if __name__ == "__main__":
    unittest.main()
