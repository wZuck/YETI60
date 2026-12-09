English | [Chinese](START-HERE.zh-CN.md)

# Start Here — YETI60 Quick-Start Roadmap

Choose one hardware variant and keep its PCB, plate, shell, harness, and firmware together. Both variants reuse the existing **UDB C5 JSH** USB-C daughterboard.

## Option A: E73 CORNER-07 (Primary Root Design)

Follow these five stages in order:

1. **Purchase & Fabricate** — Count stock, buy the 67 net mainboard parts + mechanical kit, submit the 4-layer PCB / two-sided 0.12 mm stencils / CNC plate / **M05 relieved-trial** SLA shell & guide blanks, and source a protected 3-wire (`10k` NTC) battery pack (custom RFQ or DIY off-the-shelf rules):
   - [Purchasing & Manufacturing Overview](docs/purchasing/README.md)
   - [75-Part BOM & Inventory Plan](docs/purchasing/bom-and-inventory.md) · [PCB, Stencil & 3DP Ordering](docs/purchasing/pcb-and-mechanical-ordering.md) · [Battery Pack Spec & DIY Rules](docs/purchasing/battery-pack-rfq.md)
2. **Solder & Bench Check** — Reflow the bare mainboard in stages (`B.Paste` back parts first, then `F.Paste` `U1` E73 module) and verify 3.3 V power on an open bench without a battery:
   - [Stage 1: Bare-PCB Soldering](docs/installation/01-pcb-soldering.md) · [Illustrated 12-Step Bench Guide](docs/assembly/e73-corner/soldering.html)
3. **Flash & Calibrate** — Flash `calibrator.hex` over `J3` SWD, assemble the plate/domes/springs on an insulating bench support, capture all 60 keys, and upgrade to `normal.hex` while preserving the settings partition:
   - [Stage 2: Firmware Flashing & 60-Key Calibration](docs/installation/02-firmware-and-calibration.md)
4. **Prepare Shell, Harness & Close Case** — Cold-bond brass inserts, finish the 16 rigid retainers + 17 film pieces, crimp the 9-wire M05 harness, dry-fit with the inert battery gauge, and close the enclosure:
   - [Installation Roadmap & Views](docs/installation/README.md) · [Stage 3: Case & Harness](docs/installation/03-case-and-harness.md) · [Stage 4: Switches & Plate](docs/installation/04-switches-and-plate.md) · [Stage 5: Cover Service](docs/installation/05-service-and-disassembly.md)
5. **Verify First Article or Modify Sources** — Run first-article bench/USB/BLE/thermal checks, inspect KiCad/CAD/ZMK sources, or verify the offline delivery bundle:
   - [Developer & Validation Guide](docs/development/README.md) · [First-Article Checklist](docs/development/first-article-checklist.md) · [Offline Bundle (`delivery/YETI60-E73/`)](delivery/YETI60-E73/START-HERE.md) · [Full E73 Index](BUILD.md)

## Option B: Raytac MDBT50Q-1MV2 (`variants/raytac/`)

- [Raytac Build Handbook](variants/raytac/BUILD.md) · [PCB, Stencil & First-Article Order](variants/raytac/hardware/usb-short-route/FIRST-ARTICLE.md) · [Open-Bench Checks](variants/raytac/OPEN-BENCH.md)
