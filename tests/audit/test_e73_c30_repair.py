#!/usr/bin/env python3
"""Verify the bounded C30 bulk decoupling relocation and copper re-route."""
import csv
import json
import math
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import e73_corner_c30_repair as repair
from kicad_sexpr import child, children, loads


class C30DecouplingRepairTests(unittest.TestCase):
    def test_patch_contract_and_pcb_state(self):
        patch = json.loads((ROOT / "hardware/e73-corner-c30-repair.json").read_text())
        repair.validate_patch(patch)
        self.assertEqual(patch["final_pose"], [327.8, 187.8, 180])
        self.assertEqual(patch["maximum_new_vias"], 0)

        pcb_path = ROOT / "hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb"
        tree = loads(pcb_path.read_text())
        nodes = {
            str(child(q, "uuid")[1]): q
            for kind in ("segment", "arc", "via")
            for q in children(tree, kind)
        }
        for row in patch["retired"]:
            self.assertNotIn(row["uuid"], nodes, f"Retired stub survived: {row['uuid']}")
        for text in patch["added"]:
            q = loads(text)
            uid = str(child(q, "uuid")[1])
            self.assertEqual(nodes.get(uid), q, f"Missing or altered added segment: {uid}")

    def test_delivered_placements_csv_has_c30_near_u1_supply_escape(self):
        positions = ROOT / "delivery/YETI60-E73/01-pcb/placements.csv"
        rows = {row["Ref"]: row for row in csv.DictReader(positions.open())}
        c30 = rows["C30"]
        self.assertEqual(c30["Side"], "bottom")
        pos = (float(c30["PosX"]), float(c30["PosY"]))
        # KiCad pos export uses Y-up sign relative to PCB top-view Y-down coordinates.
        self.assertAlmostEqual(pos[0], 327.8, places=3)
        self.assertAlmostEqual(abs(pos[1]), 187.8, places=3)
        # Distance from U1.19 +3.3V escape via (330.5, 189.135) must stay tight (< 3.5 mm).
        dist = math.hypot(pos[0] - 330.5, abs(pos[1]) - 189.135)
        self.assertLess(dist, 3.5)


if __name__ == "__main__":
    unittest.main()
