"""Static design contract checks; not a boot/emulator test."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = json.loads((ROOT / "conformance/rom_layout.json").read_text())

class ROMContractTests(unittest.TestCase):
    def test_address_capacity(self):
        self.assertEqual(int(LAYOUT["end_inclusive"],16) - int(LAYOUT["base"],16) + 1, LAYOUT["capacity_bytes"])
        self.assertEqual(LAYOUT["capacity_bytes"], 2 * 1024 * 1024)
        self.assertEqual(LAYOUT["reset_pc"], LAYOUT["base"])
        self.assertEqual(LAYOUT["map_revision"], 2)

    def test_rom_planning_budget(self):
        self.assertEqual(sum(LAYOUT["planning_budgets_kib"].values()) * 1024, LAYOUT["capacity_bytes"])

    def test_reference_map_matches(self):
        architecture = (ROOT / "docs/ARCHITECTURE.md").read_text()
        self.assertIn("| FFE00000 | FFFFFFFF | system ROM (2 MiB) |", architecture)
        self.assertIn("reset PC = 0xFFE00000", architecture)
        self.assertNotIn("| FFF80000 | FFFFFFFF |", architecture)

if __name__ == "__main__":
    unittest.main()
