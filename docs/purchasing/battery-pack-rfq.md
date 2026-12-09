English | [Chinese](battery-pack-rfq.zh-CN.md)

# Protected 1S Battery Pack RFQ & Specification (`YETI60-BAT-1600-1S`)

This specification defines the **custom single-cell protected lithium-ion pack** (`1` per keyboard) for **YETI60 E73 (CORNER-07)**. Controlled design inputs are [`assembly-spec.json`](../../mechanical/assembly-spec.json), [`e73-corner-harness-spec.json`](../../hardware/e73-corner-harness-spec.json), [`e73-pack-source-review.json`](../engineering/e73-pack-source-review.json), and the [Power & Charging Review](../development/power-and-process.md).

> [!WARNING]
> **Safety & Procurement Hold**: No off-the-shelf pack has been signed off as a drop-in match. Do **not** connect a bare cell, a 2-wire voltage/current-only pack, or an undersized cell (`301230` 110 mAh) to the mainboard. Test the board with a bench battery simulator first ([Bench Power Test](../development/bench-power-test.md)).

---

## Sample Quotation Checklist

Send these **four mandatory acceptance items** to prospective pack vendors (e.g., [Honcell](https://www.honcell.com/resources/faqs), [A&S Power](https://www.szaspower.com/custom-lithium-ion-battery-manufacturer/index.html), [Outputs Power](https://outputspower.com/battery-packs/)) and compare signed responses before ordering engineering samples:

1. **Signed Complete-Pack Envelope Drawing (`≤ 85.0 × 43.0 × 4.8 mm`)**: Orthographic dimensions and cross-sections through the PCM, thermistor, tab folds, wrap, adhesives, strain relief, and end-of-life swelling/cycled growth.
2. **Approved Charger Window (`4.16–4.23 V`, `≥ 500 mA` Continuous)**: Written confirmation covering BQ24074's full `4.16 / 4.20 / 4.23 V` regulation tolerance, `16.87–29.26 mA` termination range, normal vs absolute-maximum cell voltages, and delivered capacity at the `4.16 V` low corner (target `≥ 1600 mAh` nominal).
3. **Dual Thermal Architecture (Independent Cutoff + Separate 10k NTC)**:
   - Factory PCM hardware must **independently interrupt charging** within an actual cell window of **`15–43 °C`** (`18–40 °C` nominal target) without relying on the keyboard MCU or BQ24074.
   - A **separate** electrically isolated third-wire `10 kΩ` (`103AT-2` compatible, `B ≈ 3435 K`) thermistor coupled to the cell must feed `J2.3` (`BAT_NTC`) for BQ24074 TS monitoring.
4. **SH3 Pigtail Drawing, Sample MOQ & Transport Docs**: Signed pinout/latch orientation view for `SHR-03V-S`, per-wire free lengths, sample MOQ, UN38.3/MSDS transport paperwork, and sample inspection report.

---

## 1. Envelope & Reference Cell Comparison

- **Reference bare cell**: [Honcell HCP404074](https://www.honcell.com/Public/Uploads/uploadfile/files/20250219/DATASHEETHCP4040743.7V1600mAhCELL2024.pdf) (`3.7 V`, `1600 mAh` min / `1620 mAh` typ; max cycled bare body `74.5 × 40.5 × 4.32 mm` excluding tabs, leaving `10.5 mm` length, `2.5 mm` width, and `0.48 mm` thickness total budget for PCM, sensor, wrap, and tolerances).
- **Published stock pack comparison**: [Honcell HCP404074NZC](https://www.honcell.com/Public/Uploads/uploadfile/files/20250219/DATASHEETHCP404074NZC3.7V1600mAhPACK2024.pdf) (`77.0 × 40.5 × 4.2 mm` nominal) uses a `PHR-3` plug with `50 ±3 mm` leads, lists `4.28 ±0.025 V` overcharge detection alongside a `4.25 V` ceiling note, and does not document independent hot/cold charge cutoff or `4.23 V` charger approval. Use it only as a baseline reference to quote a **custom finished pack**.
- **M05 case pocket**: Case coordinates `[228.5, -149.0, -9.4]` to `[313.5, -106.0, -4.6] mm`. Nominal pocket-floor-to-pack clearance is **`0.20 mm`** total (shared by removable retention tape and insulation — never clamp or compress the pouch).

---

## 2. Electrical & Protection Requirements

| Parameter | Required Specification |
|---|---|
| **Chemistry & regulation** | 1S Li-ion (`3.7 V` nominal), CC/CV; supplier must approve BQ24074 **`4.16 / 4.20 / 4.23 V`** min/typ/max regulation |
| **Continuous charge rating** | **`≥ 500 mA`** continuous within the approved temperature window (`R40 = 2.21 kΩ ±1%` programs `357.06 / 402.71 / 445.63 mA`, giving `54.37 mA` margin below `500 mA`) |
| **Charge termination** | `R56 = 1.69 kΩ ±1%` sets USB500 termination to **`16.87 / 22.94 / 29.26 mA`** (below `0.02C = 32 mA`); confirm clean CV taper before the `6.91–11.75 h` safety timer (`R55 = 69.8 kΩ`) |
| **Independent pack thermal cutoff** | Built into the pack PCM; interrupts charge outside **`15–43 °C`** (including sensor/IC tolerances and thermal lag), even when `SW100` is OFF (autonomous USB100 mode) |
| **Separate third-wire NTC** | **`10 kΩ` (`103AT-2` compatible)** thin film/bead thermistor inside the `4.8 mm` thickness budget, wired between `J2.3` and `PACK−` (`J2.2`), electrically separate from the PCM's internal thermal cutoff divider ([TI BQ24074 SLUS810N §§9.3.5–9.3.7](https://www.ti.com/lit/ds/symlink/bq24074.pdf)) |
| **PCM schematic & thresholds** | Supplier provides exact protection IC/MOSFET/NTC part numbers, OVP/UVP/OCP/OTP/UTP trip & release limits, fault delays, and quiescent leakage (`≤10 µA` planning target) |

---

## 3. SH3 Connector, Polarity & Lead-Exit Datums

The pigtail is supplied pre-assembled on the pack (do not order loose battery wires separately):

- **Connector & contacts**: `1 × JST SHR-03V-S` (`1.00 mm` pitch) + `3 × SSH-003T-P0.2-H` contacts, mating with mainboard `J2` (`SM03B-SRSS-TB`). [JST SH datasheet](https://www.jst.com/wp-content/uploads/2025/06/eSH.pdf)
- **Wire gauge & OD**: 28 AWG stranded copper, **finished insulation `OD ≤ 0.65 mm`**, minimum static bend radius `≥ 4.0 mm`, `≥ 5.0 mm` tab strain-relief zone.
- **Pin numbering & wire colours** (require a dimensioned latch-orientation drawing; never rely on wire colour alone):
  - **Pin 1 (Red)**: Protected `PACK+`
  - **Pin 2 (Black)**: Protected `PACK−`
  - **Pin 3 (Yellow)**: Separate `10k` NTC (referenced to `PACK−`)
- **Lead-exit coordinates & M05 free lengths** ([`wire-lengths-m05.csv`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/wire-lengths-m05.csv)):
  - Local pack origin `(0, 0, 0)` is the minimum-`X/Y/Z` corner of the `85 × 43 × 4.8 mm` envelope (case `(228.5, -149.0, -9.4) mm`).
  - Pigtail exits along **`−X`** at local **`Z = 4.50 mm`**, with pins `1 / 2 / 3` at **`Y = 16.0 / 14.0 / 12.0 mm`** (`[0, 14, 4.5] ±2 mm` center datum).
  - **Free insulation lengths** (from pack exit plane to `SHR-03V-S` rear face, target `±0.5 mm`; add crimp insertion allowance separately):
    - **Pin 1 (`PACK+`, Red)**: **`113.512 mm`**
    - **Pin 2 (`PACK−`, Black)**: **`110.309 mm`**
    - **Pin 3 (`NTC`, Yellow)**: **`107.229 mm`**

---

## 4. Incoming Inspection & First-Article Qualification

1. **Unpowered check**: Measure finished `L × W × T` (`≤ 85 × 43 × 4.8 mm`), verify `SHR-03V-S` pin 1/2 voltage polarity and pin 3–2 room-temperature resistance (`~10 kΩ` at `25 °C`), and dry-fit lead routing only after testing with the [inert pack gauge](../installation/03-case-and-harness.md#2-inert-battery-fit-gauge).
2. **Charged qualification**: After the board passes simulator bring-up ([Bench Power Test](../development/bench-power-test.md)), log full CC/CV/termination curves in both configured `USB500` (`SW100` ON) and autonomous `USB100` (`SW100` OFF), verify independent hot/cold cutoff, and record closed-case cell/IC temperatures in the [First-Article Checklist](../development/first-article-checklist.md).

---

## 5. Practical Off-the-Shelf Substitution Rules (Personal DIY / First-Article Builds)

The full `YETI60-BAT-1600-1S` specification above is the formal release standard (including independent PCM thermal cutoff during autonomous `SW100`-OFF `USB100` trickle charging). For a **personal DIY or single-unit prototype** where custom pack MOQ is impractical, **smaller outer dimensions (`≤ 85 × 43 × 4.8 mm`) alone are NOT sufficient**. Any smaller off-the-shelf 1S pouch pack MUST satisfy all **four hard requirements**:

1. **Mandatory 3-wire `10 kΩ` NTC (`103AT-2` compatible, `B ≈ 3435 K`)**: Mainboard `J2.3` feeds BQ24074's `TS` pin. A standard **2-wire pack** leaves `TS` floating and BQ24074 will refuse to charge. Never bypass `TS` with a fixed resistor — doing so disables charger over-temperature protection.
2. **Continuous charge rating `≥ 450 mA` (recommended `≥ 1000 mAh` at `0.5C`)**: Mainboard `R40 = 2.21 kΩ` hard-programs fast charge up to **`445.6 mA`** (`403 mA` typical) with termination up to **`29.3 mA`**. Do not plug in an undersized `200–500 mAh` cell rated only for `0.5C` without lowering `I_CHG` first (if you intentionally use a smaller cell such as `600 mAh`, raise `0402` resistor `R40` per `I_CHG ≈ 890 / R40`, e.g., `4.42 kΩ` for `~200 mA`).
3. **Integrated PCM protection board**: Always use a protected `3.7 V` (`4.20 V` full) Li-ion/LiPo pack with OVP/UVP/OCP/short protection (never a bare cell).
4. **`JST SH 1.0 mm 3-pin` (`SHR-03V-S`) with thin `28 AWG` leads (`OD ≤ 0.65 mm`, `~107–114 mm` free length)**: Most off-the-shelf 3-wire packs ship with `PH 2.0` or `MX 1.25` plugs and short leads — re-terminate to `SHR-03V-S` and **verify every pin with a multimeter before mating** (`Pin 1 = PACK+`, `Pin 2 = PACK−`, `Pin 3 = NTC ~10 kΩ to PACK−`; never trust wire colors). Pad any extra `L × W` pocket gap gently with thin insulating foam without exceeding the `4.8 mm` height limit.

> [!TIP]
> **No battery is needed for early bring-up**: Bare-PCB soldering, `3.3 V` rail checks, SWD flashing, USB/BLE debugging, and 60-key EC calibration all run without a battery installed. Typical off-the-shelf DIY candidates are protected 3-wire (`10k` NTC) packs around `404060` / `404065` / `404070` (`≤ 80 × 40 × 4.5 mm`, `1000–1500 mAh`), re-terminated to `SHR-03V-S`.
