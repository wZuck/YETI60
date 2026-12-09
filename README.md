English | [Chinese](README.zh-CN.md)

# YETI60

> **Online Documentation**: [https://wzuck.github.io/YETI60/](https://wzuck.github.io/YETI60/) ([Chinese](https://wzuck.github.io/YETI60/zh/))

**YETI60** is a single-nRF52840 wireless/USB dual-mode electrocapacitive (EC) 60% HHKB keyboard designed for the **FELK60** enclosure. It retains 60 HHKB sensing positions, uses NiZ housings/sliders/domes/conical springs with Cherry/GMK steel-plate-mounted stabilizers, and reuses the pinned **Unified Daughterboard C5 JSH** USB-C board.

When a host configures USB, the keyboard reports over USB HID with automatic priority while charging the single-cell protected battery through its BQ24074 PowerPath stage. Detaching USB returns input seamlessly to the active ZMK Bluetooth profile.

![Assembled YETI60 E73 CORNER-07](renders/e73-corner-assembly/assembled.png)

> [!IMPORTANT]
> **Current Engineering Status — Prototype Review (Order Release Open)**
> Native KiCad DRC/ERC, CAM Gerber/drill/stencil readback, 9-wire 3D routing clearances, 16 retainers + 17 film blanks, and matching ZMK/SAADC firmware images pass automated verification. Factory CAM/DFM review, custom battery pack supplier sign-off, resin/plate sample fit, and physical first-article electrical/RF/thermal acceptance remain required before treating these files as a production order.

---

## E73 Documentation Guides (By Track)

The primary root design is **E73 CORNER-07** (`Ebyte E73-2G4M08S1C` front-mounted in the unused lower-right HHKB corner, `285.0 × 94.6 mm` ordinary 4-layer PCB, **M05 relieved-trial** bottom shell with `J2`/`J4` service covers). Start with **[START-HERE.md](START-HERE.md)** for the 5-step build order, or jump directly to your track:

| Track | Scope | Entry Guide & Key Sub-Guides |
|---|---|---|
| **1. Purchasing & Ordering** | 75-part BOM, stock deduction, PCB/stencil/CNC/SLA orders, custom & DIY 3-wire NTC battery rules | **[Purchasing Overview](docs/purchasing/README.md)** · [BOM & Inventory](docs/purchasing/bom-and-inventory.md) · [PCB, Stencil & 3DP Ordering](docs/purchasing/pcb-and-mechanical-ordering.md) · [Battery Pack Spec & DIY Rules](docs/purchasing/battery-pack-rfq.md) |
| **2. Installation & Assembly** | Bare-PCB reflow, SWD flashing, 60-key EC calibration, M05 case/harness, NiZ switches & cover service | **[Installation Roadmap](docs/installation/README.md)** · [1. PCB Soldering](docs/installation/01-pcb-soldering.md) ([12-Step Visual Guide](docs/assembly/e73-corner/soldering.html)) · [2. Firmware & Calibration](docs/installation/02-firmware-and-calibration.md) · [3. Case & Harness](docs/installation/03-case-and-harness.md) · [4. Switches & Plate](docs/installation/04-switches-and-plate.md) · [5. Service & Disassembly](docs/installation/05-service-and-disassembly.md) |
| **3. First-Article Validation** | 12-stage acceptance checklist, bench power/NTC/inrush tests, 12 Mb/s USB & BLE range trials | **[First-Article Checklist](docs/development/first-article-checklist.md)** · [Bench Power & NTC](docs/development/bench-power-test.md) · [USB Signal](docs/development/usb-signal-test.md) · [BLE Range](docs/development/ble-range-test.md) · [Calibration Spec](docs/testing/calibration.md) |
| **4. Engineering & Sources** | Repo layout, KiCad/CAD/ZMK sources, build/audit scripts & design studies | **[Developer Guide](docs/development/README.md)** · [KiCad Project Check](docs/development/project-files.md) · [CORNER-07 Review](docs/development/corner-review.md) · [Power & Process](docs/development/power-and-process.md) · [Full Master Index](BUILD.md) |

- **Self-Contained Offline Bundle**: [`delivery/YETI60-E73/START-HERE.md`](delivery/YETI60-E73/START-HERE.md) · [Offline Web Manual (`index.html`)](delivery/YETI60-E73/index.html) · Verify anytime with `python3 scripts/check_e73_delivery.py`

---

## Hardware Variants at a Glance

Do not mix PCBs, plates, bottom shells, wire-length tables, or firmware HEX files across variants. Both variants reuse the existing **UDB C5 JSH** daughterboard without modification.

| Feature | E73 CORNER-07 (Primary Root) | Raytac SH3 (`variants/raytac/`) |
|---|---|---|
| Wireless MCU module | Ebyte `E73-2G4M08S1C`, front lower-right corner | Raytac `MDBT50Q-1MV2`, back upper-right RF wing |
| Mainboard outline | `285.0 × 94.6 mm`, ordinary 4-layer FR-4 (`1.6 mm`) | `289.387 × 94.600 mm`, ordinary 4-layer FR-4 (`1.6 mm`) |
| Mainboard BOM | 75 fitted parts (8 stock / 67 purchase) · [CSV](hardware/e73-hhkb-corner/mainboard-purchase.csv) | 75 fitted parts (8 stock / 67 purchase) · [CSV](variants/raytac/hardware/usb-short-route/mainboard-purchase.csv) |
| Switch plate | `1.60 mm` 304 stainless (`M01` NiZ DXF, 28 mounts, `H26` omitted) | `1.60 mm` 304 stainless (`C04` NiZ DXF, 28 mounts, `H26` omitted) |
| Bottom case & harness | `M05` / relieved-trial bottom, `J2`/`J4` covers, 9-wire harness | Short-USB revised bottom, 9-wire SH3 harness |
| Entry points | [Purchasing](docs/purchasing/README.md) · [Installation](docs/installation/README.md) · [Development](docs/development/README.md) | [Raytac Build Handbook](variants/raytac/BUILD.md) · [First-Article Order](variants/raytac/hardware/usb-short-route/FIRST-ARTICLE.md) · [Open Bench](variants/raytac/OPEN-BENCH.md) |

---

## Attribution & Licenses

Derived from [Cipulot/EC60](https://github.com/Cipulot/EC60) ([GPL-2.0](firmware/LICENSE.GPL-2.0) / [EC60 hardware license](hardware/ec60-nrf52840/LICENSE.EC60)) and [fredlb/felk60](https://github.com/fredlb/felk60), with USB-C daughterboard files from [Unified-Daughterboard/UDB-C-JSH](https://github.com/Unified-Daughterboard/UDB-C-JSH/tree/2b6c52aa2de6f9f60ca99c6250e4bdf01e8f4eea) ([MIT](hardware/usb-daughterboard/LICENSE.upstream)). Upstream attribution, licenses, KiCad filenames, and library identifiers are retained. Historical pre-CORNER-07 iterations remain accessible in [Git history](https://github.com/wZuck/YETI60/blob/55e544c34cd60b2066ff665839c5c3e544cc7021/docs/audit/README.md).
