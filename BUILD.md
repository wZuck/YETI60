English | [Chinese](BUILD.zh-CN.md)

# YETI60 E73 (CORNER-07) — Master Guide Index

**Selected E73 Design**: **CORNER-07** (`Ebyte E73-2G4M08S1C` front-mounted in the unused lower-right HHKB corner, ordinary 4-layer `1.6 mm` FR-4 mainboard, **M05** bottom shell with `J2`/`J4` service covers, 9-wire SH harness, and unchanged **UDB C5 JSH** USB-C daughterboard).

> [!IMPORTANT]
> **Engineering Review Status**: Native KiCad routing/DRC, CAM Gerber/stencil readback, 3D harness/retainer geometry, and matching ZMK/SAADC firmware pass automated checks. Factory CAM/DFM approval, custom battery pack sign-off, resin/adhesive/plate sample fit, and physical first-article electrical/RF/thermal acceptance remain open (`python3 scripts/check_e73_delivery.py --require-release` intentionally returns non-zero while these gates remain open).

All E73 documentation is separated into **Purchasing**, **Installation**, and **Development** below. For a self-contained offline snapshot of all manufacturing files and HTML guides, open [`delivery/YETI60-E73/index.html`](delivery/YETI60-E73/index.html) ([Markdown entry](delivery/YETI60-E73/START-HERE.md)). For the separate Raytac variant, see [`variants/raytac/BUILD.md`](variants/raytac/BUILD.md).

---

## 1. Purchasing & Manufacturing Guides

Use these guides to count existing stock, buy electronic/mechanical parts, and submit PCB, stencil, CNC, SLA 3D-printing, and battery orders.

| Guide | What it covers |
|---|---|
| **[Purchasing & Manufacturing Overview](docs/purchasing/README.md)** | Complete per-keyboard shopping checklist, assembly vs loose-part rules, and order sequence |
| **[Electronic BOM, Hardware & Inventory](docs/purchasing/bom-and-inventory.md)** | Full 75-part mainboard BOM (8 stock / 67 buy), [purchase CSV](hardware/e73-hhkb-corner/mainboard-purchase.csv), optional 7-part bare C5 BOM, M01–M21 mechanical hardware, consumables, and shared tools |
| **[PCB, Stencil, CNC & 3D Printing Ordering](docs/purchasing/pcb-and-mechanical-ordering.md)** | JLCPCB ordinary 4-layer settings, 0.12 mm Top+Bottom stencil settings, 304 stainless plate & brass standoffs, and the M05 relieved-trial SLA upload list |
| **[Protected 1S Battery Pack RFQ](docs/purchasing/battery-pack-rfq.md)** | `YETI60-BAT-1600-1S` (`≤85 × 43 × 4.8 mm`) supplier drawing, 4.16–4.23 V / 500 mA ratings, independent 15–43 °C cutoff, separate 10k NTC, and SH3 lead lengths |

---

## 2. Installation, Assembly & Calibration Guides

Follow these step-by-step operational guides once bare boards, components, and mechanical samples arrive.

| Stage | Guide |
|---|---|
| **Overview & Views** | **[Installation Roadmap & 3D Assembly Views](docs/installation/README.md)** — Assembled, exploded, interior harness, case-underside, and PCB-underside views |
| **Stage 1: Soldering** | **[Bare-PCB Reflow & Bench Bring-Up](docs/installation/01-pcb-soldering.md)** · [12-Step Illustrated Guide](docs/assembly/e73-corner/soldering.md) ([Web HTML](docs/assembly/e73-corner/soldering.html)) — Two-sided paste rules (`B.Paste` back + `F.Paste` `U1`), hidden thermal lands, and current-limited 5 V checks |
| **Stage 2: Firmware** | **[SWD Flashing, 60-Key Calibration & BLE Usage](docs/installation/02-firmware-and-calibration.md)** — `J3` pogo pinout, `calibrator.hex` initial flash, 60-key USB serial capture, settings-preserving `normal.hex` update, and BLE profile recovery |
| **Stage 3: Case & Harness** | **[M05 Shell Prep, Inserts & 9-Wire Harness](docs/installation/03-case-and-harness.md)** · [16 Retainers & 17 Films Reference](docs/installation/retainers.md) — SLA bore finishing, cold-bonded inserts, carrier trimming, wire crimping/winding, and inert battery gauge fit |
| **Stage 4: Switch Stack** | **[Plate Coupon, NiZ Switches, Stabilizers & Gaskets](docs/installation/04-switches-and-plate.md)** — 1U/2.25U/6U coupon check, GMK plate stabilizers + `95.25 mm` 6U wire, 60 NiZ domes/springs, 28 standoffs (`H26` omitted), and `2.0 / 1.2 mm` gaskets |
| **Stage 5: Service** | **[Access Covers, Service Tools & Safe Disassembly](docs/installation/05-service-and-disassembly.md)** · [Parallel-Jaw Tool](docs/installation/service-tool.md) · [Parking Supports](docs/installation/parking-support.md) — `J2`/`J4` unmating and 25 mm vertical deck lift |

---

## 3. Development, Engineering & Validation Guides

Use these guides to inspect or modify KiCad/CAD/firmware sources, understand engineering calculations, or record physical first-article test data.

| Area | Guide |
|---|---|
| **Architecture & Build** | **[Developer & Engineering Guide](docs/development/README.md)** · [KiCad Project & Revision Check](docs/development/project-files.md) · [Offline Bundle Guide](docs/development/delivery-guide.md) · [Firmware Core & Target](firmware/README.md) · [Mechanical CAD Overview](mechanical/README.md) |
| **Design Reviews** | [CORNER-07 Placement & Routing Review](docs/development/corner-review.md) · [Power Budget, Charging & PCB Process](docs/development/power-and-process.md) · [Drill, Mask & Stencil Apertures](docs/development/aperture-review.md) · [9-Wire Routing Study](docs/development/harness-study.md) · [Closed-Case Service Study](docs/development/case-service-study.md) |
| **First-Article Validation** | **[12-Stage First-Article Checklist & Key Matrix](docs/development/first-article-checklist.md)** · [Open-Bench Power, NTC Simulator & Inrush](docs/development/bench-power-test.md) · [12 Mb/s USB Signal Test](docs/development/usb-signal-test.md) · [2–3 m BLE Range & Window-Plate Trial](docs/development/ble-range-test.md) |
