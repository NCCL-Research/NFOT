import unittest
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "analysis"))
from extract import ExtractionConfig, ExtractionError, extract_trials_from_frame


class EventExtractionTimebaseTests(unittest.TestCase):
    def test_event_row_indices_use_explicit_sample_period(self):
        frame = pd.DataFrame({
            "PhaseInSequence": [1, 2, 2, 2, 2, 3, 3, 0],
            "StimulusBegin":   [0, 0, 1, 0, 0, 0, 1, 0],
            "DisplayResult":   [0, 0, 0, 0, 0, 0, 1, 0],
            "CurrentTarget":   [0, 9, 9, 9, 9, 9, 9, 0],
            "SelectedTarget":  [0, 0, 0, 0, 0, 0, 9, 0],
        })
        result = extract_trials_from_frame(
            frame,
            ExtractionConfig(sample_period_s=1 / 256),
            source_name="M_01_SE001_ADdiff_Test01.csv",
        )
        self.assertEqual(len(result), 1)
        row = result.iloc[0]
        self.assertEqual(row["source_t0_row"], 2)
        self.assertEqual(row["source_tfb_row"], 6)
        self.assertAlmostEqual(row["t0_s"], 2 / 256)
        self.assertAlmostEqual(row["tfb_s"], 6 / 256)
        self.assertAlmostEqual(row["L_s"], 4 / 256)
        self.assertEqual(row["Y"], 1)

    def test_first_flash_is_start_when_phase_two_contains_multiple_stimulus_edges(self):
        frame = pd.DataFrame({
            "PhaseInSequence": [1, 2, 2, 2, 2, 2, 2, 3, 3, 0],
            "StimulusBegin":   [0, 0, 1, 0, 1, 0, 1, 0, 0, 0],
            "DisplayResult":   [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
            "CurrentTarget":   [0, 9, 9, 9, 9, 9, 9, 9, 9, 0],
            "SelectedTarget":  [0, 0, 0, 0, 0, 0, 0, 0, 9, 0],
        })
        result = extract_trials_from_frame(
            frame, ExtractionConfig(sample_period_s=0.1)
        )
        self.assertEqual(len(result), 1)
        self.assertEqual(int(result.iloc[0]["source_t0_row"]), 2)
        self.assertEqual(int(result.iloc[0]["source_tfb_row"]), 8)
        self.assertAlmostEqual(float(result.iloc[0]["L_s"]), 0.6)

    def test_multiple_phase_two_blocks_before_feedback_are_rejected(self):
        frame = pd.DataFrame({
            "PhaseInSequence": [1, 2, 2, 3, 3, 2, 2, 1, 2, 2, 3, 3, 0],
            "StimulusBegin":   [0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0],
            "DisplayResult":   [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
            "CurrentTarget":   [0, 9, 9, 9, 9, 9, 9, 0, 9, 9, 9, 9, 0],
            "SelectedTarget":  [0, 0, 0, 0, 9, 0, 0, 0, 0, 0, 9, 9, 0],
        })
        with self.assertRaisesRegex(ExtractionError, "multiple preceding Phase-2 blocks"):
            extract_trials_from_frame(frame, ExtractionConfig(sample_period_s=0.1))

    def test_invalid_sample_period_is_rejected(self):
        for value in (0, -0.01, float("nan"), float("inf")):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "sample_period_s"):
                    ExtractionConfig(sample_period_s=value)

    def test_sample_period_is_required(self):
        with self.assertRaises(TypeError):
            ExtractionConfig()


if __name__ == "__main__":
    unittest.main()
