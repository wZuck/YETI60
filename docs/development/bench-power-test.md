English | [Chinese](bench-power-test.zh-CN.md)

# CORNER-07 Open-Bench Power, NTC Simulator & USB Inrush Test

Run this protocol on insulating bench supports **before** connecting a real lithium battery pack or closing the case. Complete [Stage 1: Soldering](../installation/01-pcb-soldering.md) and [Stage 2: SWD Flashing](../installation/02-firmware-and-calibration.md) first; an assembled and calibrated NiZ switch stack is needed for concurrent HID typing checks.

---

## 1. Test Setup & Safety Precautions

1. Continuity-test the `C5 ↔ J4` 4-wire USB cable (`1–4` direct) and `J5 ↔ J1` 2-wire bridge (`J5.1 → J1.1`, `J5.2 → J1.4`; `J1.2`/`J1.3` empty) before mating.
2. Physically disconnect any external `5 V` bench supply before plugging `C5` into a USB data host through an inline USB data-passing power analyzer/ammeter (measuring **upstream of C5** so daughterboard and `U1` `VBUS` currents are included).
3. Connect a bipolar source/sink battery simulator (e.g., SMU set to **`3.70 V`** with **`±0.50 A`** current compliance) to `J2` via the dedicated simulator lead below.

### J2 simulator lead and temperature input test

Build one reusable test lead using **`1 × SHR-03V-S`**, **`3 × SSH-003T-P0.2-H`**, 3× 28 AWG wires, a **break-before-make SP3T switch**, and **`2.2 kΩ`, `10 kΩ`, and `33 kΩ` (`±1%`, `≥0.125 W`)** resistors wired between `J2.3` (`BAT_NTC` → `U5.1 TS`) and `J2.2` (`GND`), with the simulator connected across `J2.1` (`BAT+`) and `J2.2` (`GND`):

| Switch Position | Resistor (`J2.3 ↔ J2.2`) | Calculated `V_TS` (`72–78 µA` TI Bias) | Expected BQ24074 Behavior |
|---|---:|---:|---|
| **Hot fault** | `2.2 kΩ ±1%` | `0.157–0.173 V` (`< 0.270 V` min hot trip) | Positive charge current into simulator **stops** |
| **Normal** | `10 kΩ ±1%` | `0.713–0.788 V` (valid window incl. hysteresis) | Normal CC charging **resumes** |
| **Cold fault** | `33 kΩ ±1%` | `2.352–2.600 V` (`> 2.200 V` max cold trip) | Positive charge current into simulator **stops** |

*(Note: This verifies mainboard `U5` TS sensing; the custom pack's independent PCM thermal cutoff is verified separately per the [Battery Pack RFQ](../purchasing/battery-pack-rfq.md).)*

---

## 2. Backside Solder-Pad Probe Map

![CORNER-07 solder-side pads for the bench tests](../../hardware/e73-hhkb-corner/audit/bench-probe-map.png)

Exact KiCad coordinates are in [`bench-power-plan.json`](../../hardware/e73-hhkb-corner/audit/bench-power-plan.json). Use differential probes or a single shared ground reference:

| Signal / Drop | Positive → Reference Pad Pair |
|---|---|
| **Upstream USB input** | Voltage & total current logged upstream of **`C5` USB-C jack** |
| **Internal cable drops** | `J4.1 → J4.4` (USB arrival), `J5.1 → J5.2` (bridge send), `J1.1 → J1.4` (bridge receive), `F1.2 → F1.1` (fuse drop) |
| **BQ24074 `IN` / `BAT` / `OUT`** | `C40.1 → C40.2` / `C41.1 → C41.2` / `C42.1 → C42.2` |
| **Regulated `+3.3V` & `U1 VBUS`** | `C45.1 → C45.2` (`+3.3V`) and `C32.1 → C32.2` (`U1.27` `VBUS` proxy; must stay `4.35–5.50 V`) |
| **Charger logic & NTC** | `R42.1 → R42.2` (`EN1`), `R43.1 → R43.2` (`EN2`), `R44.1 → R44.2` (`/CE`), and `J2.3 → J2.2` (`TS`) |

---

## 3. Ordered State-Transition Test Matrix

| Test State | Expected `EN1 / EN2 / CE` & Pass Condition |
|---|---|
| **1. `SW100` ON, pre-configuration** | `0 / 0 / 1` once firmware boots: charging disabled, steady upstream USB current (+ meter uncertainty) **`≤ 100 mA`** |
| **2. Host configured (`USB500`)** | `1 / 0 / 0`: valid USB HID reports + positive `BAT` charge current (`357–446 mA`), total upstream draw **`≤ 500 mA`**, `U1 VBUS` within `4.35–5.50 V` |
| **3. Weak `VBUS` foldback** | Lower downstream fixture `VBUS` toward `4.75 V`: BQ24074 folds back charge current smoothly with zero MCU resets or dropped USB HID packets |
| **4. USB suspend & resume** | `1 / 1 / 1` in suspend: charging off, settled total upstream current **`≤ 2.5 mA`**; resume restores `1 / 0 / 0` only when configured |
| **5. USB detach → reattach** | Zero charge current on detach, seamless BLE HID typing powered by simulator; reattach immediately restores USB HID priority + charging |
| **6. `SW100` OFF, USB attached** | `0 / 0 / 0` (via `R42–R44`): `+3.3V` rail `0 V`, autonomous `USB100` slow charging active, total upstream current **`≤ 100 mA`** |
| **7. NTC `Hot` / `Cold` / `Normal`** | Cycle SP3T `10k → 2.2k → 10k → 33k → 10k`: positive `BAT` current halts on both faults and resumes cleanly at `10k` |

---

## 4. Hot-Plug Attach Inrush (`≤ 50.0 µC`) Check

Capture upstream `C5` current from physical `VBUS`/`GND` contact through `≥ 100 ms` after the first pulse at **`≥ 1 MS/s`** (unconfigured link, tested with `SW100` ON and OFF), export `time_s,current_a` CSV, and run [`scripts/check_e73_usb_inrush.py`](../../scripts/check_e73_usb_inrush.py) (`06-validation/check-usb-inrush.py` in the delivery folder):

```sh
python3 scripts/check_e73_usb_inrush.py attach.csv --current-uncertainty-ma 2
```

The checker integrates charge above `100 mA` (splitting pulses separated by `> 100 µs` below `100 mA`) against the **`50.0 µC`** USB-IF limit ([USB-IF §B.4](https://www.usb.org/sites/default/files/USB-IFTestProc1_3.pdf)). Record all readings in the [First-Article Checklist](first-article-checklist.md).
