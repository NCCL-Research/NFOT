import tempfile
import unittest
from pathlib import Path

import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "analysis"))
from prospective_analysis import analyze, load_trials, participant_effects


def synthetic_trials():
    rows = []
    outcomes = {
        "P01": {"low_spread": [0, 0, 1, 1], "high_spread": [1, 1, 1, 1]},
        "P02": {"low_spread": [0, 1, 0, 1], "high_spread": [0, 1, 1, 1]},
    }
    episode = 0
    for participant, conditions in outcomes.items():
        for block in ("B1", "B2"):
            for condition in ("low_spread", "high_spread"):
                for j in range(2):
                    rows.append({
                        "participant_id": participant,
                        "block_id": block,
                        "episode_id": f"E{episode:03d}",
                        "assigned_condition": condition,
                        "assigned_delay_s": (
                            [1.9, 2.1][j] if condition == "low_spread"
                            else [0.5, 3.5][j]
                        ),
                        "feedback_delay_s": (
                            [1.9, 2.1][j] if condition == "low_spread"
                            else [0.5, 3.5][j]
                        ),
                        "feedback_duration_s": 0.5,
                        "recall_correct": conditions[condition][(0 if block == "B1" else 2) + j],
                    })
                    episode += 1
    return pd.DataFrame(rows)


class ProspectiveAnalysisTests(unittest.TestCase):
    def test_participant_equal_weighting(self):
        df = synthetic_trials()
        labels = (df["assigned_condition"] == "high_spread").to_numpy(dtype=int)
        effects = participant_effects(df, labels)
        self.assertEqual(len(effects), 2)
        self.assertAlmostEqual(float(effects.mean()), 0.375)

    def test_analysis_is_reproducible(self):
        df = synthetic_trials()
        first = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        second = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        self.assertEqual(first["estimate"], second["estimate"])
        self.assertEqual(
            first["randomization_test"]["randomization_p_two_sided"],
            second["randomization_test"]["randomization_p_two_sided"],
        )
        self.assertEqual(first["participant_bootstrap_ci95"], second["participant_bootstrap_ci95"])

    def test_randomization_test_handles_non_default_dataframe_index(self):
        df = synthetic_trials()
        baseline = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        df.index = range(100, 100 + len(df))
        reindexed = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        self.assertEqual(baseline["estimate"], reindexed["estimate"])
        self.assertEqual(
            baseline["randomization_test"]["randomization_p_two_sided"],
            reindexed["randomization_test"]["randomization_p_two_sided"],
        )


    def test_analysis_reports_assigned_and_achieved_delay_separately(self):
        result = analyze(synthetic_trials(), n_permutations=250, seed=31, n_bootstrap=300)
        summaries = {
            row["assigned_condition"]: row
            for row in result["condition_summary"]
        }
        for condition in ("low_spread", "high_spread"):
            self.assertAlmostEqual(summaries[condition]["mean_assigned_delay_s"], 2.0)
            self.assertAlmostEqual(summaries[condition]["mean_achieved_delay_s"], 2.0)
            self.assertAlmostEqual(summaries[condition]["mean_absolute_assignment_error_s"], 0.0)

    def test_loader_rejects_unbalanced_randomization_block(self):
        df = synthetic_trials()
        df = df.drop(df[(df["participant_id"] == "P01") &
                        (df["block_id"] == "B1") &
                        (df["assigned_condition"] == "high_spread")].index[0])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            df.to_csv(path, index=False)
            with self.assertRaises(ValueError):
                load_trials(path)


    def test_loader_rejects_assigned_delay_outside_condition_schedule(self):
        df = synthetic_trials()
        mask = (
            (df["participant_id"] == "P01")
            & (df["block_id"] == "B1")
            & (df["assigned_condition"] == "high_spread")
        )
        df.loc[mask.idxmax(), "assigned_delay_s"] = 1.9
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            df.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "must use only"):
                load_trials(path)

    def test_loader_rejects_unbalanced_assigned_delay_values(self):
        df = synthetic_trials()
        mask = (
            (df["participant_id"] == "P01")
            & (df["block_id"] == "B1")
            & (df["assigned_condition"] == "low_spread")
        )
        first_index = df.index[mask][0]
        df.loc[first_index, "assigned_delay_s"] = 2.1
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            df.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "must use both assigned delays"):
                load_trials(path)

    def test_loader_accepts_balanced_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            synthetic_trials().to_csv(path, index=False)
            loaded = load_trials(path)
            self.assertEqual(len(loaded), 16)
            self.assertEqual(loaded["participant_id"].nunique(), 2)


if __name__ == "__main__":
    unittest.main()
