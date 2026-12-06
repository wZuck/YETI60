English | [Chinese](README.zh-CN.md)

# E73 Developer, Engineering & Validation Guide

This guide documents the repository architecture, editable hardware/CAD/firmware sources, cross-platform verification toolchains, engineering studies, and physical first-article validation protocols for **YETI60 E73 (CORNER-07)**.

- Looking to buy parts or order PCBs/prints? Go to **[Purchasing & Manufacturing](../purchasing/README.md)**.
- Looking to solder, flash, calibrate, or assemble a board? Go to **[Installation & Assembly](../installation/README.md)**.

---

## 1. Repository Layout & Controlled Sources

| Path | Role & Status |
|---|---|
| `hardware/e73-hhkb-corner/` | **Active E73 CORNER-07 KiCad project** (`EC60-nRF52840.kicad_pro` / `.kicad_pcb`), local `YAECKB.pretty` footprints, 75-part BOM CSV, `audit/` JSON/SVG/PNG reports, and `firmware/` published HEX/BIN + suite manifests |
| `firmware/yeti60/` | **Portable C electrocapacitive scan core** (`core.c`, `calibration.c`, generated `board_pins.h`) shared with host ASan/UBSan simulations ([README](../../firmware/yeti60/README.md)) |
| `firmware/target/` | **ZMK target module** (`yeti60` custom nRF52840 board, SAADC/GPIO driver, USB/BLE PowerPath policy, guarded calibration shell, `west.yml` lockfile; [README](../../firmware/target/README.md)) |
| `mechanical/` | Shared FELK60-derived CAD STEPs (`generated/yeti60-top.step`, `yeti60-standoff-46.step`), `e73-fit/yeti60-e73-niz-m01.dxf` plate, and JSON stack/fabrication contracts ([README](../../mechanical/README.md)) |
| `renders/e73-corner-assembly/` | Source-bound Blender Cycles 3D assembly renders (`assembled`, `exploded`, `interior`, `case-underside`, `pcb-underside`) and `manifest.json` |
| `delivery/YETI60-E73/` | **Self-contained offline delivery snapshot** (Gerber/stencil/retainer ZIPs, STEP/STL/DXF files, HEX images, validation JSONs, offline HTML manual, `manifest.json`, and stdlib-only `verify.py`) |
| `scripts/` & `tests/` | Reproducible CAD/CAM/firmware builders, cryptographic manifest verifiers, host C tests (`tests/yeti60/`), SPICE netlist (`tests/interference/afe.cir`), and Python unit tests (`tests/audit/`) |
| `variants/raytac/` | Self-contained **Raytac MDBT50Q-1MV2** variant tree ([Raytac Handbook](../../variants/raytac/BUILD.md)) |
| `EC60`, `felk60`, `zmk`, `hardware/usb-daughterboard/upstream` | Pinned upstream Git submodules for attribution and reference |

---

## 2. Toolchain & Quick Verification Commands

### 2.1 Zero-Dependency Integrity Checks (Python 3 Standard Library Only)

Run from the repository root on any Linux, macOS, or Windows machine with Python 3.10+:

```sh
# 1. Verify bilingual (.md / .zh-CN.md) pairing, language separation, and all local Markdown links
python3 scripts/check_project_docs.py

# 2. Verify all 500+ source & delivery SHA-256 digests, Gerber/stencil/retainer ZIPs, and HTML/MD links
python3 scripts/check_e73_delivery.py

# 3. Verify CORNER-07 PCB digest, normal/calibrator HEX/BIN digests, and 12 host-suite manifests
python3 scripts/check_e73_corner_firmware.py
```

*(Running `python3 scripts/check_e73_delivery.py --require-release` intentionally exits with status `2` until all physical first-article gates in `delivery/YETI60-E73/manifest.json` are closed.)*

### 2.2 CAD, CAM & KiCad Audit Environment

Scripts that inspect native `.kicad_pcb` files or regenerate STEP/STL/Gerber assets resolve tools via environment variables (with automatic Linux `~/.cache/yeti60-tools` and macOS `/Applications/KiCad` detection):

- `KICAD_CLI`: Path to KiCad 10 `kicad-cli` (e.g. `~/.cache/yeti60-tools/bin/kicad-cli` or `kicad-cli` on `PATH`).
- `KICAD_PYTHON`: Python interpreter with KiCad 10 `pcbnew` bindings (e.g. `~/.cache/yeti60-tools/bin/kicad-python3`).
- `AUDIT_PYTHON`: Python version selected by `uv run` with [`requirements-audit.txt`](../../requirements-audit.txt) (`OCP`, `ezdxf`, `shapely`, `matplotlib`, `pillow`).

```sh
# Run the E73 unit test suite (use KICAD_PYTHON to include pcbnew signal-path & CAM copper tests)
python3 -m unittest discover -s tests/audit -v

# Re-sync bundled documentation & offline HTML into delivery/YETI60-E73/ without re-running CAD booleans
python3 scripts/build_e73_delivery.py --docs-only

# Full CAD + Gerber + stencil + HTML delivery rebuild (requires KICAD_CLI, KICAD_PYTHON, and uv)
python3 scripts/build_e73_delivery.py
```

---

## 3. Rebuilding Firmware & Running Host Sanitizer Tests

Firmware builds run inside an isolated temporary root (`.assembly-work/e73-corner/firmware-build/`) bound to the pinned ZMK/Zephyr workspace (`YETI60_ZMK_WORKSPACE`, default `~/.cache/yeti60-zmk-workspace`, locked to [`firmware/target/config/west.yml`](../../firmware/target/config/west.yml)). `scripts/yeti60_build_environment.py` automatically uses either a local Zephyr SDK (`ZEPHYR_SDK_INSTALL_DIR` / `~/.cache/yeti60-tools/sdk`) or the digest-pinned `zmkfirmware/zmk-build-arm` Docker container:

```sh
# Verify GPIO/SAADC/mux pin contract against the schematic XML without compiling ARM binaries
python3 scripts/build_e73_corner_firmware.py --prepare-only

# Compile normal + calibrator images and run all 12 host ASan/UBSan + linked-ELF tests in scratch only
python3 scripts/build_e73_corner_firmware.py --development-build

# Full build + test + publish updated HEX/BIN and manifest into hardware/e73-hhkb-corner/firmware/
python3 scripts/build_e73_corner_firmware.py
```

---

## 4. Engineering Studies & First-Article Validation Index

### 4.1 Design & Process Reviews

| Document | Scope & Bound Evidence |
|---|---|
| **[KiCad Project & Revision Check](project-files.md)** | Distinguishing `CORNER-07` (`hardware/e73-hhkb-corner/`) from historical revisions and verifying coordinates |
| **[CORNER-07 Placement & Routing Review](corner-review.md)** | Module/header coordinates, `119` added through-vias (`852` total), strict DRC (`0` errors / `0` opens), antenna keepout, and reproduction scripts |
| **[Power Budget, Charging & PCB Process](power-and-process.md)** | `OPA350`/MCU runtime sensitivity equations, `BQ24074` charging/termination/timer math, `500 mA` USB host budget, `0.426 Ω` `60 °C` loop drop, and via drill clearances |
| **[Drill, Solder Mask & Stencil Apertures](aperture-review.md)** | `852`-via CAM aperture gap check (`≥0.230 mm` back, `≥0.328 mm` front) and `U5`/`U6` split thermal-pad paste coverage (`58.36%` / `53.97%`) |
| **[9-Conductor 3D Routing Study](harness-study.md)** | Continuous solid-tube collision checks across `1.44 / 1.6062 / 1.76 mm` PCB thickness endpoints |
| **[Closed-Case Service & Deck-Lift Study](case-service-study.md)** | `J2`/`J4` axial withdrawal sweeps, wire bow/loop feed across 7 poses, and `25 mm` vertical deck-lift clearance |
| **[Offline Delivery Guide](delivery-guide.md)** | Structure and verification rules of `delivery/YETI60-E73/` |

### 4.2 First-Article Physical Test Protocols

| Protocol | What to Measure & Record on Physical Hardware |
|---|---|
| **[12-Stage First-Article Sign-Off & Key Matrix](first-article-checklist.md)** | End-to-end sign-off table from factory CAM to closed-case thermal/RF checks + [`key-acceptance.csv`](../../delivery/YETI60-E73/06-validation/key-acceptance.csv) |
| **[Open-Bench Power, NTC Simulator & Inrush](bench-power-test.md)** | Backside probe map, `J2` `2.2k / 10k / 33k` NTC trip test, USB500/USB100/suspend transitions, and `≤50 µC` attach inrush check (`check_e73_usb_inrush.py`) |
| **[12 Mb/s USB Full-Speed Signal Test](usb-signal-test.md)** | `88.26 Ω` PCB differential model, ngspice harness impedance sweep, and full-speed enumeration/TDR checks |
| **[2–3 m BLE Range & Window-Plate Trial](ble-range-test.md)** | M05 resin/plate RF surroundings, optional `6.00 × 14.20 mm` window-plate A/B trial DXF, and 4-angle `2 m` / `3 m` test log |
| **[Guarded Per-Key Calibration Math](../testing/calibration.md)** | Integer `6σ` variance guard equations and rejection rules implemented in `firmware/yeti60/calibration.c` |
