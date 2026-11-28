#!/usr/bin/env python3
"""Export a deterministic, directly orderable YETI60 back-side stencil ZIP."""

import hashlib
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "hardware/ec60-nrf52840/EC60-nRF52840.kicad_pcb"
OUT = ROOT / "hardware/fabrication/yeti60-e73-back-stencil-order.zip"
KICAD_ROOT = Path("/Applications/KiCad/KiCad.app/Contents")
KICAD_CLI = Path(os.environ.get("KICAD_CLI", KICAD_ROOT / "MacOS/kicad-cli"))
KICAD_PYTHON = Path(
    os.environ.get(
        "KICAD_PYTHON",
        KICAD_ROOT / "Frameworks/Python.framework/Versions/Current/bin/python3",
    )
)
E73_PASTE_MARGIN_MM = -0.05
STENCIL_THICKNESS_MM = 0.10


try:
    import pcbnew as pcb
except ModuleNotFoundError:
    if Path(sys.executable).resolve() == KICAD_PYTHON.resolve():
        raise
    os.execv(str(KICAD_PYTHON), [str(KICAD_PYTHON), str(Path(__file__).resolve())])


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize_gerber(path: Path) -> None:
    text = path.read_text()
    text = re.sub(
        r"20\d\d-\d\d-\d\d[T ]\d\d:\d\d:\d\d(?:[.+Z0-9:-]*)",
        "2000-01-01T00:00:00",
        text,
    )
    path.write_text(text)


def validate_gerber(path: Path) -> None:
    text = path.read_text()
    assert text.startswith(("G04", "%TF.")), f"{path.name}: missing Gerber header"
    assert "%FSLAX" in text, f"{path.name}: missing coordinate format"
    assert "%MOMM*%" in text, f"{path.name}: output is not in millimetres"
    assert text.rstrip().endswith("M02*"), f"{path.name}: incomplete Gerber"


def main() -> None:
    before = sha256(BOARD)
    OUT.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="yeti60-stencil-") as directory:
        work = Path(directory)
        modified_board = work / "YETI60-E73-stencil-source.kicad_pcb"

        board = pcb.LoadBoard(str(BOARD))
        module = next(
            (footprint for footprint in board.GetFootprints() if footprint.GetReference() == "U1"),
            None,
        )
        assert module is not None, "U1 E73 module not found"
        assert module.GetValue() == "E73-2G4M08S1C"
        assert module.GetLayer() == pcb.B_Cu, "U1 must be on the back side"
        pads = list(module.Pads())
        assert len(pads) == 43, f"expected 43 E73 pads, found {len(pads)}"

        margin = pcb.FromMM(E73_PASTE_MARGIN_MM)
        for pad in pads:
            size = pad.GetSize()
            assert size.x + 2 * margin > 0 and size.y + 2 * margin > 0
            pad.SetLocalSolderPasteMargin(margin)

        pcb.SaveBoard(str(modified_board), board)
        del board

        subprocess.run(
            [
                str(KICAD_CLI),
                "pcb",
                "export",
                "gerbers",
                "--layers",
                "B.Paste,Edge.Cuts",
                "--output",
                str(work),
                str(modified_board),
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        generated_paste = work / "YETI60-E73-stencil-source-B_Paste.gbp"
        generated_outline = work / "YETI60-E73-stencil-source-Edge_Cuts.gm1"
        assert generated_paste.is_file() and generated_outline.is_file()
        paste = work / "YETI60_E73_Bottom_Paste.gbr"
        outline = work / "YETI60_E73_Board_Outline.gbr"
        generated_paste.rename(paste)
        generated_outline.rename(outline)
        modified_board.unlink()

        for gerber in (paste, outline):
            normalize_gerber(gerber)
            validate_gerber(gerber)

        notes = work / "ORDER-NOTES.txt"
        notes.write_text(
            "YETI60 E73 MAINBOARD - BACK-SIDE STENCIL\n"
            "===========================================\n"
            "Paste side: bottom only (B.Paste)\n"
            "锡膏面：仅背面（B.Paste）\n"
            f"Prototype stencil: {STENCIL_THICKNESS_MM:.2f} mm stainless steel, laser cut\n"
            f"样机钢网：{STENCIL_THICKNESS_MM:.2f} mm 不锈钢，激光切割\n"
            "Board outline: included for alignment and size reference\n"
            "板框：仅供对位和尺寸识别\n"
            "E73-2G4M08S1C U1: all 43 paste apertures reduced by 0.05 mm per edge\n"
            "E73-2G4M08S1C U1：43 个钢网开口每边均内缩 0.05 mm\n"
            "  2.00 x 0.80 mm lands -> 1.90 x 0.70 mm apertures\n"
            "  1.20 x 0.80 mm lands -> 1.10 x 0.70 mm apertures\n"
            "All other B.Paste apertures follow the PCB source without modification.\n"
            "其他 B.Paste 开口保持 PCB 源文件定义不变。\n"
            "Do not mirror or scale Gerbers; units are millimetres.\n"
            "Gerber 不得镜像或缩放，单位为毫米。\n"
            "Confirm frame size, fiducials, and final aperture/thickness DFM with the stencil vendor.\n"
            "下单前由钢网厂确认网框尺寸、定位点及最终开口/厚度 DFM。\n"
        )

        members = [paste, outline, notes]
        with zipfile.ZipFile(
            OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
        ) as archive:
            for path in members:
                info = zipfile.ZipInfo(path.name, (2000, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes())

    assert sha256(BOARD) == before, "source PCB changed during stencil export"
    print(f"Stencil order ZIP: {OUT.relative_to(ROOT)}")
    print(f"SHA-256: {sha256(OUT)}")


if __name__ == "__main__":
    main()
