English | [Chinese](README.zh-CN.md)

# E73 Installation, Assembly & Calibration Roadmap

This directory walks through building, flashing, calibrating, assembling, and servicing one **YETI60 E73 (CORNER-07)** keyboard from received parts. If you still need to buy components or submit PCB/3DP/CNC orders, start with the [Purchasing Guide](../purchasing/README.md).

![Assembled YETI60 E73 CORNER-07](../../renders/e73-corner-assembly/assembled.png)

> [!TIP]
> **No Enclosure Needed for Early Bench Bring-Up**: Stages 1 and 2 (`3.3 V` bring-up, `J3` SWD flashing, USB enumeration, BLE pairing, and open-frame 60-key EC calibration) are performed **outside the shell** on insulating standoffs/supports. Never connect a real battery pack until open-bench power checks pass.

---

## Five-Stage Installation Sequence

| Stage | Guide | Summary of Work |
|---|---|---|
| **Stage 1** | **[Bare-PCB Soldering & Bench Bring-Up](01-pcb-soldering.md)** · [12-Step Illustrated Guide](../assembly/e73-corner/soldering.md) ([Web HTML](../assembly/e73-corner/soldering.html)) | Inspect bare PCB, reflow back-side `B.Paste` power/analog parts (`U5`, `U6` split thermal pads), reflow front-side `F.Paste` `U1` (`E73` hidden bottom lands), and verify current-limited `5 V → 3.3 V` rails |
| **Stage 2** | **[SWD Flashing, 60-Key Calibration & BLE Operation](02-firmware-and-calibration.md)** | Program `calibrator.hex` via `J3` 6-pin pogo pads, fit the plate/domes/springs on an open bench, capture all 60 keys over USB serial, and upgrade to `normal.hex` while preserving `0xF0000–0xFFFFF` settings |
| **Stage 3** | **[M05 Shell Inspection, Inserts & 9-Wire Harness](03-case-and-harness.md)** · [16 Retainers & 17 Films](retainers.md) | Inspect cured SLA shells, finish bores and cold-bond `4 × M3` + `8 × M2` brass inserts, trim the 3 SLA guide carriers, cut 17 polyimide films, crimp/twist the 9-wire harness, and dry-fit with the inert pack gauge |
| **Stage 4** | **[Plate Coupon, NiZ Switches, Stabilizers & Gasket Stack](04-switches-and-plate.md)** | Verify 1U/2.25U/6U coupon fit, clip 3 GMK plate stabilizer pairs + `95.25 mm` 6U wire, fit 60 NiZ housings/sliders/domes/conical springs, fasten 28 insulated standoffs (`H26` empty), and adhere `2.0 / 1.2 mm` gaskets |
| **Stage 5** | **[Access Covers, Service Tools & Safe Disassembly](05-service-and-disassembly.md)** · [Parallel-Jaw Tool](service-tool.md) · [Parking Supports](parking-support.md) | Route/mate `J4`/`J2` through underside service ports, verify straight 25 mm vertical deck lift with parked connectors, close the shell with `4 × M3×5` screws + shims, and fit `J2`/`J4` covers + SKUF feet |

---

## Reference 3D Assembly Views

The rendered views below bind the native CORNER-07 PCB (73 native component models + `U1`/`SW100` design envelopes; [`renders/e73-corner-assembly/manifest.json`](../../renders/e73-corner-assembly/manifest.json)), `M01` stainless plate, FELK60-derived top shell, and **M05 relieved-trial** bottom shell with its 2 access covers and 9 routed wires at `1:1` millimetre scale.

### 1. Exploded Stack (Bottom to Top)

Read upward: `J2`/`J4` covers and 4 SKUF feet → M05 bottom shell, C5 daughterboard, battery pack & case guides → 9-wire harness → mainboard PCB → 28 insulated brass standoffs (`H26` omitted) → 60 conical springs & 45g dome sheet → `1.60 mm` 304 stainless plate (`2.0 mm` lower / `1.2 mm` upper gaskets) → 3 plate-stabilizer pairs & 60 NiZ housings/sliders → top shell → 60 keycaps.

![Exploded YETI60 with wiring and hardware](../../renders/e73-corner-assembly/exploded.png)

### 2. Lower Shell Interior & Seated 9-Wire Route (PCB Hidden)

Shows the seated C5 daughterboard, `85 × 43 × 4.8 mm` battery envelope, 16 rigid retainers (including enlarged front USB guides in relieved floor seats), and all 9 conductors (`4` USB + `2` power bridge + `3` battery leads). Note that the `PWR-*` clips shown mid-air mount to the underside of the hidden PCB.

![C5, pack and nine-wire route before installing the PCB](../../renders/e73-corner-assembly/interior.png)

### 3. M05 Underside & Removable Service Covers

Shows the flush `J4` (left/wider, carries the right-rear foot recess) and `J2` (right/narrower) access covers secured by four low-head `M2 × 4 mm` screws.

![M05 underside with both access covers installed](../../renders/e73-corner-assembly/case-underside.png)

### 4. Mainboard Underside (`B.Cu` Populated Side)

All 74 non-module fitted components (`U2–U8`, `L1`, `F1`, `J1`, `J2`, `J4`, `J5`, `SW1`, `SW100`, `D2`, passives) and the `J3` 6-pad SWD target pattern sit on the underside; only `U1` (`E73-2G4M08S1C`) sits on the front lower-right corner.

![Components on the mainboard underside](../../renders/e73-corner-assembly/pcb-underside.png)
