#!/usr/bin/env python3
"""Export a deterministic CORNER-07 two-sided E73 stencil review ZIP."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb"
DELIVERY_DIR = ROOT / "delivery/YETI60-E73"
DELIVERY_GERBERS = DELIVERY_DIR / "01-pcb/gerbers"
DELIVERY_MANIFEST = DELIVERY_DIR / "manifest.json"
OUT = ROOT / "hardware/fabrication/yeti60-e73-stencils-REVIEW.zip"
KICAD_ROOT = Path("/Applications/KiCad/KiCad.app/Contents")
STENCIL_THICKNESS_MM = 0.12
EXPECTED_FRONT_CUTS = 43
EXPECTED_BACK_CUTS = 234


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def find_kicad_cli() -> Path | None:
    env_cli = os.environ.get("KICAD_CLI")
    if env_cli and Path(env_cli).is_file():
        return Path(env_cli)
    which_cli = shutil.which("kicad-cli")
    if which_cli:
        return Path(which_cli)
    cache_cli = Path.home() / ".cache/yeti60-tools/bin/kicad-cli"
    if cache_cli.is_file():
        return cache_cli
    mac_cli = KICAD_ROOT / "MacOS/kicad-cli"
    if mac_cli.is_file():
        return mac_cli
    return None


def find_kicad_python() -> Path | None:
    env_py = os.environ.get("KICAD_PYTHON")
    if env_py and Path(env_py).is_file():
        return Path(env_py)
    which_py = shutil.which("kicad-python3")
    if which_py:
        return Path(which_py)
    cache_py = Path.home() / ".cache/yeti60-tools/bin/kicad-python3"
    if cache_py.is_file():
        return cache_py
    mac_py = KICAD_ROOT / "Frameworks/Python.framework/Versions/Current/bin/python3"
    if mac_py.is_file():
        return mac_py
    return None


def normalize_gerber(data: bytes) -> bytes:
    text = data.decode("utf-8")
    text = re.sub(
        r"20\d\d-\d\d-\d\d[T ]\d\d:\d\d:\d\d(?:[.+Z0-9:-]*)",
        "2000-01-01T00:00:00",
        text,
    )
    return text.encode("utf-8")


def strip_jp1_paste(artwork: bytes) -> bytes:
    """Remove the two JP1 paste flashes without changing modal aperture selection."""
    block = rb"(?m)^%TO\.C,JP1\*%\n(?:X-?\d+Y-?\d+D03\*\n){2}%TD\*%\n"
    filtered, count = re.subn(block, b"", artwork)
    assert count == 1 and b"%TO.C,JP1*%" not in filtered, "Unexpected JP1 paste artwork"
    return filtered


def validate_gerber(name: str, data: bytes) -> None:
    text = data.decode("utf-8")
    assert text.startswith(("G04", "%TF.")), f"{name}: missing Gerber header"
    assert "%FSLAX" in text, f"{name}: missing coordinate format"
    assert "%MOMM*%" in text, f"{name}: output is not in millimetres"
    assert text.rstrip().endswith("M02*"), f"{name}: incomplete Gerber"


def verify_board_with_sexpr(board_path: Path) -> None:
    """Verify CORNER-07 U1 front-side placement and JP1 presence without requiring pcbnew."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import kicad_sexpr

    parsed = kicad_sexpr.loads(board_path.read_text())
    u1_found = None
    jp1_found = None
    for item in parsed:
        if not (isinstance(item, list) and item and str(item[0]) == "footprint"):
            continue
        ref = val = layer = None
        pads = 0
        for sub in item[1:]:
            if not (isinstance(sub, list) and sub):
                continue
            tag = str(sub[0])
            if tag == "layer":
                layer = str(sub[1])
            elif tag == "property" and len(sub) >= 3:
                if str(sub[1]) == "Reference":
                    ref = str(sub[2])
                elif str(sub[1]) == "Value":
                    val = str(sub[2])
            elif tag == "pad":
                pads += 1
        if ref == "U1":
            u1_found = (val, layer, pads)
        elif ref == "JP1":
            jp1_found = (val, layer, pads)

    assert u1_found is not None, "U1 E73 module not found in CORNER-07 PCB"
    assert u1_found == ("E73-2G4M08S1C", "F.Cu", EXPECTED_FRONT_CUTS), (
        f"Expected U1 E73-2G4M08S1C on F.Cu with {EXPECTED_FRONT_CUTS} pads, got {u1_found}"
    )
    assert jp1_found is not None and jp1_found[1] == "B.Cu", (
        f"Expected JP1 on B.Cu, got {jp1_found}"
    )


def export_from_kicad(board_path: Path, kicad_cli: Path, work: Path) -> dict[str, bytes]:
    subprocess.run(
        [
            str(kicad_cli),
            "pcb",
            "export",
            "gerbers",
            "--layers",
            "F.Paste,B.Paste,Edge.Cuts",
            "--output",
            str(work),
            str(board_path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    files = {}
    for name in (
        "EC60-nRF52840-F_Paste.gtp",
        "EC60-nRF52840-B_Paste.gbp",
        "EC60-nRF52840-Edge_Cuts.gm1",
    ):
        path = work / name
        assert path.is_file(), f"Missing exported Gerber {name}"
        data = normalize_gerber(path.read_bytes())
        if name.endswith("B_Paste.gbp"):
            data = strip_jp1_paste(data)
        files[name] = data
    return files


def export_from_verified_gerbers(board_path: Path, gerbers_dir: Path) -> dict[str, bytes]:
    manifest = json.loads(DELIVERY_MANIFEST.read_text())
    assert manifest["source_PCB_sha256"] == sha256(board_path), (
        "Delivered Gerbers do not match current CORNER-07 PCB; export with kicad-cli instead"
    )
    files = {}
    for name in (
        "EC60-nRF52840-F_Paste.gtp",
        "EC60-nRF52840-B_Paste.gbp",
        "EC60-nRF52840-Edge_Cuts.gm1",
    ):
        path = gerbers_dir / name
        assert path.is_file(), f"Missing source Gerber {path}"
        expected_hash = manifest["files_sha256"][f"01-pcb/gerbers/{name}"]
        assert sha256(path) == expected_hash, f"Stale delivered Gerber {name}"
        data = path.read_bytes()
        if name.endswith("B_Paste.gbp"):
            data = strip_jp1_paste(data)
        files[name] = data
    return files


def verify_stencil_artwork(files: dict[str, bytes]) -> None:
    for name, data in files.items():
        validate_gerber(name, data)

    front_text = files["EC60-nRF52840-F_Paste.gtp"].decode("utf-8")
    back_text = files["EC60-nRF52840-B_Paste.gbp"].decode("utf-8")

    front_flashes = len(re.findall(r"D03\*", front_text))
    back_flashes = len(re.findall(r"D03\*", back_text))
    assert "%TO.C,U1*%" in front_text, "Front stencil must contain U1"
    assert front_flashes == EXPECTED_FRONT_CUTS, (
        f"Expected {EXPECTED_FRONT_CUTS} front paste flashes for U1, found {front_flashes}"
    )
    assert "%TO.C,JP1*%" not in back_text, "JP1 must be omitted from back stencil"
    assert "%TO.C,J3*%" not in back_text, "J3 pogo pads must not have paste openings"
    assert "%TO.C,U1*%" not in back_text, "U1 is front-mounted in CORNER-07 and must not be in B.Paste"
    assert back_flashes == EXPECTED_BACK_CUTS, (
        f"Expected {EXPECTED_BACK_CUTS} back paste flashes (JP1 omitted), found {back_flashes}"
    )


def build_notes() -> bytes:
    return (
        "YETI60 E73 CORNER-07 MAINBOARD - TWO-SIDED STENCIL (ENGINEERING REVIEW)\n"
        "=======================================================================\n"
        "Source PCB: hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb (CORNER-07)\n"
        "Status: Engineering review package; confirm vendor preview before fabrication.\n"
        "状态：工程审查包，切割前请与钢网厂核对正反面预览。\n"
        "\n"
        "Sides: Two separate frameless 304 stainless steel laser-cut stencils (Top + Bottom)\n"
        "面别：正反面分开，无框 304 不锈钢激光钢网，正面和背面各 1 张\n"
        f"Thickness: {STENCIL_THICKNESS_MM:.2f} mm for both front and back stencils\n"
        f"厚度：正反面均指定 {STENCIL_THICKNESS_MM:.2f} mm\n"
        "Files included:\n"
        "  - EC60-nRF52840-F_Paste.gtp : Front paste (43 apertures for front-mounted U1 E73-2G4M08S1C)\n"
        "  - EC60-nRF52840-B_Paste.gbp : Back paste (234 apertures for back-side parts; JP1 and J3 omitted)\n"
        "  - EC60-nRF52840-Edge_Cuts.gm1 : 285.0 x 94.6 mm CORNER-07 board outline (alignment only)\n"
        "\n"
        "Aperture policy: Cut 1:1 to supplied paste Gerbers, preserving split thermal windows.\n"
        "开口要求：按提交的焊膏层 1:1 切割，保留开口形状及分窗，JP1 和 J3 不开孔。\n"
        "Do not mirror or scale Gerbers; units are millimetres.\n"
        "Gerber 不得镜像或缩放，单位为毫米。\n"
    ).encode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", type=Path, default=BOARD)
    parser.add_argument("--output", type=Path, default=OUT)
    parser.add_argument(
        "--from-gerbers",
        action="store_true",
        help="Package from verified source-bound CORNER-07 Gerbers without invoking kicad-cli",
    )
    args = parser.parse_args()

    board_path = args.board.resolve()
    out_path = args.output.resolve()
    before = sha256(board_path)
    verify_board_with_sexpr(board_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    kicad_cli = None if args.from_gerbers else find_kicad_cli()
    with tempfile.TemporaryDirectory(prefix="yeti60-stencil-") as directory:
        if kicad_cli is not None:
            gerber_files = export_from_kicad(board_path, kicad_cli, Path(directory))
            source_mode = f"kicad-cli ({kicad_cli})"
        else:
            gerber_files = export_from_verified_gerbers(board_path, DELIVERY_GERBERS)
            source_mode = f"verified CORNER-07 Gerbers ({DELIVERY_GERBERS.relative_to(ROOT)})"

    verify_stencil_artwork(gerber_files)
    members = {**gerber_files, "ORDER-NOTES.txt": build_notes()}

    with zipfile.ZipFile(
        out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
    ) as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, (2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, members[name])

    assert sha256(board_path) == before, "source PCB changed during stencil export"
    display_out = out_path.relative_to(ROOT) if out_path.is_relative_to(ROOT) else out_path
    print(f"Stencil review ZIP: {display_out}")
    print(f"Source: {source_mode}")
    print(f"SHA-256: {sha256(out_path)}")


if __name__ == "__main__":
    main()
