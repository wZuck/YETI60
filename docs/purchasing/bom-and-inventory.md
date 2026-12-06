English | [Chinese](bom-and-inventory.zh-CN.md)

# E73 Electronic BOM, Mechanical Hardware & Inventory Plan

This document lists every electronic component, cable, switch-mechanism item, fastener, consumable, and shared tool required for **one YETI60 E73 (CORNER-07)** keyboard, along with the current inventory deduction plan.

- **Machine-readable mainboard purchase table**: [`hardware/e73-hhkb-corner/mainboard-purchase.csv`](../../hardware/e73-hhkb-corner/mainboard-purchase.csv) (75 fitted parts across 70 BOM rows: **8** from stock, **67** net purchases)
- **Pinned component & pin contract**: [`hardware/e73-hhkb-corner/components.json`](../../hardware/e73-hhkb-corner/components.json)
- **Inventory snapshot data**: [`hardware/bom/inventory-allocation.json`](../../hardware/bom/inventory-allocation.json)

> [!NOTE]
> Quantities below are **net installed counts for one keyboard, excluding spares** unless explicitly noted in the buy column. `JP1` remains unpopulated (open) and `J3` is a bare 6-pad SWD pogo footprint, so neither requires a purchased part.

---

## 1. Electronic Assemblies, Cables, and Battery

| Item | Net Qty | Specification & Included Parts |
|---|---:|---|
| **Mainboard PCB** | 1 | YETI60 E73 CORNER-07 (`285.0 × 94.6 mm`), ordinary 4-layer FR-4, nominal `1.6 mm` (`1.6062 mm` CAD envelope), mechanical through-vias only. [Order settings](pcb-and-mechanical-ordering.md) |
| **Mainboard fitted parts** | 75 | Listed in Section 2 below (`8` planned stock + `67` net purchases). Included if ordering a populated mainboard |
| **USB-C daughterboard** | 1 populated | Reuse existing **Unified Daughterboard C5 JSH** (`2b6c52a`, `18.0 × 16.5 mm` 4-layer `1.6 mm`, 7 fitted parts). Use **C** (center), never S |
| **Internal USB harness (`C5 ↔ J4`)** | 1 (4-wire) | `2 × SHR-04V-S` housings + `8 × SSH-003T-P0.2-H` contacts + 28 AWG FEP wire (`OD ≤ 0.65 mm`). Direct 1–4 pin mapping; twist `D−`/`D+` (`285.189 mm` M05 or relieved-trial length) |
| **Power bridge (`J5 ↔ J1`)** | 1 (2-wire) | `1 × SHR-02V-S` (`J5`) + `1 × SHR-04V-S` (`J1`) + `4 × SSH-003T-P0.2-H` contacts + 28 AWG FEP wire (`OD ≤ 0.65 mm`). `J5.1 → J1.1` (VBUS), `J5.2 → J1.4` (GND), leave `J1.2`/`J1.3` empty |
| **Wire spool candidate (for USB + bridge)** | 4 colours | `CnC Tech 10064-28-1-0500-0XX-1-TS` (28 AWG, 7/0.12 mm tinned copper, FEP `OD 0.60 ±0.05 mm`): Red `-004-` (`0.75 m`), Black `-001-` (`0.75 m`), White `-002-` (`0.50 m`), Green `-007-` (`0.50 m`) |
| **Protected 1S battery pack (`J2`)** | 1 pack | Custom `YETI60-BAT-1600-1S` (`≥1600 mAh`, complete aged/cycled envelope `≤85 × 43 × 4.8 mm`), independent `15–43 °C` thermal interruption, `≥500 mA` charge rating across `4.16–4.23 V`, includes 3-wire `SHR-03V-S` pigtail (`1` Red PACK+, `2` Black PACK−, `3` Yellow separate `10k` NTC). [RFQ guide](battery-pack-rfq.md) |
| **External USB data cable** | 1 | USB-C at keyboard to host USB-C/USB-A; must carry USB 2.0 data (not charge-only) |

---

## 2. Mainboard 75-Part BOM & Inventory Deduction

### 2.1 Allocated Existing Stock (8 Parts Used, Leaving 67 to Buy)

Count actual unused parts on hand before ordering and verify capacitor effective capacitance under DC bias. In-transit items are excluded (`0` credit).

| Inventory Row | Stock MPN & Nominal Rating | Recorded Pool | Assigned CORNER-07 References | Planned Use | Remaining Pool |
|---:|---|---:|---|---:|---:|
| 48 | `Samsung CL05B104KO5NNNC` (`100 nF`, `16 V`, `X7R`, `0402`) | 100 | `C9, C11, C12, C31` | **4** | 96 |
| 57 | `Samsung CL05A105KA5NQNC` (`1 µF`, `25 V`, `X5R`, `0402`) | 50 | `C13, C48` | **2** | 48 |
| 51 | `Uniroyal 0402WGF1001TCE` (`1 kΩ`, `1%`, `62.5 mW`, `0402`) | 100 | `R17` | **1** | 99 |
| 52 | `Uniroyal 0402WGF1002TCE` (`10 kΩ`, `1%`, `62.5 mW`, `0402`) | 100 | `R26` | **1** | 99 |

### 2.2 Complete 75-Part Mainboard Table (Grouped by Value & Package)

General passive rules:
- **0402 resistors**: `±1%`, `≥50 mW`.
- **Ceramic capacitors**: `C10` (`220 pF`) must be **C0G/NP0**; all other capacitors are **X5R/X7R**, `±10%` or better, rated `≥10 V` (`16 V` / `25 V` where specified).
- **Local mechanical height & XY growth**: Components in the lower power/connector zones carry explicit maximum installed heights below the local PCB underside (including solder fillet) and `≤0.10 mm` per-side XY body/placement growth limits.

| References | Qty | Design Value / Role | Footprint / Package | Specified or Candidate MPN | Stock | Buy | Electrical & Mechanical Qualification Notes |
|---|---:|---|---|---|---:|---:|---|
| `U1` | 1 | `E73-2G4M08S1C` | `E73-2G4M08S1C` (Front) | **Ebyte E73-2G4M08S1C** | 0 | 1 | Front-mounted nRF52840 module; height above front PCB `≤3.2 mm` |
| `U2, U4` | 2 | `74HC4051` | `TSSOP-16` | **Nexperia 74HC4051PW,118** | 0 | 2 | 8-channel analog multiplexers |
| `U3` | 1 | `OPA350` | `SOIC-8` (`3.9×4.9 mm`) | **TI OPA350UA** | 0 | 1 | Rail-to-rail EC analog front-end op-amp |
| `U5` | 1 | `BQ24074RGT` | `VQFN-16-1EP` (`3×3 mm`) | **TI BQ24074RGTR** | 0 | 1 | PowerPath charger; underside height `≤1.2 mm`, XY growth `≤0.1 mm` |
| `U6` | 1 | `TPS63031DSK` | `WSON-10-1EP` (`2.5×2.5 mm`) | **TI TPS63031DSKR** | 0 | 1 | 3.3 V buck-boost regulator; underside height `≤1.0 mm`, XY growth `≤0.1 mm` |
| `U7, U8` | 2 | `TPS22919DCK` | `SOT-363` (`SC-70-6`) | **TI TPS22919DCKR** | 0 | 2 | Load switches (`AFE_EN` & divider gating) |
| `L1` | 1 | `1.5 µH` inductor | `WE-MAPI 3020` (`3×3×2 mm`) | **Wurth 74438336015** | 0 | 1 | Shielded power inductor; underside height `≤2.2 mm`, XY growth `≤0.1 mm` |
| `F1` | 1 | `1 A` fast fuse | `1206` (`Littelfuse 0466`) | **Littelfuse 0466001.NRHF** | 0 | 1 | Non-resettable fast-acting fuse; underside height `≤1.2 mm`, XY growth `≤0.1 mm` |
| `D2` | 1 | Status LED | `LED_0603_1608Metric` | Generic `0603` LED (unselected) | 0 | 1 | Polarity-matched `0603` SMD indicator LED |
| `SW1` | 1 | Reset switch | `Panasonic EVQPUL/EVQPUC` | **Panasonic EVQPUC02K** | 0 | 1 | Side-actuated SMD tactile reset switch |
| `SW100` | 1 | Power slider | `C&K JS102011SAQN` | **C&K JS102011SAQN** | 0 | 1 | SPDT power switch (isolates 3.3 V converter) |
| `J1` | 1 | `USB_POWER_IN` | `JST-SR-4` (`1.0 mm` 4-pin) | **JST SM04B-SRSS-TB(LF)(SN)** (cand.) | 0 | 1 | Verify pad layout & orientation against JST SH datasheet |
| `J2` | 1 | `PROTECTED_1S_4V2_NTC10K` | `JST SH` 3-pin side-entry | **JST SM03B-SRSS-TB(LF)(SN)** | 0 | 1 | `1` PACK+, `2` PACK−, `3` NTC; height `≤3.2 mm`, XY growth `≤0.1 mm` |
| `J4` | 1 | `USB_C5_INPUT` | `JST SH` 4-pin side-entry | **JST SM04B-SRSS-TB(LF)(SN)** | 0 | 1 | CORNER-07 USB header from C5; height `≤3.2 mm`, XY growth `≤0.1 mm` |
| `J5` | 1 | `USB_POWER_OUT` | `JST SH` 2-pin side-entry | **JST SM02B-SRSS-TB(LF)(SN)** | 0 | 1 | CORNER-07 power-bridge header to `J1`; height `≤3.2 mm`, XY growth `≤0.1 mm` |
| `C9, C11, C12, C31` | 4 | `100 nF / 16 V` | `0402` (`1005Metric`) | **Samsung CL05B104KO5NNNC** | **4** | 0 | Planned from inventory row 48; qualify effective capacitance at 3.3 V |
| `C13, C48` | 2 | `1 µF / 10–25 V` | `0402` (`1005Metric`) | **Samsung CL05A105KA5NQNC** | **2** | 0 | Planned from inventory row 57; qualify effective capacitance |
| `C10` | 1 | `220 pF` | `0402` (`1005Metric`) | Generic `0402` **C0G/NP0** `≥10 V` | 0 | 1 | Must be C0G/NP0 dielectric for AFE integrator stability |
| `C47` | 1 | `10 nF` | `0402` (`1005Metric`) | Generic `0402` X7R `≥10 V` | 0 | 1 | Purchase required |
| `C30` | 1 | `10 µF / 10 V` | `0603` (`1608Metric`) | Generic `0603` X5R/X7R `≥10 V` | 0 | 1 | Relocated beside `U1.19` (`327.8, 187.8 mm`); height `≤1.0 mm` |
| `C32` | 1 | `4.7 µF / 16 V` | `0603` (`1608Metric`) | Generic `0603` X5R/X7R `16 V` | 0 | 1 | Effective C `≥2.2 µF` at `5.25 V` DC bias; height `≤1.0 mm`, XY `≤0.1 mm` |
| `C44` | 1 | `100 nF / 16 V` | `0603` (`1608Metric`) | Generic `0603` X7R `16 V` | 0 | 1 | Underside height `≤1.0 mm`, XY growth `≤0.1 mm` |
| `C40` | 1 | `2.2 µF / 25 V` | `0805` (`2012Metric`) | Generic `0805` X5R/X7R `25 V` | 0 | 1 | Effective C `≥1.0 µF` at `5.25 V` DC bias; height `≤1.6 mm`, XY `≤0.1 mm` |
| `C41` | 1 | `22 µF / 10 V` | `0805` (`2012Metric`) | Generic `0805` X5R/X7R `≥10 V` | 0 | 1 | Effective C `≥4.7 µF` at `4.23 V` DC bias; height `≤1.6 mm`, XY `≤0.1 mm` |
| `C42, C43` | 2 | `22 µF / 10 V` | `0805` (`2012Metric`) | Generic `0805` X5R/X7R `≥10 V` | 0 | 2 | Effective C `≥4.7 µF` at `4.50 V` DC bias; height `≤1.6 mm`, XY `≤0.1 mm` |
| `C45, C46` | 2 | `22 µF / 10 V` | `0805` (`2012Metric`) | Generic `0805` X5R/X7R `≥10 V` | 0 | 2 | Effective C `≥5.0 µF` at `3.60 V` DC bias; height `≤1.6 mm`, XY `≤0.1 mm` |
| `R17` | 1 | `1 kΩ` (`1%`) | `0402` (`1005Metric`) | **Uniroyal 0402WGF1001TCE** | **1** | 0 | Planned from inventory row 51 (sets AFE gain 101 with `R16`) |
| `R26` | 1 | `10 kΩ` (`1%`) | `0402` (`1005Metric`) | **Uniroyal 0402WGF1002TCE** | **1** | 0 | Planned from inventory row 52 |
| `R3–R7, R47, R53, R54` | 8 | `100 Ω` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `100 Ω ±1%` | 0 | 8 | Row drive / damping; `R47` height `≤0.6 mm`, XY `≤0.1 mm` |
| `R8–R16, R18–R21, R23–R25, R42–R46, R48–R50` | 24 | `100 kΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `100 kΩ ±1%` | 0 | 24 | Column/control pull-downs & AFE feedback; `R45, R46` height `≤0.6 mm`, XY `≤0.1 mm` |
| `R32` | 1 | `2.2 kΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `2.2 kΩ ±1%` | 0 | 1 | Status LED current-limiting resistor |
| `R40` | 1 | `2.21 kΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `2.21 kΩ ±1%` | 0 | 1 | BQ24074 `ISET` (`357.06 / 402.71 / 445.63 mA` fast charge) |
| `R41` | 1 | `7.50 kΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `7.50 kΩ ±1%` | 0 | 1 | BQ24074 `ILIM` backup resistor |
| `R51, R52` | 2 | `1 MΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `1 MΩ ±1%` | 0 | 2 | Switched battery-voltage sense divider |
| `R55` | 1 | `69.8 kΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `69.8 kΩ ±1%` | 0 | 1 | BQ24074 `TMR` (`6.91 / 9.31 / 11.75 h` fast-charge timer) |
| `R56` | 1 | `1.69 kΩ` (`1%`) | `0402` (`1005Metric`) | Generic `0402` `1.69 kΩ ±1%` | 0 | 1 | BQ24074 `ITERM` (`16.87 / 22.94 / 29.26 mA` USB500 termination) |
| **Total** | **75** | | | | **8** | **67** | Matches [`mainboard-purchase.csv`](../../hardware/e73-hhkb-corner/mainboard-purchase.csv) |

### 2.3 Stock Items Explicitly Excluded from Substitution

The recorded order inventory contains several items that **must not** be substituted into CORNER-07 without a formal redesign:

- **`CL21A106KAYNNNE` (`10 µF / 25 V / 0805`)**: Does not satisfy `C30` (`0603` footprint) or `C41–C43, C45, C46` (`22 µF` nominal with qualified `≥4.7–5.0 µF` effective capacitance under bias).
- **`Uniroyal 0402WGF0000TCE` (`0 Ω / 0402`)**: Unused in CORNER-07 because legacy `R30/R31` links were retired by direct paired USB routing.
- **`301230` (`110 mAh` cell)**: Unsafe for the `~403 mA` (`~3.66C`) charger setting and lacks independent `15–43 °C` protection and a 3-wire NTC interface.
- **`nice!nano` / `RP2040`, `MF-MSMF075-2` (`1812` polyfuse), `USBLC6-2SC6`, `SK6812` RGB LEDs, `M1.6 × 2 mm` short screws (cannot reach through washer + PCB), `M2` 6/18 mm hex standoffs, `7U` stab wires, and `K-704N` RTV silicone**: Incompatible footprints, ratings, or reach.

### Optional: Bare C5 JSH Daughterboard BOM

Skip this table if reusing your populated C5 JSH board. If soldering a spare bare C5 PCB ([upstream Gerbers](https://raw.githubusercontent.com/Unified-Daughterboard/UDB-C-JSH/2b6c52aa2de6f9f60ca99c6250e4bdf01e8f4eea/production/UDB-C-JSH_5.0_gerbers.zip) · [local CSV](../../hardware/bom/daughterboard.csv)), two stocked `5.1 kΩ` resistors cover `R1/R2`, leaving **5 loose parts + 1 bare C5 PCB**:

| C5 Ref | Qty | Manufacturer & Specified MPN | Package | LCSC Ref | Stock | Buy | Note |
|---|---:|---|---|---|---:|---:|---|
| `D1` | 1 | FTR `SMF6.0A` | `SOD-123FL` | `C708002` | 0 | 1 | VBUS TVS diode |
| `F1` | 1 | Shenzhen JDT `ASMD1206-150` | `F1206` | `C135342` | 0 | 1 | `1.5 A` PTC fuse |
| `J1` | 1 | Korean Hroparts `TYPE-C-31-M-12` | `TYPE-C-31-M-12` | `C165948` | 0 | 1 | Unverified domestic stock excluded |
| `J2` | 1 | JST `SM04B-SRSS-TB(LF)(SN)` | `SM04B-SRSS-TB` | `C160404` | 0 | 1 | 4-pin SH side-entry header |
| `R1, R2` | 2 | Uniroyal `0402WGF5101TCE` (`5.1 kΩ`) | `R0402` | `C25905` | **2** | 0 | Planned from inventory row 55 (pool 100) |
| `U1` | 1 | TI `TPD4E05U06DQAR` | `uSON-10` | `C138714` | 0 | 1 | USB ESD array |

*(C5 BOM data: Copyright (c) 2023 Unified Daughterboard Project, [MIT license](../../hardware/usb-daughterboard/LICENSE.upstream).)*

---

## 3. Key Mechanism Shopping List (`K01–K07`)

All 60 keys (including the three stabilized keys) use ordinary central NiZ housings; do **not** buy Deskeys wide housings, MX switches, or PCB-mount stabilizers. Full mechanical datums and coupon checks are in [Stage 4: Switches & Plate](../installation/04-switches-and-plate.md).

| Code | Item & Variant Selection | Order Qty | Installed / Spare |
|---|---|---:|---|
| **K01** | [NiZ EC housing, slider & original silencing ring](https://shop.beekeeb.com/products/niz-ec-switch?variant=45023311757619) (5/pack) | **13 packs** | 65 pcs supplied → **60** installed, 5 spare |
| **K02** | [NiZ conical EC sensing springs](https://shop.beekeeb.com/products/niz-ec-switch?variant=45023311790387) (5/pack, not helper springs) | **13 packs** | 65 pcs supplied → **60** installed, 5 spare |
| **K03** | [NiZ 45g silicone dome sheet (`SKU A-25-7`)](https://flashquark.com/product/niz-keyboard-electrocapacitive-silicone-dome-sheet-104-key-45g/) | **1 sheet** | Trim **60** complete dome positions for HHKB stagger |
| **K04** | [Genuine GMK Stabilizers — **Plate mount / 2u**](https://kebo.store/products/gmk-stabilizer?variant=37169593581722) | **3 sets** | 6 side housings/stems + 2×`2U` wires (Enter, L-Shift; 1 short wire spare) |
| **K05** | [Cherry-compatible **6u** stabilizer wire](https://mech-stock.myshopify.com/products/stabiliser-wire?variant=40929412776129) (`95.25 mm` datum) | **1 wire** | Fits the 3rd `K04` pair for the centered 6U spacebar |
| **K06** | [NicePBT BoW full keycap kit](https://cannonkeys.com/products/nicepbt-bow) (must include **6.0c Centered** spacebar) | **1 kit** | **60** MX-stem keycaps (`2.25U` Enter/L-Shift, `1.75U` R-Shift, `1.5U` Backspace, `6.0c` Space) |
| **K07** | [E73 M01 304 stainless plate DXF](../../mechanical/e73-fit/yeti60-e73-niz-m01.dxf) (+ [fit coupon DXF](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.dxf)) | **1 plate** (+ 1 coupon) | Finished `1.55–1.60 mm` 304 stainless, 28 tapped `M2×0.4` holes (`H26` omitted) |

---

## 4. Enclosure, Fasteners, Gaskets, and Consumables

 note that **H26 is unused**: the PCB retains 29 native holes, so only **28** standoff/film/washer/screw sets are installed.

| ID | Part | Net Qty | Specification & Acceptance Target |
|---|---|---:|---|
| **M01** | Top shell | 1 | Derived FELK60 HHKB (`top.step`/`top.stl`), tough SLA resin, post-cured, `100%` scale |
| **M02** | M05 bottom & access covers | 3 | 1 M05 / relieved-trial bottom + 1 `J2` cover + 1 `J4` cover. [SLA upload list](pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list) |
| **M03–M08** | Plate, NiZ kit, stabilizers & keycaps | — | Covered in `K01–K07` above |
| **M09** | Brass adapter standoffs | 28 | `YETI60-STANDOFF-46` ([STEP](../../delivery/YETI60-E73/02-mechanical/standoff.step)): `OD 3.5 mm`, shoulder `4.50 ±0.03 mm`, top `M2×0.4` stud (`1.0 mm`), bottom `M1.6×0.35` blind tap (`3.2 mm` deep) |
| **M10** | Standoff insulating discs | 28 | Polyimide `0.10 ±0.02 mm`, `OD 4.5 / ID 1.8 mm` (or cut from a `≥100 × 100 × 0.10 mm` sheet) |
| **M11** | PCB mounting screws | 28 | `M1.6 × 5 mm` pan head; verify thread & head clearance |
| **M12** | PCB insulating washers | 28 | **PEEK** `OD ≤ 4.0 / ID 2.2 / thickness 0.8 mm` (never substitute metal washers) |
| **M13** | Top-shell brass inserts | 4 | Cold-bonded knurled brass `M3×0.5`, `OD 4.6 × L 3.0 mm` (finished bore `Ø4.85 ±0.05 × 3.5 mm` deep) |
| **M14** | C5 daughterboard inserts | 4 | Cold-bonded knurled brass `M2×0.4`, `OD 3.2 × L 2.5 mm` (finished bore `Ø3.35 ±0.05 × 2.9 mm` deep) |
| **M15** | Case closure screws + shims | 4 + 4 | `M3 × 5 mm` (`head Ø ≤ 5.6 mm`) + `4 × 0.30 mm` M3 flat shims (`OD 5.5–5.8 mm`) |
| **M16** | C5 mounting screws + washers | 4 + 4 | `M2 × 4 mm` + `4 × 0.30 mm` M2 insulating washers |
| **M17** | Plate gasket stock | 8 strips | Cut `4 × (33 × 3 mm)` lower pads from **`2.0 mm`** sheet (`≥150 × 50 mm`) and `4 × (33 × 3 mm)` upper pads from **`1.2 mm`** sheet (`≥150 × 50 mm`) |
| **M18** | Silicone case feet | 4 | [SKUF silicone feet](https://keeb.io/products/skuf-silicone-rubber-keyboard-feet) (`41.8 × 5.8 × 2.0 mm`, 45A, adhesive-backed; 1 pack of 8 leaves 4 spares) |
| **M19** | Structural insert adhesive | 1 small kit | Two-part epoxy compatible with post-cured SLA resin (cold-bond only; never heat-set into SLA) |
| **M20** | Battery retention & edge tape | 1 set | Nonconductive removable tape/insulation fitting within the `0.20 mm` floor-to-pack clearance budget |
| **M21** | M05 access-cover hardware | 4 + 4 | `4 ×` low-head `M2 × 0.4 × 4 mm` socket screws (`head Ø ≤ 3.90 mm, H ≤ 1.50 mm`, e.g., SUNCO low-head) + `4 ×` `Ø3.2 × 2.5 mm` brass `M2` cold-bond inserts |
| **Retainers** | Rigid guides + retention films | 16 + 17 | 16 SLA rigid guides (from 3 connected carriers) + 1 roll candidate **3M 5413** polyimide tape (`measured total thickness ≤ 0.075 mm`, cut to **17** template pieces) |

---

## 5. Shared Bench and Service Tools

One set of tools can be shared across multiple keyboards:

| Tool / Fixture | Qty | Purpose & Key Requirement |
|---|---:|---|
| **SEGGER J-Link SWD probe + `J3` pogo fixture** | 1 + 1 | 3.3 V target logic (`VTref` on `J3.1`, do not back-power) + `2×3` `1.27 mm`-pitch spring-pin jig. [Pinout](../installation/02-firmware-and-calibration.md) |
| **Reflow / hot-air station, solder paste, flux & cleaner** | 1 set | Required only for self-assembling SMD `0402` parts and hidden bottom pads (`U1`, `U5`, `U6`) |
| **Multimeter, calipers & thickness micrometer** | 1 each | Continuity/short checks, `≤0.075 mm` tape verification, `1.55–1.60 mm` plate & `≤4.80 mm` battery envelope checks |
| **Low-torque precision drivers (`M1.6 / M2 / M3`) & insulated pick** | 1 set | Fastener torque control + toggling `SW100` through the underside slot |
| **Bore-finishing reamers/drills (`Ø4.85` & `Ø3.35 mm` with depth stops)** | 1 set | Required if the SLA print shop supplies unfinished pilot bores |
| **M05 parallel-jaw service tools + parking supports** | 2 + 2 | One tool and one support per port (`J2` & `J4`) for safe connector release and 25 mm deck lift. [Service guides](../installation/05-service-and-disassembly.md) |
| **Current-limited 5 V supply, bipolar 3.7 V battery simulator & `J2` NTC test lead** | 1 set | Open-bench bring-up and charger TS trip verification (`SHR-03V-S` + SP3T switch + `2.2 kΩ / 10 kΩ / 33 kΩ ±1%` resistors). [Bench test guide](../development/bench-power-test.md) |
