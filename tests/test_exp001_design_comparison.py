import unittest

from src.analysis.exp001_design_comparison import Scenario, evaluate, simulate_study


class Exp001ParallelSimulationTests(unittest.TestCase):
    def test_reproducible_single_study(self):
        s = Scenario(
            n_participants=12, episodes_per_participant=8, repetitions=20,
            randomization_permutations=49, bootstrap_repetitions=50, seed=7,
        )
        self.assertEqual(simulate_study(s, seed=99), simulate_study(s, seed=99))

    def test_evaluation_reproducible(self):
        s = Scenario(
            n_participants=12, episodes_per_participant=8, repetitions=30,
            randomization_permutations=49, bootstrap_repetitions=50, seed=11,
        )
        a = evaluate(s)
        b = evaluate(s)
        self.assertEqual(a["rejection_rate_among_estimable"], b["rejection_rate_among_estimable"])
        self.assertEqual(a["mean_estimate"], b["mean_estimate"])
        self.assertEqual(a["analysis_availability_rate"], 1.0)
        self.assertTrue(a["inference"]["matches_current_primary_analysis"])
        self.assertEqual(a["status"], "SYNTHETIC_SIMULATION_NOT_OBSERVED_DATA")

    def test_participant_is_analysis_unit(self):
        s = Scenario(
            n_participants=12, episodes_per_participant=8, repetitions=10,
            randomization_permutations=49, bootstrap_repetitions=50,
        )
        result = simulate_study(s, seed=3)
        self.assertTrue(result["estimable"])
        self.assertEqual(result["n_low"] + result["n_high"], s.n_participants)

    def test_inference_outputs_are_valid(self):
        s = Scenario(
            n_participants=12, episodes_per_participant=8,
            randomization_permutations=99, bootstrap_repetitions=100,
        )
        result = simulate_study(s, seed=123)
        self.assertGreaterEqual(result["p_value"], 1 / 100)
        self.assertLessEqual(result["p_value"], 1.0)
        self.assertLessEqual(result["ci_low"], result["ci_high"])

    def test_invalid_odd_participant_count_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(Scenario(n_participants=9))

    def test_non_finite_scenario_values_are_rejected(self):
        for field in ("participant_sd_logit", "item_sd_logit", "practice_logit_per_episode",
                      "episode_missing_rate", "differential_missingness", "adherence"):
            with self.subTest(field=field):
                with self.assertRaisesRegex(ValueError, "finite number"):
                    evaluate(Scenario(**{field: float("nan")}))
        with self.assertRaisesRegex(ValueError, "finite number"):
            evaluate(Scenario(participant_sd_logit=float("inf")))

    def test_non_integer_simulation_counts_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "must be an integer"):
            evaluate(Scenario(repetitions=2.5))

    def test_invalid_adherence_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(Scenario(adherence=1.5))

    def test_any_missing_outcome_matches_primary_analysis_refusal(self):
        s = Scenario(
            n_participants=12, episodes_per_participant=8,
            episode_missing_rate=0.25, repetitions=20,
            randomization_permutations=49, bootstrap_repetitions=50,
        )
        result = simulate_study(s, seed=3)
        self.assertFalse(result["estimable"])
        self.assertEqual(
            result["reason"],
            "missing_recall_outcomes_refused_by_current_primary_analysis",
        )

    def test_missingness_scenario_reports_analysis_availability(self):
        s = Scenario(
            n_participants=12, episodes_per_participant=8,
            episode_missing_rate=0.25, repetitions=30,
            randomization_permutations=49, bootstrap_repetitions=50,
        )
        result = evaluate(s)
        self.assertEqual(result["analysis_availability_rate"], 0.0)
        self.assertEqual(result["power_or_type1_error_among_estimable"], None)
        self.assertEqual(result["non_estimable_simulations"], s.repetitions)


if __name__ == "__main__":
    unittest.main()
