import unittest

from src.analysis.exp001_design_comparison import Scenario, evaluate, simulate_study


class Exp001ParallelSimulationTests(unittest.TestCase):
    def test_reproducible_single_study(self):
        s = Scenario(n_participants=12, episodes_per_participant=8, repetitions=20, seed=7)
        self.assertEqual(simulate_study(s, seed=99), simulate_study(s, seed=99))

    def test_evaluation_reproducible(self):
        s = Scenario(n_participants=12, episodes_per_participant=8, repetitions=30, seed=11)
        a = evaluate(s)
        b = evaluate(s)
        self.assertEqual(a["rejection_rate"], b["rejection_rate"])
        self.assertEqual(a["mean_estimate"], b["mean_estimate"])
        self.assertEqual(a["status"], "SYNTHETIC_SIMULATION_NOT_OBSERVED_DATA")

    def test_participant_is_analysis_unit(self):
        s = Scenario(n_participants=12, episodes_per_participant=8, repetitions=10)
        result = simulate_study(s, seed=3)
        self.assertTrue(result["estimable"])
        self.assertLessEqual(result["n_low"] + result["n_high"], s.n_participants)

    def test_invalid_odd_participant_count_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(Scenario(n_participants=9))

    def test_invalid_adherence_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(Scenario(adherence=1.5))


if __name__ == "__main__":
    unittest.main()
