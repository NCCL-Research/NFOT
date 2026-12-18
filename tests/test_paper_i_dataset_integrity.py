import unittest
from pathlib import Path

import numpy as np
import pandas as pd


DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "data"
    / "bigp3bci"
    / "pooled_trials_full (1).csv"
)


class PaperIDerivedTableIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frame = pd.read_csv(DATA_PATH)

    def test_expected_table_dimensions_and_observed_participants(self):
        df = self.frame
        self.assertEqual(len(df), 444)
        self.assertEqual(df["file"].nunique(), 74)
        expected_subjects = (
            ["M_04", "M_05", "M_06"]
            + [f"M_{n:02d}" for n in range(9, 21)]
        )
        self.assertEqual(sorted(df["subject"].unique().tolist()), expected_subjects)

    def test_observed_incomplete_participant_block(self):
        counts = self.frame.groupby("subject").size().to_dict()
        self.assertEqual(counts["M_19"], 24)
        self.assertTrue(
            all(count == 30 for subject, count in counts.items() if subject != "M_19")
        )

    def test_stored_timestamp_arithmetic_and_flash_alias(self):
        df = self.frame
        self.assertTrue(
            np.allclose(
                df["tfb_s"].to_numpy() - df["t0_s"].to_numpy(),
                df["L_s"].to_numpy(),
                atol=1e-9,
                rtol=0,
            )
        )
        self.assertTrue(
            np.allclose(
                df["L_s"].to_numpy(),
                0.125 * df["n_flashes"].to_numpy(),
                atol=1e-10,
                rtol=0,
            )
        )

    def test_outcome_matches_stored_selected_and_target_fields(self):
        df = self.frame
        expected = (df["selected_cell"] == df["true_target"]).astype(int)
        self.assertTrue(np.array_equal(df["Y"].to_numpy(), expected.to_numpy()))
        self.assertEqual(df["Y"].value_counts().to_dict(), {1: 368, 0: 76})

    def test_duplicate_file_trial_keys_are_absent(self):
        self.assertFalse(self.frame.duplicated(["file", "trial"]).any())

    def test_descriptive_values_and_histogram_bins(self):
        interval = self.frame["L_s"].to_numpy(dtype=float)
        self.assertAlmostEqual(float(interval.mean()), 7.060247747747748, places=12)
        self.assertAlmostEqual(float(interval.std(ddof=1)), 3.320901680959535, places=12)
        self.assertAlmostEqual(float(np.median(interval)), 6.125, places=12)
        self.assertEqual(float(interval.min()), 1.875)
        self.assertEqual(float(interval.max()), 15.0)

        # NumPy includes the rightmost value (15 s) in the final bin.
        bins = np.histogram(interval, bins=np.arange(1.0, 16.0, 1.0))[0]
        expected = np.array([1, 12, 64, 61, 67, 61, 45, 25, 19, 23, 20, 8, 9, 29])
        np.testing.assert_array_equal(bins, expected)
        self.assertEqual(int(bins.sum()), 444)


if __name__ == "__main__":
    unittest.main()
