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
