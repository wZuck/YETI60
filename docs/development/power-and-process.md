English | [Chinese](power-and-process.zh-CN.md)

# E73 Power Budget, Charging Headroom & PCB Process Review

This document consolidates the battery runtime sensitivity model, BQ24074 charging/termination/timer arithmetic, USB `500 mA` host-current budget, M05 cable voltage-drop analysis, and ordinary 4-layer PCB via clearances for **E73 CORNER-07**.

- **Bound calculations**: [`power-process.json`](../../hardware/e73-hhkb-corner/audit/power-process.json) · [`usb-host-current.json`](../../hardware/e73-hhkb-corner/audit/usb-host-current.json) · [`bench-power-plan.json`](../../hardware/e73-hhkb-corner/audit/bench-power-plan.json) · [`power-scenarios.csv`](../../hardware/bom/power-scenarios.csv)
- **Bench test procedure**: [Open-Bench Power, NTC Simulator & Inrush Test](bench-power-test.md)

---

## 1. Battery Runtime Sensitivity Model (`1600 mAh` Reference)

The E73 target selects nRF52840 `REG1` LDO mode (`REG0` DC/DC disabled, `DCCH` unconnected), runs active EC scanning at `4 ms`, and slows to `30 ms` with `U8` (`AFE_EN`) gating off the `OPA350` op-amp after `30 s` idle (`CONFIG_ZMK_SLEEP=n` because EC keys cannot wake nRF System OFF).

To avoid overclaiming unmeasured idle-gating gains, the planning table below conservatively assumes **`OPA350` remains continuously ON** and applies an `80%` usable-capacity factor (`f_usable = 0.80`):

```text
I_3V3     = I_OPA + I_MCU + 0.190 mA
I_battery = 3.3 × I_3V3 / (V_bat × η) + V_bat / 100 kΩ + I_BQ + I_PCM
Runtime h = 1600 mAh × 0.80 / I_battery
```

| Scenario | `OPA350` (mA) | Assumed `I_MCU` (mA) | TPS63031 `η` | `V_bat` (V) | `3.3 V` Rail (mA) | Battery Draw (mA) | Conservative Hours |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Lower demand** | 5.2 | 6.3 | 90% | 3.7 | 11.690 | 11.636 | 110.00 h |
| **Planning** | 5.2 | 8.0 | 85% | 3.7 | 13.390 | 14.101 | **90.77 h** |
| **Stress** | 7.5 | 15.0 | 80% | 3.3 | 22.690 | 28.422 | 45.04 h |

---

## 2. BQ24074 Charging, Timer & Termination Arithmetic

| Resistor | Value | Equation ([TI BQ24074 SLUS810N](https://www.ti.com/lit/ds/symlink/bq24074.pdf)) | Min / Typ / Max Result |
|---|---|---|---|
| **`R40` (`ISET`)** | `2.21 kΩ ±1%` | `I_CHG = K_ISET / R40` (`K_ISET = 797 / 890 / 975 A·Ω`) | **`357.06 / 402.71 / 445.63 mA`** (`54.37 mA` below `500 mA` pack rating) |
| **`R55` (`TMR`)** | `69.8 kΩ ±1%` | `t_fast = 10 × R55(kΩ) × K_TMR / 3600` (`K_TMR = 36 / 48 / 60 s/kΩ`) | **`6.91 / 9.31 / 11.75 h`** (`69.1–70.5 kΩ` within TI `18–72 kΩ` window) |
| **`R56` (`ITERM`)** | `1.69 kΩ ±1%` | `I_TERM = K_ITERM × R56 / R40` (`USB500 K = 0.0225 / 0.0300 / 0.0375`) | **`16.87 / 22.94 / 29.26 mA`** (`2.74 mA` below `0.02C = 32 mA` endpoint) |

- **Hardware `SW100` OFF behavior**: Pull-downs `R42/R43/R44` hold `EN1=0, EN2=0, /CE=0`, enabling autonomous `USB100` slow charging when `SW100` is switched OFF (independent pack thermal cutoff inside `15–43 °C` remains mandatory in this state; [Battery Pack RFQ](../purchasing/battery-pack-rfq.md)).
- **Charger power dissipation check**: At `VIN = 5.25 V`, `VBAT = 3.10 V`, `VOUT = 4.50 V` (`40 mA` load), `P_U5 ≈ (5.25−3.10)×0.4456 + (5.25−4.50)×0.040 ≈ 0.99 W` worst-case; verify closed-case temperatures on the first article.

---

## 3. Supply-Path Voltage Drop & `500 mA` USB Host Current Budget

### 3.1 Widened CORNER-07 PCB Spans & M05 Harness Loop Resistance

- **Positive PCB supply spans (`20 °C`)**: `J4.1 → J5.1 = 0.015 Ω` (was `0.086 Ω`), `J1.1 → F1.2 = 0.029 Ω` (was `0.057 Ω`), `F1.1 → U5 IN = 0.089 Ω` (was `0.292 Ω`), totaling **`0.13335 Ω`**.
- **M05 4-wire supply/return loop (`1.09527 m` total 28 AWG)**: Ideal copper `0.23486 Ω` at `20 °C` → **`0.42608 Ω`** combined with PCB positive traces at `60 °C` (`0.213 V` drop at `500 mA`). Using the `CnC Tech` `239 Ω/km` datasheet ceiling gives **`0.45723 Ω`** at `60 °C` (`0.229 V` drop at `500 mA`; [`m05-wire-spec.json`](../../hardware/e73-hhkb-corner/audit/m05-wire-spec.json)).
- Because BQ24074's `VINDPM` input foldback threshold is `4.35–4.63 V` (and nRF52840 `VBUS` minimum is `4.35 V`), weak `4.75 V` ports can smoothly fold back charge current without dropping USB HID.

### 3.2 Host Port `500 mA` Budget & Optional `R40` Margin Adjustment

Downstream of `F1`, both `U5.13` (`BQ24074 IN`, `450 / 475 / 500 mA` `USB500` limit) and `U1.27` (`nRF52840 VBUS`, `2.4 mA` typical) share `USB_5V`. At a planning operating point (`445.63 mA` max programmed charge + `40 mA` `U5 OUT` + `2 mA` `U5` bias + `10 mA` upstream/PHY = **`497.63 mA`**), `2.37 mA` modeled margin remains below `500 mA` (and nominal attach capacitance `C32 4.7 µF + C40 2.2 µF` gives `~34.5 µC` vs the `50.0 µC` USB-IF limit).

If first-article steady port current exceeds `500 mA`, evaluate changing `R40` to **`2.49 kΩ ±1%` (`0402`)**, which lowers maximum programmed charge current to `395.52 mA` (`447.52 mA` total, `52.48 mA` margin) while retaining `USB500` input-voltage foldback.

---

## 4. Ordinary 4-Layer Via Sizes & Aperture Clearances

All **852** vias are mechanically drilled through-holes (`203 × 0.30/0.50 mm`, `65 × 0.30/0.60 mm`, `584 × 0.40/0.80 mm`), tented on both sides, with `0.127 mm` minimum trace width. Relocated ground vias (`C42.2`, `C48.2`, `SW1.2`, `D2.1`) and revised `U5.17`/`U6.11` mask islands guarantee **`≥ 0.230 mm`** nominal drill-to-opening spacing (`≈ 0.059 mm` residual after conservative `√2 × 0.075 mm` positional + `+0.065 mm` radial drill tolerances; [Aperture Review](aperture-review.md)).

Reproduce with `"${KICAD_PYTHON:-python3}" scripts/check_e73_corner_power.py`.
