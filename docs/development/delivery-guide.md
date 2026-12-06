English | [Chinese](delivery-guide.zh-CN.md)

# YETI60 E73 — Consolidated Delivery Guide

This is the entry guide for the self-contained **E73 CORNER-07** offline delivery package (`delivery/YETI60-E73/`). Keep all subdirectories together when sharing or archiving. Run `python3 verify.py` inside the unpacked folder anytime to verify SHA-256 checksums, ZIP archives, firmware identity, and local links using Python 3's standard library alone ([`manifest.json`](../../delivery/YETI60-E73/manifest.json)).

> [!IMPORTANT]
> **Engineering Review Snapshot (Order Release Open)**: The bundled CORNER-07 PCB, two-sided `0.12 mm` stencils, M05 relieved-trial shell & guide carriers, 9-wire harness table, and normal/calibrator HEX images share verified source digests. Factory CAM confirmation, custom battery pack sign-off, resin/plate sample fit, and physical first-article electrical/RF/thermal tests remain open.

---

## 1. Purchasing & Fabrication (`01-pcb/`, `02-mechanical/`, `03-bom/`)

| Task | Bundled Document / Production File |
|---|---|
| **Order 4-layer PCB, `0.12 mm` stencils, CNC plate & SLA prints** | [PCB, Stencil, CNC & 3DP Ordering Guide](../purchasing/pcb-and-mechanical-ordering.md) · [M05 Relieved-Trial STL Upload List](../purchasing/pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list) |
| **Buy 75 mainboard parts (8 stock / 67 buy), hardware & tools** | [Electronic BOM, Hardware & Inventory](../purchasing/bom-and-inventory.md) · [75-Part Purchase CSV](../../hardware/e73-hhkb-corner/mainboard-purchase.csv) |
| **Quote & qualify the custom protected 1S battery pack** | [Protected 1S Battery Pack RFQ (`YETI60-BAT-1600-1S`)](../purchasing/battery-pack-rfq.md) |
| **Inspect or open the editable KiCad project** | [KiCad Project & Revision Check](project-files.md) |

---

## 2. Installation, Assembly & Calibration (`02-mechanical/`, `04-assembly/`, `05-firmware/`)

| Stage | Bundled Operational Guide |
|---|---|
| **Overview & 3D Views** | [Installation Roadmap & 5 Assembly Views](../installation/README.md) |
| **Stage 1: Bare-PCB Soldering** | [12-Step Illustrated Soldering Guide](../assembly/e73-corner/soldering.md) · [Interactive Web Guide](../assembly/e73-corner/soldering.html) |
| **Stage 2: SWD Flashing & Calibration** | [SWD Flashing, 60-Key Calibration & BLE Operation](../installation/02-firmware-and-calibration.md) |
| **Stage 3: Shell, Inserts & 9-Wire Harness** | [M05 Shell Inspection, Inserts & 9-Wire Harness](../installation/03-case-and-harness.md) · [16 Retainers & 17 Films Reference](../installation/retainers.md) |
| **Stage 4: Plate, Switches & Stabilizers** | [Plate Coupon, NiZ Switches, Stabilizers & Gasket Stack](../installation/04-switches-and-plate.md) |
| **Stage 5: Service Tools & Parking** | [Parallel-Jaw Service Tool](../installation/service-tool.md) · [Plug Parking Supports](../installation/parking-support.md) |

---

## 3. Engineering Review & First-Article Validation (`06-validation/`)

| Check | Bundled Review / Test Protocol |
|---|---|
| **Master 12-stage physical sign-off** | [First-Article Checklist & Key-by-Key Matrix](first-article-checklist.md) |
| **Open-bench power, NTC simulator & attach inrush** | [Bench Power & Charging Test](bench-power-test.md) |
| **USB 12 Mb/s signal quality & BLE 2–3 m range** | [USB Full-Speed Signal Test](usb-signal-test.md) · [BLE Range & Window-Plate Trial](ble-range-test.md) |
| **Electrical, CAM, thermal & mechanical CAD proofs** | [CORNER-07 Placement Review](corner-review.md) · [Power & Process Review](power-and-process.md) · [Drill, Mask & Stencil Review](aperture-review.md) · [9-Wire Routing Study](harness-study.md) · [Closed-Case Service Study](case-service-study.md) |
