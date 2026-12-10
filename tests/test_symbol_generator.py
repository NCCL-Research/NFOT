import json
import tempfile
import unittest
from pathlib import Path

from src.stimuli.generate_symbol_bank import (
    build_bank,
    candidate_specs,
    render_svg,
    write_bank,
)


class TestSymbolBank(unittest.TestCase):
    def test_default_candidate_pool_is_large_enough(self):
        self.assertGreaterEqual(len(candidate_specs()), 32)

    def test_seed_produces_identical_manifest_records(self):
        first = build_bank(12, "reproducibility-test")
        second = build_bank(12, "reproducibility-test")
        strip_svg = lambda rows: [
            {key: value for key, value in row.items() if key != "_svg"}
            for row in rows
        ]
        self.assertEqual(strip_svg(first), strip_svg(second))

    def test_different_seeds_change_candidate_assignment(self):
        first = build_bank(12, "seed-one")
        second = build_bank(12, "seed-two")
        first_specs = [(r["role"], r["shape"], r["rotation_degrees"], r["marker"]) for r in first]
        second_specs = [(r["role"], r["shape"], r["rotation_degrees"], r["marker"]) for r in second]
        self.assertNotEqual(first_specs, second_specs)

    def test_ids_are_unique_and_roles_are_balanced(self):
        records = build_bank(16, "test")
        ids = [record["symbol_id"] for record in records]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(r["role"] == "cue" for r in records), 16)
        self.assertEqual(sum(r["role"] == "action" for r in records), 16)

    def test_svg_is_well_formed_at_a_basic_structural_level(self):
        svg = render_svg(
            {"shape": "triangle", "rotation_degrees": 15, "marker": "dot"}
        )
        self.assertTrue(svg.startswith("<svg "))
        self.assertIn("</svg>", svg)
        self.assertIn("<polygon ", svg)
        self.assertIn('fill="black"', svg)

    def test_write_bank_creates_manifest_and_svg_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            manifest_path = write_bank(Path(temporary), 8, "write-test")
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["total_symbols"], 16)
            self.assertEqual(manifest["visual_validation_status"], "not_perceptually_validated")
            for record in manifest["symbols"]:
                self.assertTrue((Path(temporary) / record["svg_file"]).exists())

    def test_rejects_nonpositive_count(self):
        with self.assertRaises(ValueError):
            build_bank(0, "bad-count")


if __name__ == "__main__":
    unittest.main()
