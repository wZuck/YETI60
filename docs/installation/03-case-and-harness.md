English | [Chinese](03-case-and-harness.zh-CN.md)

# Stage 3: M05 Shell Inspection, Inserts & 9-Wire Harness

This guide covers inspecting your post-cured **M05** SLA enclosure parts, finishing blind bores, cold-bonding brass inserts, building the matched **9-wire SH harness**, and running an unpowered dry-fit with the inert battery gauge before installing live electronics.

- **Ordering & SLA upload list**: [PCB, Stencil & 3DP Ordering](../purchasing/pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list)
- **Detailed retainer & film cutting guide**: [16 Rigid Retainers & 17 Films](retainers.md)

![M05 underside with the J2 and J4 covers removed](../../hardware/e73-hhkb-corner/audit/m05-access-exploded.png)

---

## 1. Receiving Inspection, Bore Finishing & Cold-Bonded Inserts

Standard SLA tolerances (`±0.20 mm` below `100 mm`, `±0.30%` above `100 mm`, `±0.30 mm` on holes; [JLC3DP §10](https://jlc3dp.com/help/article/3d-printing-design-guideline)) are looser than YETI60's **`±0.15 mm`** functional datum target ([`m05-print-fit.json`](../../delivery/YETI60-E73/06-validation/m05-print-fit.json)). Inspect all four fully post-cured shell pieces (`top`, `bottom-m05` or `bottom-m05-relieved`, `cover-J2`, `cover-J4`) before bonding hardware:

| Feature | Inspection & Bore-Finishing Target | Hardware Installed |
|---|---|---|
| **Shell registration & 4× M3 closure** | Nominal `300 × 90 mm` rectangle, `Ø3.40 mm` lower passages. Finish 4 upper blind bores to **`Ø4.85 ±0.05 mm × 3.50 mm` deep** | Cold-bond `4 × M3×0.5` knurled brass inserts (`OD 4.6 × 3.0 mm`); close later with `4 × M3×5` screws + `0.30 mm` shims (`OD 5.5–5.8 mm`) |
| **Optional binding M3 lower-passage relief** | Only if cured shells mate cleanly by hand while `M3×5` screws bind in the lower passages (original passage `≤Ø3.70 mm`): fixture-ream coaxial passage to **`Ø3.90 ±0.05 mm`** and head counterbore to **`Ø6.80 ±0.05 mm`** (preserving `Z = 2.59 mm` seat depth) | Leaves `≥0.50 mm` outer resin wall and `2.15 mm` seat thickness |
| **C5 daughterboard mount & USB-C port** | Verify `14 × 12.5 mm` hole rectangle and full external USB-C plug insertion without rubbing. Finish 4 blind bores to **`Ø3.35 ±0.05 mm × 2.90 mm` deep** | Cold-bond `4 × M2×0.4` brass inserts (`OD 3.2 × 2.5 mm`); mount C5 with `4 × M2×4` screws + `0.30 mm` insulating washers |
| **`J2` & `J4` access covers** | Hole centers `25.35 mm` (`J2`) and `17.00 mm` (`J4`), `0.35 mm`/side perimeter gap. Finish 4 blind bores from local seating shelf to **`Ø3.35 ±0.05 mm × 2.90 mm` deep** | Cold-bond `4 × M2×0.4` brass inserts (`OD 3.2 × 2.5 mm`) recessed **`0.30 mm`** below shelf; fasten with `4 ×` low-head `M2×4` screws (`head Ø ≤ 3.90, H ≤ 1.50 mm`). Stick the right-rear SKUF foot wholly inside the `J4` cover pocket leaving both screw heads exposed |

> [!CAUTION]
> **Never heat-set inserts into thermoset SLA resin.** Use resin-compatible two-part structural epoxy on an empty shell, keep adhesive completely out of internal threads and wire channels, and allow full cure before bringing electronics or the battery nearby.

---

## 2. Inert Battery Fit Gauge

Before placing a live lithium pack in the pocket, verify mechanical and lead clearance with the printed insulating gauge ([STL](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.stl) · [STEP](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.step) · [`m05-pack-gauge.json`](../../delivery/YETI60-E73/06-validation/m05-pack-gauge.json)):

1. Label the print **`MECHANICAL TEST ONLY`** and verify with calipers that it measures the full **`85.00 × 43.00 × 4.80 mm`** limit (an undersized print cannot validate maximum-envelope clearance).
2. Crimp a dedicated dummy `J2` pigtail (`1 × SHR-03V-S` + `3 × SSH-003T-P0.2-H` + `3 ×` 28 AWG wires `OD ≤ 0.65 mm`) using the free lengths in Section 3, and bond the stripped ends inside the top grooves (`X = 0, Z = 4.50 mm`, `Y = 16 / 14 / 12 mm` for pins `1 / 2 / 3`).
3. Seat the gauge grooved-face up, slotted end toward `−X`, at case **`(228.5, −149.0, −9.40) mm`** over **`0.20 mm`** nominal insulating shims above the `Z = −9.60 mm` pocket floor.

---

## 3. Crimping & Winding the Matched 9-Wire Harness

Use 28 AWG stranded wire with **measured insulation `OD ≤ 0.65 mm`** (candidate `CnC Tech 10064-28-1-0500-0XX-1-TS`, `OD 0.60 ±0.05 mm`; [`m05-wire-spec.json`](../../hardware/e73-hhkb-corner/audit/m05-wire-spec.json)).

> [!IMPORTANT]
> **Free Length vs Cut Length**: CSV values below are **exposed insulation lengths** from housing exit plane to housing exit plane (or pack exit face). Measure your contact crimp insertion allowance on a test piece and **add both end allowances** before cutting wire! Match the CSV to your printed bottom:
> - **M05 Relieved Trial Bottom + Enlarged Front Guides (Recommended First-Article Baseline)**: [`wire-lengths-relieved.csv`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/relieved-trial/wire-lengths-relieved.csv)
> - **Standard M05 Bottom + Standard Guides (Precision-Channel Reference Only)**: [`wire-lengths-m05.csv`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/wire-lengths-m05.csv)

![M05 installed cable paths and winding stations](../../hardware/e73-hhkb-corner/audit/m05-harness-plan.png)

| Harness | Endpoints & Housings | Pin Map | Routing & Twist Notes |
|---|---|---|---|
| **USB (`4` wires)** | `J4` (`SHR-04V-S`) ↔ `C5` (`SHR-04V-S`), `8` contacts | `1→1` VBUS (Red), `2→2` `D−` (White), `3→3` `D+` (Green), `4→4` GND (Black) | Twist White `D−` & Green `D+` from `J4` toward `C5` across stations **T1** (`82.190 mm`, `3.060` turns), **T2** (`37.826 mm`, `0.613` turns), and **T3** (`22.500 mm`, `0.327` turns) ([reference STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/seated-wires-REFERENCE.step)) |
| **Power bridge (`2` wires)** | `J5` (`SHR-02V-S`) ↔ `J1` (`SHR-04V-S`), `4` contacts | `J5.1 → J1.1` VBUS (Red), `J5.2 → J1.4` GND (Black); **`J1.2`/`J1.3` empty** | Passes **above** the USB bundle at the `X ≈ 193 mm` crossover |
| **Battery (`3` wires)** | `J2` (`SHR-03V-S`) ↔ Pack / Gauge, `3` contacts | `1` `PACK+` (Red), `2` `PACK−` (Black), `3` `NTC` (Yellow) | Free lengths: `113.512 / 110.309 / 107.229 mm`; bow forms ahead of `BAT-R1`/`BAT-R2` (`X = 186, 189 mm, Y = −106.60 mm`) |

---

## 4. Dry-Fit Retainers, Covers & Harness Before Live Power

1. Trim and inspect all **16 rigid retainers** (`3 USB-R`, `4 USB-F` base/lid pieces, `7 PWR-*`, and `2 M05 BAT-R` at [BAT-R1-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-M05.step) / [BAT-R2-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R2-M05.step)) and cut the **17 polyimide film pieces** (`3M 5413`, measured `≤0.075 mm` thick, including [BAT-R1-film-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-film-M05.step) / [BAT-R2-film-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R2-film-M05.step)) per the [Retainers & Films Guide](retainers.md).
2. Temporarily position the **7 case-mounted bases/guides** (`USB-R1..R3`, `USB-F1/F2-base`, `BAT-R1/R2`) in the lower shell and **6 PCB-mounted bases/guides** (`PWR-R1..R5`, `PWR-F-upper`) on the unpowered mainboard underside, seat the C5 board, inert battery gauge, and unpowered 9-wire harness, close the **3 matching lids** (`USB-F1/F2-lid`, `PWR-F-lower`, totaling **16** rigid retainers), and check continuity/polarity with a multimeter.
3. With `J2` and `J4` covers removed, verify the full extraction/parking/25 mm vertical deck-lift sequence ([Stage 5: Cover Service](05-service-and-disassembly.md)) before permanently bonding any guide or connecting a real battery.
