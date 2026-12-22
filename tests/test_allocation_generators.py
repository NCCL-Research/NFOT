import unittest

import pandas as pd

from src.analysis.allocation_generators import (
    generate_block_crossover_allocation,
    generate_episode_block_allocation,
    generate_parallel_group_allocation,
    generate_parallel_regimen_delay_sequence,
)


class AllocationGeneratorTests(unittest.TestCase):
    def test_parallel_balance_and_reproducibility(self):
        ids = [f"P{i:02d}" for i in range(12)]
        a = generate_parallel_group_allocation(ids, seed=41)
        b = generate_parallel_group_allocation(ids, seed=41)
        self.assertTrue(a.equals(b))
        counts = a["assigned_condition"].value_counts()
        self.assertEqual(counts["low_spread"], 6)
        self.assertEqual(counts["high_spread"], 6)

    def test_parallel_regimen_delay_sequence_is_balanced_and_reproducible(self):
        ids = [f"P{i:02d}" for i in range(12)]
        allocations = generate_parallel_group_allocation(ids, seed=41)
        a = generate_parallel_regimen_delay_sequence(
            allocations, episodes_per_participant=10, seed=73
        )
        b = generate_parallel_regimen_delay_sequence(
            allocations, episodes_per_participant=10, seed=73
        )
        self.assertTrue(a.equals(b))
        self.assertEqual(len(a), 120)
        for participant_id, participant in a.groupby("participant_id"):
            self.assertEqual(participant["assigned_condition"].nunique(), 1)
            condition = participant["assigned_condition"].iloc[0]
            expected = (1.9, 2.1) if condition == "low_spread" else (0.5, 3.5)
            counts = participant["assigned_delay_s"].value_counts()
            self.assertEqual(counts[expected[0]], 5)
            self.assertEqual(counts[expected[1]], 5)
            self.assertEqual(participant["sequence_seed"].unique().tolist(), [73])

    def test_parallel_regimen_sequence_rejects_odd_episode_count(self):
        allocations = generate_parallel_group_allocation(
            [f"P{i:02d}" for i in range(4)], seed=2
        )
        with self.assertRaisesRegex(ValueError, "even"):
            generate_parallel_regimen_delay_sequence(
                allocations, episodes_per_participant=9, seed=3
            )

    def test_parallel_regimen_sequence_rejects_unbalanced_group_allocation(self):
        allocations = generate_parallel_group_allocation(
            [f"P{i:02d}" for i in range(4)], seed=2
        )
        high_index = allocations.index[allocations["assigned_condition"] == "high_spread"][0]
        allocations.loc[high_index, "assigned_condition"] = "low_spread"
        with self.assertRaisesRegex(ValueError, "1:1"):
            generate_parallel_regimen_delay_sequence(
                allocations, episodes_per_participant=8, seed=3
            )

    def test_parallel_regimen_sequence_rejects_malformed_allocations(self):
        valid = generate_parallel_group_allocation(
            [f"P{i:02d}" for i in range(4)], seed=2
        )
        with self.assertRaisesRegex(ValueError, "missing columns"):
            generate_parallel_regimen_delay_sequence(
                valid[["participant_id"]], episodes_per_participant=8, seed=3
            )

        duplicate_ids = pd.concat([valid, valid.iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "one row per participant"):
            generate_parallel_regimen_delay_sequence(
                duplicate_ids, episodes_per_participant=8, seed=3
            )

        invalid_condition = valid.copy()
        invalid_condition.loc[0, "assigned_condition"] = "unknown"
        with self.assertRaisesRegex(ValueError, "low_spread/high_spread"):
            generate_parallel_regimen_delay_sequence(
                invalid_condition, episodes_per_participant=8, seed=3
            )

    def test_episode_block_condition_and_delay_balance(self):
        df = generate_episode_block_allocation(
            ["P01", "P02"], n_blocks=3, episodes_per_block=8, seed=9
        )
        for _, block in df.groupby(["participant_id", "block_id"]):
            counts = block["assigned_condition"].value_counts()
            self.assertEqual(counts["low_spread"], 4)
            self.assertEqual(counts["high_spread"], 4)
            for condition, delays in (
                ("low_spread", (1.9, 2.1)),
                ("high_spread", (0.5, 3.5)),
            ):
                observed = block.loc[
                    block["assigned_condition"] == condition, "assigned_delay_s"
                ].value_counts()
                self.assertEqual(observed[delays[0]], 2)
                self.assertEqual(observed[delays[1]], 2)

    def test_episode_reproducibility(self):
        args = (["P01", "P02"], 2, 8)
        self.assertTrue(
            generate_episode_block_allocation(*args, seed=12).equals(
                generate_episode_block_allocation(*args, seed=12)
            )
        )

    def test_crossover_sequence_balance_and_alternation(self):
        ids = [f"P{i:02d}" for i in range(10)]
        df = generate_block_crossover_allocation(ids, n_blocks=4, seed=5)
        first = df[df["period"] == 1]["assigned_condition"].value_counts()
        self.assertEqual(first["low_spread"], 5)
        self.assertEqual(first["high_spread"], 5)
        for _, participant in df.groupby("participant_id"):
            values = participant.sort_values("period")["assigned_condition"].tolist()
            self.assertEqual(values[0], values[2])
            self.assertEqual(values[1], values[3])
            self.assertNotEqual(values[0], values[1])

    def test_invalid_dimensions_rejected(self):
        with self.assertRaises(ValueError):
            generate_parallel_group_allocation(["P1", "P2", "P3"])
        with self.assertRaises(ValueError):
            generate_episode_block_allocation(["P1"], 1, 6)
        with self.assertRaises(ValueError):
            generate_block_crossover_allocation(["P1", "P2"], 3)


if __name__ == "__main__":
    unittest.main()
