"""Allocation-sequence generators for synthetic NFOT-EXP-001 design work.

Allocation metadata only: no participant recruitment, human data, or protocol
selection is performed. All generated assignments are synthetic and seeded.
"""
from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd

LOW_DELAYS = (1.9, 2.1)
HIGH_DELAYS = (0.5, 3.5)


def _ids(values: Sequence[str], name: str) -> list[str]:
    result = [str(value) for value in values]
    if not result:
        raise ValueError(f"{name} must not be empty")
    if len(set(result)) != len(result):
        raise ValueError(f"{name} must contain unique values")
    return result


def generate_parallel_group_allocation(
    participant_ids: Sequence[str], seed: int = 20261213
) -> pd.DataFrame:
    """Assign participants 1:1 to low/high dispersion, exactly balanced."""
    participants = _ids(participant_ids, "participant_ids")
    if len(participants) < 4 or len(participants) % 2:
        raise ValueError("parallel allocation requires an even number >= 4")
    rng = np.random.default_rng(seed)
    shuffled = rng.permutation(np.asarray(participants, dtype=object))
    high_ids = set(shuffled[: len(participants) // 2].tolist())
    return pd.DataFrame({
        "participant_id": participants,
        "assigned_condition": [
            "high_spread" if pid in high_ids else "low_spread"
            for pid in participants
        ],
    })


def generate_parallel_regimen_delay_sequence(
    participant_allocations: pd.DataFrame,
    episodes_per_participant: int,
    seed: int = 20261213,
) -> pd.DataFrame:
    """Generate balanced episode-delay metadata within each fixed participant regimen.

    This creates an allocation sequence, not a task runtime or timing controller.
    The future delay must remain concealed from participants and must not be
    applied until after response commitment. An even episode count is required
    so both delay values occur equally often within every participant.
    """
    required = {"participant_id", "assigned_condition"}
    missing = required - set(participant_allocations.columns)
    if missing:
        raise ValueError(f"participant_allocations is missing columns: {sorted(missing)}")
    if isinstance(episodes_per_participant, bool) or not isinstance(episodes_per_participant, (int, np.integer)):
        raise ValueError("episodes_per_participant must be an integer")
    if episodes_per_participant < 2 or episodes_per_participant % 2:
        raise ValueError("episodes_per_participant must be even and >= 2")

    allocations = participant_allocations[["participant_id", "assigned_condition"]].copy()
    if allocations.isna().any().any():
        raise ValueError("participant allocation fields cannot be missing")
    allocations["participant_id"] = allocations["participant_id"].astype(str)
    allocations["assigned_condition"] = allocations["assigned_condition"].astype(str)
    if allocations["participant_id"].duplicated().any():
        raise ValueError("participant allocation must contain one row per participant")
    if allocations.empty or not set(allocations["assigned_condition"]).issubset({"low_spread", "high_spread"}):
        raise ValueError("participant allocation must contain low_spread/high_spread assignments")
    counts = allocations["assigned_condition"].value_counts()
    if set(counts.index) != {"low_spread", "high_spread"} or counts["low_spread"] != counts["high_spread"]:
        raise ValueError("participant allocation must be 1:1 between both regimens")

    rng = np.random.default_rng(seed)
    rows: list[dict] = []
    for participant in allocations.itertuples(index=False):
        delays = np.tile(
            LOW_DELAYS if participant.assigned_condition == "low_spread" else HIGH_DELAYS,
            episodes_per_participant // 2,
        )
        rng.shuffle(delays)
        for episode_no, delay in enumerate(delays.tolist(), start=1):
            rows.append({
                "participant_id": participant.participant_id,
                "episode_id": f"{participant.participant_id}-E{episode_no:04d}",
                "episode_in_session": episode_no,
                "assigned_condition": participant.assigned_condition,
                "assigned_delay_s": float(delay),
                "sequence_seed": int(seed),
            })
    return pd.DataFrame(rows)


def generate_episode_block_allocation(
    participant_ids: Sequence[str],
    n_blocks: int,
    episodes_per_block: int,
    seed: int = 20261213,
) -> pd.DataFrame:
    """Assign episodes within participant x block with condition and delay balance.

    Each block has equal low/high episode counts. Within each condition, its
    two delay values are equally represented. Thus block size must be >= 4
    and divisible by four.
    """
    participants = _ids(participant_ids, "participant_ids")
    if n_blocks < 1:
        raise ValueError("n_blocks must be >= 1")
    if episodes_per_block < 4 or episodes_per_block % 4:
        raise ValueError("episodes_per_block must be >= 4 and divisible by 4")
    rng = np.random.default_rng(seed)
    rows: list[dict] = []
    half = episodes_per_block // 2
    for pid in participants:
        for block_no in range(1, n_blocks + 1):
            labels = np.array(["low_spread"] * half + ["high_spread"] * half, dtype=object)
            rng.shuffle(labels)
            delays = np.empty(episodes_per_block, dtype=float)
            for condition, values in (("low_spread", LOW_DELAYS), ("high_spread", HIGH_DELAYS)):
                positions = np.flatnonzero(labels == condition)
                assigned = np.array(
                    [values[0]] * (len(positions) // 2)
                    + [values[1]] * (len(positions) // 2),
                    dtype=float,
                )
                rng.shuffle(assigned)
                delays[positions] = assigned
            for episode_no, (condition, delay) in enumerate(
                zip(labels.tolist(), delays.tolist()), start=1
            ):
                rows.append({
                    "participant_id": pid,
                    "block_id": f"{pid}-B{block_no:02d}",
                    "episode_id": f"{pid}-E{(block_no - 1) * episodes_per_block + episode_no:04d}",
                    "episode_in_block": episode_no,
                    "assigned_condition": condition,
                    "assigned_delay_s": delay,
                })
    return pd.DataFrame(rows)


def generate_block_crossover_allocation(
    participant_ids: Sequence[str],
    n_blocks: int,
    seed: int = 20261213,
) -> pd.DataFrame:
    """Generate balanced alternating high-first/low-first block sequences.

    Each participant receives one condition per block. This generator makes
    no washout or no-carryover assumption; those belong in outcome scenarios.
    """
    participants = _ids(participant_ids, "participant_ids")
    if len(participants) < 2 or len(participants) % 2:
        raise ValueError("crossover allocation requires an even number >= 2")
    if n_blocks < 2 or n_blocks % 2:
        raise ValueError("n_blocks must be even and >= 2")
    rng = np.random.default_rng(seed)
    shuffled = rng.permutation(np.asarray(participants, dtype=object)).tolist()
    high_first = set(shuffled[: len(participants) // 2])
    rows: list[dict] = []
    for pid in participants:
        starts_high = pid in high_first
        for block_no in range(1, n_blocks + 1):
            high_now = starts_high if block_no % 2 else not starts_high
            rows.append({
                "participant_id": pid,
                "block_id": f"{pid}-B{block_no:02d}",
                "period": block_no,
                "sequence": "high_first" if starts_high else "low_first",
                "assigned_condition": "high_spread" if high_now else "low_spread",
            })
    return pd.DataFrame(rows)
