"""Generate a deterministic bank of abstract monochrome symbols for NFOT.

This creates candidate stimuli, not validated human-perception stimuli. A human
pilot and visual review are still required before confirmatory use.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

GENERATOR_VERSION = "0.1.0"
CANVAS_SIZE = 100
CENTER = CANVAS_SIZE / 2
RADIUS = 34

SHAPES: dict[str, tuple[int, tuple[int, ...]]] = {
    "circle": (0, (0,)),
    "triangle": (3, (0, 15, 30, 45)),
    "square": (4, (0, 15, 30, 45)),
    "pentagon": (5, (0, 12, 24, 36)),
    "hexagon": (6, (0, 15, 30)),
}
MARKERS = ("none", "dot", "ring", "square")


def polygon_points(sides: int, rotation_degrees: int) -> list[tuple[float, float]]:
    """Return regular-polygon vertices in a fixed 100 x 100 viewBox."""
    return [
        (
            CENTER + RADIUS * math.cos(math.radians(rotation_degrees + i * 360 / sides)),
            CENTER + RADIUS * math.sin(math.radians(rotation_degrees + i * 360 / sides)),
        )
        for i in range(sides)
    ]


def candidate_specs() -> list[dict[str, Any]]:
    specs: list[dict[str, Any]] = []
    for shape, (sides, rotations) in SHAPES.items():
        for rotation in rotations:
            for marker in MARKERS:
                specs.append(
                    {
                        "shape": shape,
                        "rotation_degrees": rotation,
                        "marker": marker,
                    }
                )
    return specs


def spec_key(spec: dict[str, Any]) -> str:
    return f'{spec["shape"]}|{spec["rotation_degrees"]}|{spec["marker"]}'


def stable_order(specs: list[dict[str, Any]], seed: str) -> list[dict[str, Any]]:
    """Order candidates independently of Python's random-module implementation."""
    return sorted(
        specs,
        key=lambda spec: hashlib.sha256(
            f"{seed}:{spec_key(spec)}".encode("utf-8")
        ).hexdigest(),
    )


def render_svg(spec: dict[str, Any]) -> str:
    shape = spec["shape"]
    rotation = int(spec["rotation_degrees"])
    marker = spec["marker"]

    if shape == "circle":
        outline = (
            f'<circle cx="{CENTER:g}" cy="{CENTER:g}" r="{RADIUS:g}" '
            'fill="white" stroke="black" stroke-width="4"/>'
        )
    else:
        sides = SHAPES[shape][0]
        points = polygon_points(sides, rotation)
        point_text = " ".join(f"{x:.3f},{y:.3f}" for x, y in points)
        outline = (
            f'<polygon points="{point_text}" fill="white" '
            'stroke="black" stroke-width="4" stroke-linejoin="round"/>'
        )

    marker_svg = ""
    if marker == "dot":
        marker_svg = (
            f'<circle cx="{CENTER:g}" cy="{CENTER:g}" r="4.5" '
            'fill="black"/>'
        )
    elif marker == "ring":
        marker_svg = (
            f'<circle cx="{CENTER:g}" cy="{CENTER:g}" r="8" '
            'fill="white" stroke="black" stroke-width="3"/>'
        )
    elif marker == "square":
        marker_svg = (
            f'<rect x="{CENTER - 5:g}" y="{CENTER - 5:g}" width="10" '
            'height="10" fill="black"/>'
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" '
        'role="img" aria-label="abstract geometric symbol">'
        f"{outline}{marker_svg}</svg>\n"
    )


def build_bank(count_per_role: int, seed: str) -> list[dict[str, Any]]:
    if count_per_role < 1:
        raise ValueError("count_per_role must be at least 1")

    ordered = stable_order(candidate_specs(), seed)
    required = count_per_role * 2
    if required > len(ordered):
        raise ValueError(
            f"Requested {required} symbols, but only {len(ordered)} "
            "candidate specifications are available."
        )

    records: list[dict[str, Any]] = []
    roles = (
        ("cue", "CUE", ordered[:count_per_role]),
        (
            "action",
            "ACT",
            ordered[count_per_role:required],
        ),
    )

    for role, prefix, specs in roles:
        for index, spec in enumerate(specs, start=1):
            svg = render_svg(spec)
            records.append(
                {
                    "symbol_id": f"{prefix}-{index:03d}",
                    "role": role,
                    **spec,
                    "svg_file": f"svg/{role}/{prefix}-{index:03d}.svg",
                    "svg_sha256": hashlib.sha256(svg.encode("utf-8")).hexdigest(),
                    "_svg": svg,
                }
            )
    return records


def write_bank(output_dir: Path, count_per_role: int, seed: str) -> Path:
    records = build_bank(count_per_role, seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    manifest_records = []
    for record in records:
        svg = record.pop("_svg")
        svg_path = output_dir / record["svg_file"]
        svg_path.parent.mkdir(parents=True, exist_ok=True)
        svg_path.write_text(svg, encoding="utf-8")
        manifest_records.append(record)

    manifest = {
        "generator": "NFOT abstract-symbol generator",
        "generator_version": GENERATOR_VERSION,
        "seed": seed,
        "count_per_role": count_per_role,
        "total_symbols": len(manifest_records),
        "visual_validation_status": "not_perceptually_validated",
        "symbols": manifest_records,
    }
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return manifest_path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count-per-role", type=int, default=16)
    parser.add_argument("--seed", default="nfot-symbol-bank-v1")
    parser.add_argument("--output", type=Path, default=Path("outputs/symbol_bank"))
    args = parser.parse_args()

    path = write_bank(args.output, args.count_per_role, args.seed)
    print(f"Wrote stimulus manifest: {path}")
    print(f"Symbols per role: {args.count_per_role}")


if __name__ == "__main__":
    main()
