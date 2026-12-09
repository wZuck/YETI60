English | [Chinese](pcb-and-mechanical-ordering.zh-CN.md)

# E73 PCB, Stencil, CNC & 3D Printing Ordering Guide

Use these parameters to submit factory orders for the **E73 CORNER-07** mainboard PCB, two-sided SMT stencils, CNC metal hardware, and SLA 3D-printed enclosure/retainer parts. Post-delivery bore finishing and assembly steps are in [Stage 3: Case & Harness](../installation/03-case-and-harness.md).

> [!IMPORTANT]
> **Engineering Review Only**: Always inspect the fabricator's CAM preview, stack-up offer, mask registration, and local SLA/plate coupons before approving production runs. Consult the [Purchasing Overview](README.md) for electronic components and fasteners.

---

## 1. Mainboard PCB Order (JLCPCB Ordinary 4-Layer)

Upload [`01-pcb/YETI60-E73-gerbers-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-gerbers-REVIEW.zip) (exported from [`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb)). Stop immediately if the ordering portal imports only 2 layers or alters the board outline.

| Order Field | Selection / Requirement |
|---|---|
| **Mainboard quantity** | Install `1` per keyboard; order the factory minimum (e.g., 5 pcs) |
| **Daughterboard quantity** | **`0` new boards** — reuse your existing UDB C5 JSH daughterboard |
| **Base material / layers** | FR-4 / **4 copper layers** (`F.Cu`, `In1.Cu`, `In2.Cu`, `B.Cu`) |
| **Board outline** | **`285.0 × 94.6 mm`** (`Edge.Cuts`, slots, and holes at 1:1 without scaling) |
| **PCB thickness** | **`1.6 mm` nominal** (assembly checked across `1.44–1.76 mm`) |
| **Controlled stack-up** | **`JLC04161H-7628`** (outer `1 oz / 35 µm`, inner `0.5 oz / 15.2 µm`; match [`01-pcb/process-spec.json`](../../delivery/YETI60-E73/01-pcb/process-spec.json)) |
| **Surface finish** | **ENIG** (electroless nickel immersion gold — required for flat EC electrodes and fine QFN/WSON lands) |
| **Via process** | **Mechanically drilled through-vias only**, **tented on both sides** (`0.30 mm` minimum drill / `0.50 mm` minimum land; **no** blind/buried/laser vias, resin fill, or copper capping) |
| **Solder mask & silkscreen** | Retain supplied mask islands (`U5`, `U6`, `C42`, `SW1`) and reference/pin legends |
| **Electrical test** | Flying-probe open/short test verified against included [`EC60-nRF52840.d356`](../../delivery/YETI60-E73/01-pcb/gerbers/EC60-nRF52840.d356) IPC-D-356A netlist |
| **Bundled stencil / PCBA** | Leave **OFF** on the PCB order form (order stencils separately in Section 2; `placements.csv` has the 75 fitted parts for reference, not turnkey PCBA) |

**CAM verification summary** ([`cam-ordinary.json`](../../delivery/YETI60-E73/06-validation/cam-ordinary.json) · [`aperture-review.md`](../development/aperture-review.md)):
- Closed `285.0 × 94.6 mm` profile (40 segments/arcs), **852** through-vias, **4,718** copper trace segments and arcs, **584** flashed SMD/via lands, 1 plated round hole, 2 plated `2.20 × 5.00 mm` slots, 30 NPTH holes, and **1,457** IPC-D-356A netlist records match the native KiCad PCB.
- Minimum nominal via-drill-to-opening clearance is **`0.230 mm`** (`≥0.0587 mm` conservative drill reserve). Ask the factory CAM engineer to confirm solder-mask registration and the `U5`/`U6` exposed-pad mask islands. Refs: [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities/) · [stack-ups](https://jlcpcb.com/impedance) · [Gerber prep](https://jlcpcb.com/blog/prepare-perfect-gerber-files).

---

## 2. Two-Sided SMT Stencil Order

Submit [`01-pcb/YETI60-E73-stencils-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip) as a standalone **SMT Stencil** order ([JLCPCB stencil guide](https://jlcpcb.com/help/article/how-to-order-a-stencil)). It contains `F_Paste.gtp` (`U1` only), `B_Paste.gbp` (all 74 back-side parts with `JP1` and `J3` omitted), and `Edge_Cuts.gm1` for alignment.

| Stencil Field | Selection |
|---|---|
| **Stencil type & sides** | Frameless 304 laser-cut stainless steel; **Top + Bottom on Separate Stencils** (`1` Top sheet + `1` Bottom sheet) |
| **Dimensions** | Standard **`380 × 280 mm`** (custom size OFF; confirm `≥285.0 × 94.6 mm` usable area, JLCPCB lists `290 × 190 mm`) |
| **Foil thickness** | Select by customer: **`0.12 mm`** on **both** sheets |
| **Fiducials / coating** | No fiducials, standard electropolished/brushed finish, no nano-coating |
| **Pattern orientation** | Single board per sheet, long edge parallel to sheet long edge |

Copy-paste into the stencil order remarks:

> `YETI60 E73 CORNER-07. Cut the supplied F_Paste and B_Paste layers 1:1 and preserve all aperture shapes and split thermal-pad windows. Use Edge.Cuts for alignment only. Keep JP1 and J3 uncut. Please send a cutting preview identifying Top and Bottom before laser cutting.`

**Aperture ratio check** (`Area Ratio = Area / (Perimeter × Thickness)`, TI `0.66` minimum target; [`cam-apertures.json`](../../delivery/YETI60-E73/06-validation/cam-apertures.json) · [TI SLUA271C §4.3](https://www.ti.com/lit/an/slua271c/slua271c.pdf)):
- **Front (`F.Paste`, `U1` only)**: **43** cuts, minimum ratio **`2.000`** at `0.12 mm` (`0` cuts below `0.66`).
- **Back (`B.Paste`, limiting pad at `U5`)**: **234** cuts, minimum ratio **`0.742`** at `0.12 mm` (`0` cuts below `0.66` at `0.12 mm`, vs `16` cuts below `0.66` if ordered at `0.15 mm` — always select **`0.12 mm`**!).

---

## 3. CNC Steel Plate and Brass Standoffs

Order metal parts in millimetres at `100%` scale. Cut and test the small coupon with received `K01–K06` switch/stabilizer samples before running full plates.

| Item (Net Qty) | Production File | Material & Machining Specification |
|---|---|---|
| **Trial-fit coupon (1)** | [`02-mechanical/plate-fit-coupon.dxf`](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.dxf) | `120 × 64 mm`, **304 stainless steel**, finished thickness **`1.55–1.60 mm`**, internal corner radius `≤0.30 mm`, deburred. [Coupon checks](../installation/04-switches-and-plate.md#1-trial-fit-coupon-inspection) |
| **Full switch plate (1)** | [`02-mechanical/steel-plate.dxf`](../../delivery/YETI60-E73/02-mechanical/steel-plate.dxf) | **304 stainless steel**, CAD `1.60 mm` / finished **`1.55–1.60 mm`**, 60 switch cutouts, 3 plate-stabilizer cutouts, and **28 tapped `M2 × 0.4` holes** (`H26` omitted). Not a PCB or resin print |
| **Brass standoffs (28)** | [`02-mechanical/standoff.step`](../../delivery/YETI60-E73/02-mechanical/standoff.step) · [`assembly-spec.json`](../../delivery/YETI60-E73/02-mechanical/assembly-spec.json) | Machined brass (`YETI60-STANDOFF-46`): `OD 3.5 mm`, shoulder **`4.50 ±0.03 mm`**, top `M2 × 0.4` external stud (`1.0 mm`), bottom `M1.6 × 0.35` internal blind tap (`3.2 mm` deep) |

---

## M05 relieved trial STL upload list

> [!TIP]
> **Recommended First-Article Baseline**: Use the **M05 relieved-trial** bottom shell, enlarged front guides, and relieved wire-length table below as your primary first-article build set. (Standard non-relieved M05 files remain in the repo only for precision-channel reference.)

For the M05 relieved trial, quote one copy of each mandatory STL below as separate items in **tough engineering SLA resin** at **`100%` scale in millimetres** (do not rescale or add arbitrary shrinkage factors; keep supports off mating ledges, cover pockets, wire channels, and insert bores, and fully post-cure). Print the front guide carrier and pilot floor coupon first to confirm fit before printing the full bottom shell. Keep the relieved bottom, enlarged front guides, and relieved wire lengths together as a matched set ([standard M05 vs relieved trial details](../installation/03-case-and-harness.md)).

| Category | Direct STL Upload Link | Qty per STL | Units / Scale | Yield & Purpose |
|---|---|---:|---|---|
| Shell model (1 of 4) | [`02-mechanical/top.stl`](../../delivery/YETI60-E73/02-mechanical/top.stl) | 1 | `mm` / 100% | Derived FELK60 HHKB top shell |
| Shell model (2 of 4) | [`02-mechanical/service-case-m05/relieved-trial/bottom-m05-relieved-REVIEW.stl`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/relieved-trial/bottom-m05-relieved-REVIEW.stl) | 1 | `mm` / 100% | M05 relieved-trial bottom shell |
| Shell model (3 of 4) | [`02-mechanical/service-case-m05/cover-J2-REVIEW.stl`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/cover-J2-REVIEW.stl) | 1 | `mm` / 100% | Removable `J2` battery access cover |
| Shell model (4 of 4) | [`02-mechanical/service-case-m05/cover-J4-REVIEW.stl`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/cover-J4-REVIEW.stl) | 1 | `mm` / 100% | Removable `J4` USB access cover |
| Guide carrier (1 of 3) | [`02-mechanical/front-retainer-coupon/M05-front-guides-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-guides-SLA-COUPON.stl) | 1 | `mm` / 100% | Connected carrier yielding **4** enlarged front USB guides |
| Guide carrier (2 of 3) | [`02-mechanical/retained-guide-blanks/M05-case-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-case-guides-SLA-BLANKS.stl) | 1 | `mm` / 100% | Connected carrier yielding **5** case guides (`3 USB-R + 2 BAT-R`) |
| Guide carrier (3 of 3) | [`02-mechanical/retained-guide-blanks/M05-power-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-power-guides-SLA-BLANKS.stl) | 1 | `mm` / 100% | Connected carrier yielding **7** PCB power-bridge guides |
| Separate pilot floor coupon | [`02-mechanical/front-retainer-coupon/M05-front-floor-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-floor-SLA-COUPON.stl) | 1 (pilot) | `mm` / 100% | Local floor-recess sample for first-article front-guide check |

- **Matched 9-wire harness lengths for the relieved trial**: [`02-mechanical/service-case-m05/relieved-trial/wire-lengths-relieved.csv`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/relieved-trial/wire-lengths-relieved.csv)
- **Carrier finishing & film templates**: [Retainer Finishing & 17-Film Reference](../installation/retainers.md)

---

## Optional Test & Service Fixtures to Print

For dry-fit verification and safe connector extraction, also print these insulating resin fixtures (`100%` scale in `mm`):

- **Inert battery fit gauge (`85.00 × 43.00 × 4.80 mm`)**: [STEP](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.step) / [STL (`02-mechanical/service-case-m05/pack-gauge/`)](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.stl) — [Dry-fit usage](../installation/03-case-and-harness.md#2-inert-battery-fit-gauge)
- **M05 parallel-jaw service tools (2 sets, 4 printed grips + 4 `0.60 mm` stainless blades)**: [Parallel-Jaw Tool Guide](../installation/service-tool.md)
- **M05 plug parking supports (`J2` & `J4` carriers + rod shelves)**: [Parking Supports Guide](../installation/parking-support.md)
