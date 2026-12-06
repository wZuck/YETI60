#!/usr/bin/env python3
"""Verify CORNER-07 two-sided stencil export matches the delivered stencil contract."""

import re
import tempfile
import unittest
import zipfile
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import export_yeti60_stencil as stencil  # noqa: E402


DELIVERY_STENCIL = ROOT / "delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip"
FABRICATION_STENCIL = ROOT / "hardware/fabrication/yeti60-e73-stencils-REVIEW.zip"
LEGACY_BACK_STENCIL = ROOT / "hardware/fabrication/yeti60-e73-back-stencil-order.zip"


class E73StencilContract(unittest.TestCase):
    def test_legacy_back_only_stencil_removed(self):
        self.assertFalse(
            LEGACY_BACK_STENCIL.exists(),
            "Superseded legacy back-only E73 stencil ZIP should not remain in hardware/fabrication/",
        )

    def test_fabrication_stencil_matches_corner07_delivery(self):
        self.assertTrue(FABRICATION_STENCIL.is_file())
        with zipfile.ZipFile(DELIVERY_STENCIL) as delivery, zipfile.ZipFile(FABRICATION_STENCIL) as fab:
            self.assertEqual(
                set(fab.namelist()),
                {
                    "EC60-nRF52840-F_Paste.gtp",
                    "EC60-nRF52840-B_Paste.gbp",
                    "EC60-nRF52840-Edge_Cuts.gm1",
                    "ORDER-NOTES.txt",
                },
            )
            for name in delivery.namelist():
                self.assertEqual(fab.read(name), delivery.read(name), f"Mismatch in {name}")
            front = fab.read("EC60-nRF52840-F_Paste.gtp").decode("utf-8")
            back = fab.read("EC60-nRF52840-B_Paste.gbp").decode("utf-8")
            self.assertIn("%TO.C,U1*%", front)
            self.assertEqual(len(re.findall(r"D03\*", front)), 43)
            self.assertNotIn("%TO.C,JP1*%", back)
            self.assertNotIn("%TO.C,J3*%", back)
            self.assertNotIn("%TO.C,U1*%", back)
            self.assertEqual(len(re.findall(r"D03\*", back)), 234)

    def test_reject_legacy_board_in_verifier(self):
        legacy_board = ROOT / "variants/raytac/hardware/ec60-nrf52840/EC60-nRF52840.kicad_pcb"
        with self.assertRaises(AssertionError):
            stencil.verify_board_with_sexpr(legacy_board)

    def test_deterministic_export_from_verified_gerbers(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "out.zip"
            old_argv = sys.argv
            try:
                sys.argv = ["export_yeti60_stencil.py", "--from-gerbers", "--output", str(out)]
                stencil.main()
            finally:
                sys.argv = old_argv
            self.assertEqual(out.read_bytes(), FABRICATION_STENCIL.read_bytes())


if __name__ == "__main__":
    unittest.main()
