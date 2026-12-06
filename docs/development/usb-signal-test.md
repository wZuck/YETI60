English | [Chinese](usb-signal-test.zh-CN.md)

# E73 CORNER-07 USB Full-Speed (12 Mb/s) Signal Path & Test

The USB 2.0 Full-Speed (`12 Mb/s`) signal chain runs from the host cable → reused **C5 JSH** daughterboard (`TPD4E05U06` ESD array) → M05 twisted pair (`285.19–285.29 mm` free length) → `J4` (`pin 2 = D−`, `pin 3 = D+`) → **CORNER-07** paired `B.Cu` traces (`101.29 mm` longer centerline) → ordinary escape vias → `U1` (`E73-2G4M08S1C`).

- **Bound impedance & SPICE sweep data**: [`USB-reference.json`](../../hardware/e73-hhkb-corner/audit/USB-reference.json) · [`usb-signal.json`](../../hardware/e73-hhkb-corner/audit/usb-signal.json)

---

## 1. Electrostatic Impedance & ngspice Sensitivity Summary

- **Mainboard `B.Cu` differential pair (`JLC04161H-7628` stack)**: `0.30 mm` trace width, `0.20 mm` gap, `35 µm` copper, `0.2104 mm` `7628` prepreg (`Dk = 4.4`) over continuous `In2.Cu` ground. 2D electrostatic solution yields **`Z_diff = 88.26 Ω`** (`76.19–100.91 Ω` across extreme etch/dielectric corners; target `90 Ω`).
- **Propagation delay & reflection sweep**: Nominal board delay `0.59 ns` + M05 harness delay `1.46 ns` (`0.65c`) = **`2.05 ns`** total internal delay. Driving a `3 m` `90 Ω` host cable (`4 ns` `10–90%` full-speed edge) across harness differential impedances shows minimal post-crossing reverse excursion at **`90 Ω` (`≤ 0.04 V`)**, rising to `0.48 V` at `120 Ω` and `0.91 V` at `150 Ω`—making **tight twisting of the `D−`/`D+` pair** along stations T1–T3 ([Stage 3](../installation/03-case-and-harness.md#3-crimping--winding-the-matched-9-wire-harness)) critical.

---

## 2. First-Article Verification Procedure

1. **Unpowered continuity**: Confirm `C5.2 ↔ J4.2` (`D−`), `C5.3 ↔ J4.3` (`D+`), `C5.4 ↔ J4.4` (`GND`), and zero wire-to-wire shorts before installing guides.
2. **Open-bench enumeration & stress**: With the battery simulator attached ([Bench Power Test](bench-power-test.md)), test both `calibrator.hex` and `normal.hex` across both reversible USB-C plug orientations using your intended external cable—verifying clean `12 Mb/s` enumeration, zero bus resets (`dmesg` / USB analyzer), suspend/resume, and concurrent `USB500` charging + typing.
3. **Closed-case & TDR comparison**: Repeat with the M05 retainers and case closed; if any errors appear with the full M05 harness, A/B compare against a short twisted jumper on the same `C5` + mainboard and measure differential TDR (`90 Ω` target), logging results in the [First-Article Checklist](first-article-checklist.md).
