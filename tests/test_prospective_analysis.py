import tempfile
import unittest
from pathlib import Path

import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "analysis"))
from prospective_analysis import analyze, load_trials, participant_means


def synthetic_trials():
    rows = []
    groups = {
        "P01": ("low_spread", [0, 1, 0, 1]),
        "P02": ("low_spread", [0, 0, 1, 1]),
        "P03": ("high_spread", [1, 1, 1, 1]),
        "P04": ("high_spread", [0, 1, 1, 1]),
    }
    for participant, (condition, outcomes) in groups.items():
        delays = [1.9, 2.1, 1.9, 2.1] if condition == "low_spread" else [0.5, 3.5, 0.5, 3.5]
        for i, (delay, outcome) in enumerate(zip(delays, outcomes)):
            rows.append({
                "participant_id": participant,
                "episode_id": f"E{i:02d}",
                "assigned_condition": condition,
                "assigned_delay_s": delay,
                "feedback_delay_s": delay,
                "feedback_duration_s": 0.5,
                "recall_correct": outcome,
            })
    return pd.DataFrame(rows)


class ProspectiveAnalysisTests(unittest.TestCase):
    def test_participant_is_analysis_unit_and_equal_weighted(self):
        participants = participant_means(synthetic_trials())
        self.assertEqual(len(participants), 4)
        result = analyze(synthetic_trials(), n_permutations=250, seed=17, n_bootstrap=300)
        self.assertAlmostEqual(result["estimate"], 0.375)
        self.assertEqual(result["design"], "participant_randomized_1_to_1_parallel_groups")
        self.assertEqual(result["manipulated_interval"], "response_commitment_to_feedback_presentation_onset")
        self.assertFalse(result["historical_wbg_operationalized"])
        self.assertIn("response-commitment-to-feedback-onset", result["achieved_delay_definition"])

    def test_analysis_is_reproducible(self):
        df = synthetic_trials()
        a = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        b = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        self.assertEqual(a["estimate"], b["estimate"])
        self.assertEqual(a["randomization_test"], b["randomization_test"])
        self.assertEqual(a["participant_bootstrap_ci95"], b["participant_bootstrap_ci95"])

    def test_non_default_dataframe_index(self):
        df = synthetic_trials()
        a = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        df.index = range(100, 100 + len(df))
        b = analyze(df, n_permutations=250, seed=17, n_bootstrap=300)
        self.assertEqual(a["estimate"], b["estimate"])

    def test_assigned_and_achieved_delay_reported_separately(self):
        df = synthetic_trials()
        df["feedback_delay_s"] += 0.01
        result = analyze(df, n_permutations=250, seed=31, n_bootstrap=300)
        rows = {x["assigned_condition"]: x for x in result["condition_summary"]}
        for condition in ("low_spread", "high_spread"):
            self.assertAlmostEqual(rows[condition]["mean_assigned_delay_s"], 2.0)
            self.assertAlmostEqual(rows[condition]["mean_absolute_assignment_error_s"], 0.01)

    def test_loader_rejects_participant_assigned_to_both_groups(self):
        df = synthetic_trials()
        first_p01_row = df.index[df["participant_id"] == "P01"][0]
        df.loc[first_p01_row, "assigned_condition"] = "high_spread"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            df.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "exactly one"):
                load_trials(path)

    def test_loader_rejects_unbalanced_participant_allocation(self):
        df = synthetic_trials()
        df.loc[df["participant_id"] == "P04", "assigned_condition"] = "low_spread"
        df.loc[df["participant_id"] == "P04", "assigned_delay_s"] = [1.9, 2.1, 1.9, 2.1]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            df.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "1:1"):
                load_trials(path)

    def test_loader_rejects_unbalanced_within_participant_delay_values(self):
        df = synthetic_trials()
        df.loc[(df["participant_id"] == "P01") & (df["episode_id"] == "E00"), "assigned_delay_s"] = 2.1
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trials.csv"
            df.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "balanced"):
                load_trials(path)

    def test_primary_analysis_refuses_missing_recall_outcomes(self):
        df = synthetic_trials()
        df.loc[0, "recall_correct"] = float("nan")
        with self.assertRaisesRegex(ValueError, "complete recall outcomes"):
            analyze(df, n_permutations=100, n_bootstrap=100)


if __name__ == "__main__":
    unittest.main()
