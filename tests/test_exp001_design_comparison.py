import unittest
from itertools import combinations

import numpy as np

from src.analysis.exp001_design_comparison import (
    Scenario,
    _participant_randomization_p,
    evaluate,
    exact_participant_randomization_p,
    _participant_bootstrap_ci,
    simulate_study,
)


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


    def test_null_calibration_across_baselines_and_participant_counts(self):
        # Under the sharp null, participant-label randomization should remain
        # calibrated despite baseline-rate and participant-heterogeneity changes.
        scenarios = (
            (12, 0.35, 0.45, 0.20),
            (20, 0.65, 0.70, 0.35),
            (30, 0.85, 0.90, 0.45),
        )
        for index, (n, baseline, participant_sd, item_sd) in enumerate(scenarios):
            with self.subTest(n_participants=n, baseline_recall=baseline):
                result = evaluate(Scenario(
                    n_participants=n,
                    episodes_per_participant=24,
                    baseline_recall=baseline,
                    treatment_risk_difference=0.0,
                    participant_sd_logit=participant_sd,
                    item_sd_logit=item_sd,
                    repetitions=500,
                    randomization_permutations=199,
                    bootstrap_repetitions=200,
                    seed=8100 + index,
                ))
                rate = result["rejection_rate_among_estimable"]
                self.assertIsNotNone(rate)
                # A deliberately broad Monte Carlo guard, not proof of exact
                # calibration in every population or sample-size regime.
                self.assertLess(rate, 0.12)
                self.assertEqual(result["analysis_availability_rate"], 1.0)

    def test_null_calibration_with_practice_trends_and_episode_counts(self):
        scenarios = (
            (8, -0.01, 0.0, 0.0),
            (20, 0.00, 0.5, 0.2),
            (40, 0.02, 0.8, 0.4),
        )
        for index, (episodes, practice, participant_sd, item_sd) in enumerate(scenarios):
            with self.subTest(
                episodes_per_participant=episodes,
                practice_logit_per_episode=practice,
            ):
                result = evaluate(Scenario(
                    n_participants=20,
                    episodes_per_participant=episodes,
                    baseline_recall=0.60,
                    treatment_risk_difference=0.0,
                    participant_sd_logit=participant_sd,
                    item_sd_logit=item_sd,
                    practice_logit_per_episode=practice,
                    repetitions=300,
                    randomization_permutations=199,
                    bootstrap_repetitions=150,
                    seed=9500 + index,
                ))
                self.assertEqual(result["analysis_availability_rate"], 1.0)
                self.assertLess(result["rejection_rate_among_estimable"], 0.14)
                self.assertLessEqual(
                    result["rejection_rate_mcse"],
                    (0.25 / 300) ** 0.5,
                )

    def test_bootstrap_coverage_is_reported_for_heterogeneity_grid(self):
        scenarios = (
            (0.0, 0.0),
            (0.6, 0.2),
            (1.0, 0.5),
        )
        for index, (participant_sd, item_sd) in enumerate(scenarios):
            with self.subTest(
                participant_sd_logit=participant_sd,
                item_sd_logit=item_sd,
            ):
                result = evaluate(Scenario(
                    n_participants=24,
                    episodes_per_participant=30,
                    treatment_risk_difference=0.08,
                    participant_sd_logit=participant_sd,
                    item_sd_logit=item_sd,
                    repetitions=250,
                    randomization_permutations=99,
                    bootstrap_repetitions=300,
                    seed=9200 + index,
                ))
                coverage = result["bootstrap_ci_coverage_among_estimable"]
                self.assertIsNotNone(coverage)
                self.assertGreaterEqual(coverage, 0.0)
                self.assertLessEqual(coverage, 1.0)
                self.assertGreater(result["mean_bootstrap_ci_width"], 0.0)
                self.assertEqual(result["analysis_availability_rate"], 1.0)

    def test_evaluation_reports_monte_carlo_uncertainty(self):
        s = Scenario(
            n_participants=12,
            episodes_per_participant=8,
            treatment_risk_difference=0.0,
            repetitions=40,
            randomization_permutations=49,
            bootstrap_repetitions=50,
            seed=9401,
        )
        result = evaluate(s)
        valid = result["estimable_simulations"]
        rejected = result["rejection_rate_among_estimable"]
        covered = result["bootstrap_ci_coverage_among_estimable"]
        availability = result["analysis_availability_rate"]

        self.assertEqual(result["nominal_alpha"], s.alpha)
        self.assertEqual(result["bootstrap_ci_nominal_coverage"], 1 - s.alpha)
        self.assertAlmostEqual(
            result["rejection_rate_mcse"],
            (rejected * (1 - rejected) / valid) ** 0.5,
        )
        self.assertAlmostEqual(
            result["bootstrap_ci_coverage_mcse"],
            (covered * (1 - covered) / valid) ** 0.5,
        )
        self.assertAlmostEqual(
            result["analysis_availability_mcse"],
            (availability * (1 - availability) / s.repetitions) ** 0.5,
        )

    def test_estimation_and_interval_width_uncertainty_are_reported(self):
        s = Scenario(
            n_participants=16,
            episodes_per_participant=12,
            treatment_risk_difference=0.05,
            repetitions=60,
            randomization_permutations=49,
            bootstrap_repetitions=60,
            seed=9417,
        )
        result = evaluate(s)
        self.assertGreaterEqual(result["root_mean_squared_error"], 0.0)
        self.assertGreaterEqual(result["mean_bootstrap_ci_width"], 0.0)
        self.assertIsNotNone(result["mean_estimate_mcse"])
        self.assertIsNotNone(result["bias_mcse"])
        self.assertIsNotNone(result["mean_bootstrap_ci_width_mcse"])
        self.assertGreaterEqual(result["mean_estimate_mcse"], 0.0)
        self.assertGreaterEqual(result["bias_mcse"], 0.0)
        self.assertGreaterEqual(result["mean_bootstrap_ci_width_mcse"], 0.0)

    def test_partial_missingness_reports_availability_not_imputed_power(self):
        result = evaluate(Scenario(
            n_participants=12,
            episodes_per_participant=8,
            episode_missing_rate=0.01,
            repetitions=120,
            randomization_permutations=49,
            bootstrap_repetitions=50,
            seed=9421,
        ))
        self.assertGreater(result["analysis_availability_rate"], 0.0)
        self.assertLess(result["analysis_availability_rate"], 1.0)
        self.assertGreater(result["estimable_simulations"], 0)
        self.assertLess(result["estimable_simulations"], 120)
        self.assertIsNotNone(result["power_or_type1_error_among_estimable"])
        self.assertEqual(
            result["non_estimable_reasons"].get(
                "missing_recall_outcomes_refused_by_current_primary_analysis", 0
            ),
            result["non_estimable_simulations"],
        )
        self.assertGreaterEqual(result["analysis_availability_mcse"], 0.0)

    def test_adherence_attenuates_assigned_effect_in_generator(self):
        common = dict(
            n_participants=20,
            episodes_per_participant=20,
            treatment_risk_difference=0.12,
            participant_sd_logit=0.0,
            item_sd_logit=0.0,
            seed=9431,
        )
        full = simulate_study(Scenario(**common, adherence=1.0), seed=77)
        half = simulate_study(Scenario(**common, adherence=0.5), seed=77)
        self.assertGreater(full["true_effect"], half["true_effect"])
        self.assertGreater(half["true_effect"], 0.0)

    def test_zero_adherence_is_null_even_with_nonzero_nominal_effect(self):
        result = evaluate(Scenario(
            n_participants=20,
            episodes_per_participant=20,
            treatment_risk_difference=0.15,
            adherence=0.0,
            repetitions=300,
            randomization_permutations=199,
            bootstrap_repetitions=200,
            seed=9301,
        ))
        self.assertEqual(result["scenario"]["adherence"], 0.0)
        self.assertEqual(result["scenario"]["treatment_risk_difference"], 0.15)
        self.assertEqual(result["mean_finite_sample_true_effect"], 0.0)
        self.assertLess(result["rejection_rate_among_estimable"], 0.12)


    def test_exact_randomization_reference_matches_monte_carlo(self):
        values = np.array([0.10, 0.25, 0.40, 0.55, 0.70, 0.90])
        labels = np.array([0, 0, 0, 1, 1, 1])
        exact_p, exact_estimate = exact_participant_randomization_p(values, labels)
        monte_carlo_p, monte_carlo_estimate = _participant_randomization_p(
            values, labels, permutations=20000,
            rng=np.random.default_rng(20261218),
        )
        self.assertAlmostEqual(exact_estimate, monte_carlo_estimate)
        self.assertLessEqual(abs(exact_p - monte_carlo_p), 0.02)

    def test_exact_randomization_reference_guards_large_enumerations(self):
        with self.assertRaisesRegex(ValueError, "exceeding max_assignments"):
            exact_participant_randomization_p(
                np.arange(24, dtype=float),
                np.array([0] * 12 + [1] * 12),
            )

    def test_exact_randomization_reference_validates_inputs(self):
        with self.assertRaisesRegex(ValueError, "one-dimensional"):
            exact_participant_randomization_p(
                np.ones((2, 2)), np.array([0, 0, 1, 1])
            )
        with self.assertRaisesRegex(ValueError, "only 0 and 1"):
            exact_participant_randomization_p(
                np.array([1.0, 2.0, 3.0]), np.array([0, 1, 2])
            )

    def test_exact_randomization_is_calibrated_under_sharp_null(self):
        # Outcomes are generated without any treatment term. Participant
        # propensities vary, but assignment is randomized after outcomes exist.
        rng = np.random.default_rng(20261218)
        rejections = 0
        repetitions = 400
        for _ in range(repetitions):
            participant_logits = rng.normal(
                np.log(0.55 / 0.45), 0.8, size=12
            )
            probabilities = 1.0 / (1.0 + np.exp(-participant_logits))
            episode_outcomes = rng.binomial(
                1, probabilities[:, None], size=(12, 16)
            )
            participant_means = episode_outcomes.mean(axis=1)
            labels = np.zeros(12, dtype=int)
            labels[rng.permutation(12)[:6]] = 1
            p_value, _ = exact_participant_randomization_p(
                participant_means, labels
            )
            rejections += p_value < 0.05

        empirical_type_i_error = rejections / repetitions
        # Broad predeclared simulation guard; not a universal proof of size.
        self.assertLess(empirical_type_i_error, 0.10)



    def test_exact_randomization_under_average_zero_heterogeneous_effects(self):
        # Fixed finite-population potential outcomes: half of participants
        # benefit by 0.25 and half are harmed by 0.25, so the average effect
        # is exactly zero in every generated study (weak null, not sharp null).
        rng = np.random.default_rng(20261219)
        n_participants = 12
        n_repetitions = 1000
        tau_magnitude = 0.25
        rejections = 0
        for _ in range(n_repetitions):
            y0 = np.clip(
                rng.normal(0.45, 0.10, size=n_participants), 0.30, 0.65
            )
            individual_effects = np.array(
                [tau_magnitude] * (n_participants // 2)
                + [-tau_magnitude] * (n_participants // 2)
            )
            rng.shuffle(individual_effects)
            y1 = y0 + individual_effects
            self.assertTrue(np.all((y0 >= 0.0) & (y0 <= 1.0)))
            self.assertTrue(np.all((y1 >= 0.0) & (y1 <= 1.0)))
            labels = np.zeros(n_participants, dtype=int)
            labels[rng.permutation(n_participants)[: n_participants // 2]] = 1
            observed_outcomes = np.where(labels == 1, y1, y0)

            self.assertAlmostEqual(float(individual_effects.mean()), 0.0)
            p_value, _ = exact_participant_randomization_p(
                observed_outcomes, labels
            )
            rejections += p_value < 0.05

        rejection_rate = rejections / n_repetitions
        mcse = (rejection_rate * (1 - rejection_rate) / n_repetitions) ** 0.5
        self.assertEqual(rejections, 18)
        self.assertAlmostEqual(rejection_rate, 0.018)
        self.assertAlmostEqual(mcse, 0.0042042835, places=8)
        self.assertLess(rejection_rate, 0.05)


    def test_weak_null_calibration_varies_with_baseline_effect_association(self):
        # All three finite-population constructions have exactly zero average
        # effect, but treatment effects are randomly assigned or aligned with
        # baseline recall. Enumerate all balanced assignments exactly.
        n = 12
        repetitions = 1000
        tau_magnitude = 0.25
        assignment_combinations = np.array(
            list(combinations(range(n), n // 2))
        )
        high_masks = np.zeros((len(assignment_combinations), n), dtype=bool)
        high_masks[
            np.arange(len(assignment_combinations))[:, None], assignment_combinations
        ] = True
        low_masks = ~high_masks
        expected_rejections = {"random": 17, "positive": 46, "negative": 3}

        for scenario_index, association in enumerate(expected_rejections):
            with self.subTest(baseline_effect_association=association):
                rng = np.random.default_rng(20261220)
                rejections = 0
                for _ in range(repetitions):
                    y0 = np.clip(
                        rng.normal(0.48, 0.10, size=n), 0.30, 0.65
                    )
                    if association == "random":
                        effects = np.array(
                            [tau_magnitude] * (n // 2)
                            + [-tau_magnitude] * (n // 2)
                        )
                        rng.shuffle(effects)
                    else:
                        order = np.argsort(y0)
                        effects = np.empty(n)
                        if association == "positive":
                            effects[order[: n // 2]] = -tau_magnitude
                            effects[order[n // 2 :]] = tau_magnitude
                        else:
                            effects[order[: n // 2]] = tau_magnitude
                            effects[order[n // 2 :]] = -tau_magnitude

                    y1 = y0 + effects
                    self.assertTrue(np.all((y0 >= 0.0) & (y0 <= 1.0)))
                    self.assertTrue(np.all((y1 >= 0.0) & (y1 <= 1.0)))
                    self.assertAlmostEqual(float(effects.mean()), 0.0)
                    labels = np.zeros(n, dtype=int)
                    labels[rng.permutation(n)[: n // 2]] = 1
                    observed = np.where(labels == 1, y1, y0)
                    estimate = observed[labels == 1].mean() - observed[labels == 0].mean()
                    assignment_statistics = (
                        observed @ high_masks.T - observed @ low_masks.T
                    ) / (n // 2)
                    p_value = np.mean(
                        np.abs(assignment_statistics) >= abs(estimate) - 1e-12
                    )
                    rejections += p_value < 0.05

                self.assertEqual(rejections, expected_rejections[association])
                rate = rejections / repetitions
                mcse = (rate * (1 - rate) / repetitions) ** 0.5
                self.assertGreaterEqual(mcse, 0.0)


    def test_weak_null_with_binary_episode_potential_outcomes(self):
        # Each participant has binary episode-level potential outcomes.
        # Two episodes are flipped in either direction (2/8 = 0.25), with
        # six positive and six negative participant effects: average effect
        # is exactly zero in every finite population.
        n = 12
        episodes = 8
        repetitions = 1000
        assignment_combinations = np.array(
            list(combinations(range(n), n // 2))
        )
        high_masks = np.zeros((len(assignment_combinations), n), dtype=bool)
        high_masks[
            np.arange(len(assignment_combinations))[:, None],
            assignment_combinations,
        ] = True
        low_masks = ~high_masks
        expected_rejections = {"random": 10, "positive": 25, "negative": 1}

        for association in expected_rejections:
            with self.subTest(baseline_effect_association=association):
                rng = np.random.default_rng(20261221)
                rejections = 0
                for _ in range(repetitions):
                    success_counts = rng.integers(2, 7, size=n)
                    y0 = np.zeros((n, episodes), dtype=float)
                    for participant, count in enumerate(success_counts):
                        selected = rng.choice(episodes, size=int(count), replace=False)
                        y0[participant, selected] = 1.0

                    effects = np.array([2] * (n // 2) + [-2] * (n // 2))
                    if association == "random":
                        rng.shuffle(effects)
                    else:
                        order = np.argsort(success_counts)
                        if association == "positive":
                            effects[order[: n // 2]] = -2
                            effects[order[n // 2 :]] = 2
                        else:
                            effects[order[: n // 2]] = 2
                            effects[order[n // 2 :]] = -2

                    y1 = y0.copy()
                    for participant, effect in enumerate(effects):
                        if effect > 0:
                            available = np.flatnonzero(y1[participant] == 0)
                            selected = rng.choice(available, size=int(effect), replace=False)
                            y1[participant, selected] = 1.0
                        else:
                            available = np.flatnonzero(y1[participant] == 1)
                            selected = rng.choice(available, size=int(-effect), replace=False)
                            y1[participant, selected] = 0.0

                    y0_means = y0.mean(axis=1)
                    y1_means = y1.mean(axis=1)
                    individual_effects = y1_means - y0_means
                    self.assertTrue(np.all((y0 == 0.0) | (y0 == 1.0)))
                    self.assertTrue(np.all((y1 == 0.0) | (y1 == 1.0)))
                    self.assertAlmostEqual(float(individual_effects.mean()), 0.0)
                    self.assertEqual(
                        sorted(np.round(individual_effects, 8).tolist()),
                        sorted(([-0.25] * 6) + ([0.25] * 6)),
                    )

                    labels = np.zeros(n, dtype=int)
                    labels[rng.permutation(n)[: n // 2]] = 1
                    observed = np.where(labels == 1, y1_means, y0_means)
                    estimate = observed[labels == 1].mean() - observed[labels == 0].mean()
                    statistics = (
                        observed @ high_masks.T - observed @ low_masks.T
                    ) / (n // 2)
                    p_value = np.mean(
                        np.abs(statistics) >= abs(estimate) - 1e-12
                    )
                    rejections += p_value < 0.05

                self.assertEqual(rejections, expected_rejections[association])
                rate = rejections / repetitions
                mcse = (rate * (1 - rate) / repetitions) ** 0.5
                self.assertGreaterEqual(mcse, 0.0)



    def test_participant_bootstrap_coverage_under_binary_weak_null(self):
        # Evaluate the existing participant bootstrap interval against a
        # binary episode-level finite population with heterogeneous effects
        # averaging exactly zero. This is a scenario check, not a universal
        # coverage guarantee.
        expected_coverage_counts = {12: 466, 20: 480, 40: 483}
        repetitions = 500
        bootstrap_repetitions = 400

        for n, expected_covered in expected_coverage_counts.items():
            with self.subTest(n_participants=n):
                rng = np.random.default_rng(20261222 + n)
                covered = 0
                for _ in range(repetitions):
                    success_counts = rng.integers(2, 7, size=n)
                    y0 = np.zeros((n, 8), dtype=float)
                    for participant, count in enumerate(success_counts):
                        selected = rng.choice(8, size=int(count), replace=False)
                        y0[participant, selected] = 1.0

                    effects = np.array([2] * (n // 2) + [-2] * (n // 2))
                    rng.shuffle(effects)
                    y1 = y0.copy()
                    for participant, effect in enumerate(effects):
                        if effect > 0:
                            available = np.flatnonzero(y1[participant] == 0)
                            selected = rng.choice(available, size=int(effect), replace=False)
                            y1[participant, selected] = 1.0
                        else:
                            available = np.flatnonzero(y1[participant] == 1)
                            selected = rng.choice(available, size=int(-effect), replace=False)
                            y1[participant, selected] = 0.0

                    y0_means = y0.mean(axis=1)
                    y1_means = y1.mean(axis=1)
                    self.assertAlmostEqual(
                        float((y1_means - y0_means).mean()), 0.0
                    )
                    labels = np.zeros(n, dtype=int)
                    labels[rng.permutation(n)[: n // 2]] = 1
                    observed = np.where(labels == 1, y1_means, y0_means)
                    ci_low, ci_high = _participant_bootstrap_ci(
                        observed, labels, bootstrap_repetitions, 0.05, rng
                    )
                    covered += ci_low <= 0.0 <= ci_high

                self.assertEqual(covered, expected_covered)
                coverage = covered / repetitions
                mcse = (coverage * (1 - coverage) / repetitions) ** 0.5
                self.assertGreaterEqual(mcse, 0.0)


if __name__ == "__main__":
    unittest.main()
