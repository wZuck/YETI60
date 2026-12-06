English | [Chinese](README.zh-CN.md)

# E73 Purchasing & Manufacturing Overview

This directory covers **everything you need to buy, machine, or 3D-print** to build one complete **YETI60 E73 (CORNER-07)** keyboard. Installation, soldering, and firmware flashing are covered separately in the [Installation Guide](../installation/README.md).

> [!IMPORTANT]
> **Prototype Review Gate**: Quantities below are **net installed quantities for one keyboard (without spares unless noted)**. Obtain factory CAM confirmation on the 4-layer PCB, qualify local SLA/plate coupons, and get supplier sign-off on the custom protected battery drawing before placing production-quantity orders.

---

## Purchasing Sub-Guides

| Step | Guide | Action |
|---|---|---|
| **1. Electronic & Mechanical BOM** | **[BOM, Hardware & Inventory Plan](bom-and-inventory.md)** | Count the 8 stocked parts, order the 67 net mainboard parts ([CSV](../../hardware/e73-hhkb-corner/mainboard-purchase.csv)), wire/JST SH terminals, M01–M21 fasteners, gaskets, films, and shared bench tools |
| **2. PCB, Stencil, CNC & 3DP Orders** | **[PCB, Stencil & Mechanical Ordering](pcb-and-mechanical-ordering.md)** | Order the ordinary 4-layer FR-4 mainboard, separate Top+Bottom `0.12 mm` stencils, `1.60 mm` 304 stainless plate + trial coupon, 28 brass standoffs, and SLA resin shells/retainer blanks |
| **3. Custom Protected 1S Battery** | **[Battery Pack RFQ & Specification](battery-pack-rfq.md)** | Send the `YETI60-BAT-1600-1S` specification (`≤85 × 43 × 4.8 mm`, `4.16–4.23 V`, `≥500 mA`, independent `15–43 °C` protection, separate `10k` NTC, SH3 leads) to battery pack vendors |

---

## Summary Checklist for One Keyboard

Do not double-count assemblies and loose components:
- Reuse the **already-made populated UDB C5 JSH** USB-C daughterboard (`0` new C5 PCBs needed; a 7-part bare-board BOM is provided in [BOM & Inventory](bom-and-inventory.md#optional-bare-c5-jsh-daughterboard-bom) only if building a spare).
- The custom protected battery pack includes its own 3-wire `SHR-03V-S` pigtail (`3 × SSH-003T-P0.2-H` contacts).

| Category | Net Installed Count | Key Specification | Where to Order / Details |
|---|---:|---|---|
| **Mainboard PCB** | 1 board | `285.0 × 94.6 mm`, ordinary 4-layer FR-4, `1.6 mm`, `JLC04161H-7628`, ENIG, tented through-vias | [PCB Order Settings](pcb-and-mechanical-ordering.md#1-mainboard-pcb-order-jlcpcb-ordinary-4-layer) |
| **Mainboard SMT stencils** | 1 top + 1 bottom | Frameless `0.12 mm` stainless steel (`F.Paste` 43 cuts + `B.Paste` 234 cuts, `JP1`/`J3` omitted) | [Stencil Order Settings](pcb-and-mechanical-ordering.md#2-two-sided-smt-stencil-order) |
| **Mainboard electronic parts** | 75 parts | **8** planned from existing stock + **67** net purchases (`U1` E73-2G4M08S1C, `U5` BQ24074, `U6` TPS63031, `U2/U4` 74HC4051, `U3` OPA350, `U7/U8` TPS22919, passives, headers) | [75-Part BOM Table](bom-and-inventory.md#2-mainboard-75-part-bom--inventory-deduction) · [CSV](../../hardware/e73-hhkb-corner/mainboard-purchase.csv) |
| **USB-C daughterboard** | 1 populated (reused) | Pinned `Unified Daughterboard C5 JSH` (`2b6c52a`), 4-layer `1.6 mm`, 7 fitted parts | Reuse existing board · [Optional bare C5 BOM](bom-and-inventory.md#optional-bare-c5-jsh-daughterboard-bom) |
| **Internal USB & power wires** | 6 wires + 4 housings + 12 contacts | `CnC Tech` 28 AWG FEP wire (`OD ≤ 0.65 mm`), `3 × SHR-04V-S`, `1 × SHR-02V-S`, `12 × SSH-003T-P0.2-H` (buy 20 contacts for spares) | [Harness Wire & Contacts](bom-and-inventory.md#1-electronic-assemblies-cables-and-battery) |
| **Protected 1S battery pack** | 1 custom pack | `YETI60-BAT-1600-1S`, `≥1600 mAh`, `≤85 × 43 × 4.8 mm` aged/cycled, `SHR-03V-S` 3-wire pigtail | [Battery Pack RFQ](battery-pack-rfq.md) |
| **SLA 3D-printed shell & guides** | 4 shell parts + 3 guide carriers | Top shell, M05 relieved-trial bottom, `J2` & `J4` covers, and 3 connected SLA carriers yielding **16** rigid retainers (+ pilot floor coupon & inert pack gauge) | [SLA Upload List](pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list) |
| **CNC plate & brass standoffs** | 1 plate + 28 standoffs | `1.55–1.60 mm` 304 stainless NiZ plate (`28 × M2×0.4` tapped holes, `H26` omitted) + trial coupon + 28 brass `M2/M1.6` standoffs (`4.50 mm` shoulder) | [Plate & Standoff CNC](pcb-and-mechanical-ordering.md#3-cnc-steel-plate-and-brass-standoffs) |
| **NiZ EC switch & keycap kit** | 60 keys + 3 stab pairs | 13 packs NiZ housings/sliders (`K01`), 13 packs conical springs (`K02`), 1 sheet 45g domes (`K03`), 3 sets GMK plate stabs (`K04`) + 6U wire (`K05`), NicePBT BoW caps (`K06`) | [Key Mechanism Kit (`K01–K07`)](bom-and-inventory.md#3-key-mechanism-shopping-list-k01k07) |
| **Fasteners, gaskets & films** | Full hardware set | Brass cold-bond inserts (`4 × M3`, `8 × M2`), `M1.6/M2/M3` screws, PEEK/insulating washers, `2.0 mm` & `1.2 mm` gasket sheets, `0.10 mm` polyimide discs, `3M 5413` tape (`17` cut films), SKUF feet, epoxy | [Case Hardware & Consumables](bom-and-inventory.md#4-enclosure-fasteners-gaskets-and-consumables) |
| **Shared bench & service tools** | 1 shared set | J-Link SWD probe + `J3` 2×3 pogo fixture, reflow/hot-air tools, multimeter, calipers, battery simulator + `J2` NTC test lead, 2 parallel-jaw service tools + 2 parking supports | [Shared Tools](bom-and-inventory.md#5-shared-bench-and-service-tools) |

---

## Recommended Ordering Sequence

1. **Pilot coupons first**: Order the `120 × 64 mm` stainless [plate trial-fit coupon](pcb-and-mechanical-ordering.md#3-cnc-steel-plate-and-brass-standoffs) alongside `K01–K06` switch/stabilizer parts, and print the [front retainer carrier + floor coupon](pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list) in your chosen SLA resin before ordering full batches.
2. **Battery RFQ in parallel**: Custom lithium pack lead times are typically longest; send the [4-point battery RFQ](battery-pack-rfq.md#sample-quotation-checklist) early while testing your assembled PCB with a bench battery simulator.
3. **PCB + two-sided stencils**: Submit the [CORNER-07 Gerber ZIP](../../delivery/YETI60-E73/01-pcb/YETI60-E73-gerbers-REVIEW.zip) and [separate stencil ZIP](../../delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip) using the ordinary 4-layer parameters, and review the factory CAM preview before paying/releasing fabrication.
