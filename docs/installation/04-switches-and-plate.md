English | [Chinese](04-switches-and-plate.zh-CN.md)

# Stage 4: Plate Coupon, NiZ Switches, Stabilizers & Gasket Stack

This guide covers inspecting your `1.60 mm` 304 stainless plate coupon, assembling the three Cherry/GMK steel-plate-mounted stabilizer pairs (including the `95.25 mm` 6U wire), installing all **60 NiZ housings/sliders, 45g domes, and conical springs**, fastening the **28 insulated standoffs** (`H26` omitted), and applying the upper/lower gasket strips.

- **Shopping list (`K01–K07`)**: [Key Mechanism Shopping List](../purchasing/bom-and-inventory.md#3-key-mechanism-shopping-list-k01k07)
- **Plate DXF & specs**: [`yeti60-e73-niz-m01.dxf`](../../mechanical/e73-fit/yeti60-e73-niz-m01.dxf) · [`yeti60-key-mechanism.e73.json`](../../mechanical/yeti60-key-mechanism.e73.json) · [`assembly-spec.json`](../../mechanical/assembly-spec.json)

![NiZ and plate-mount assembly guide](../engineering/images/key-mechanism.png)

[Full-resolution vector diagram](../engineering/images/key-mechanism.svg)

---

## 1. Trial-Fit Coupon Inspection

Before populating the full plate, test your received `K01–K06` plastic/wire batch on the `120 × 64 mm` 304 stainless coupon ([`plate-fit-coupon.dxf`](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.dxf) · [`plate-fit-coupon.json`](../../delivery/YETI60-E73/06-validation/plate-fit-coupon.json)):

![Coupon openings for 1U, 2.25U and 6U](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.svg)

| Coupon Cutout | Parts to Test & Pass Criteria |
|---|---|
| **1U** | 1× `K01` NiZ housing/slider/ring + 1U keycap. Confirm finished plate thickness **`1.55–1.60 mm`**, `14.00 × 14.00 mm` cutout (`R ≤ 0.30 mm` corners), flush clip engagement, and zero pull-out when lifting the cap |
| **2.25U** | 1× `K01` central set + 1× `K04` GMK plate-mount stabilizer pair (`2U` wire, **`23.80 mm`** stem spacing). Test both `Enter` and `Left Shift` keycaps across full travel at center and both ends |
| **6U** | 1× `K01` central set + 1× `K04` pair fitted with the `K05` 6U wire (**`95.25 mm`** stem spacing datum — do not confuse with `95.0 mm` plates or `6.25U`/`7U` wires!) + centered `K06` `6.0c` spacebar. Confirm zero side binding, wire rub, or clip lift |

---

## 2. Controlled Stack Dimensions

| Parameter | Nominal / Tolerance Target |
|---|---|
| **FELK60 case exterior** | `325.700 × 125.200 × 31.190 mm` (`100%` scale) |
| **304 stainless switch plate** | CAD `1.60 mm`, finished **`1.55–1.60 mm`**, `z = 4.2062 .. 5.8062 mm` |
| **Mainboard PCB** | Nominal `1.60 mm` (`z = -2.0000 .. -0.3938 mm`), **28 installed mounts** (`H26` left completely empty!) |
| **Plate-to-PCB sensing gap** | **`4.60 mm`** (`4.50 ±0.03 mm` brass standoff shoulder + `0.10 ±0.02 mm` polyimide disc) |
| **Gasket strips (`4 × 33 × 3 mm` per side)** | Lower stock **`2.0 mm`** (`1.0162 mm` compressed gap); upper stock **`1.2 mm`** (`0.5838 mm` compressed gap — never use `2.0 mm` on top!) |

---

## 3. Step-by-Step Switch & Plate Assembly Sequence

1. **Inspect & deburr the plate**: Confirm all **28 `M2 × 0.4` tapped holes** are clean and burr-free **away from any PCB**. Mark the unused `H26` hole on the PCB with removable tape so no standoff or screw is installed there (the 6U spacebar cutout crosses the `H26` axis).
2. **Clip in the 3 plate-mount stabilizer pairs FIRST**:
   - Assemble two `K04` pairs with `2U` wires (`Enter`, `Left Shift`) and the third `K04` pair with the `K05` `6U` wire (`Spacebar`), matching wire orientation to the plate cutouts.
   - Snap all three stabilizer pairs firmly into the plate **before** inserting central NiZ housings.
3. **Fit all 60 central NiZ housings & check wire clearance**:
   - Snap the 60 `K01` housings into the `14 × 14 mm` cutouts.
   - At the three stabilized positions (`Enter`, `Left Shift`, `Space`), inspect the lower housing skirt next to the stabilizer wire ([builder photo reference](https://github.com/mattyintegrals/ecneko60#housings)). If a skirt rubs the wire, remove that housing and trim **only** the interfering lower skirt lip incrementally with flush cutters (never cut clip hooks, slider rails, or the dome seat!), blowing away all plastic debris.
4. **Verify sliders & keycap return**: Keep the **original NiZ silencing rings** on all 60 sliders (do **not** stack Deskeys `#5` rings). Test `Enter`, `Left Shift`, and `Spacebar` at center, left edge, and right edge for smooth, twist-free return.
5. **Align the 45g dome sheet & 60 conical springs**:
   - Support the populated plate **upside down** on a flat jig.
   - Trim the `K03` 45g dome sheet cleanly for the HHKB stagger without cutting into any individual dome skirt/cup, seat all 60 domes over the housings, and center one `K02` conical sensing spring inside each dome (the 6 side stabilizer stems are passive and receive **no** dome or spring).
6. **Install the 28 insulated standoffs & mate the PCB**:
   - Thread **28** `M09` brass standoffs (`M2` stud end) into the plate, place one `0.10 mm` `M10` polyimide insulating disc onto each shoulder (**leave `H26` completely empty**), lower the soldered CORNER-07 PCB onto the standoffs without sliding sideways across the springs, and fasten progressively in a star pattern using **28** `M12` PEEK washers (`0.8 mm`) and **28** `M11` `M1.6 × 5 mm` screws.
   - Verify uniform `4.60 mm` plate-to-PCB spacing and confirm stabilizer wires clear all domes and PCB copper.
7. **Adhere gaskets & run/verify 60-key calibration**:
   - Apply four `33 × 3 mm` strips of **`2.0 mm`** foam to the lower plate tabs and four `33 × 3 mm` strips of **`1.2 mm`** foam to the upper plate tabs.
   - Complete (or re-verify) [Stage 2: 60-Key Calibration](02-firmware-and-calibration.md#2-assemble-the-sensing-stack--capture-all-60-keys) before closing the enclosure in [Stage 5](05-service-and-disassembly.md).
