English | [Chinese](ble-range-test.zh-CN.md)

# E73 CORNER-07 Bluetooth Range & Optional Window-Plate Trial

On **CORNER-07**, the ceramic chip antenna at the right end of `U1` (`E73-2G4M08S1C`) occupies `X 347–350, Y 182–195 mm` (`39 mm²`). All four PCB copper layers are cleared to the right board edge, and horizontal paths through the unfilled SLA enclosure cross `15.69–19.23 mm` of resin ([`radio-path.json`](../../hardware/e73-hhkb-corner/audit/radio-path.json)), while the standard `1.60 mm` 304 stainless `M01` plate projects over that `39 mm²` region at `1.10 mm` Z separation ([Ebyte manual](https://www.ebyte.com/downpdf/444.html)).

---

## 1. Reference Link Budget (`0 dBm` TX, `2 m` & `3 m`)

Both `normal.hex` and `calibrator.hex` transmit at **`0 dBm`**. Subtracting `2.48 GHz` free-space path loss (`46.36 dB` at `2 m`, `49.88 dB` at `3 m`) plus a `15 dB` multipath fading reserve against `-95 / -92 dBm` nRF52840 RX sensitivity and an assumed `-85 dBm` host receiver leaves **`23.64 dB` (`2 m`)** and **`20.12 dB` (`3 m`)** margin for enclosure, plate, and hand attenuation—which must be measured on the physical prototype.

---

## 2. Optional Antenna-Window Steel Plate (`M01-antenna-window-TRIAL.dxf`)

If the standard solid `M01` plate attenuates BLE below target on your desk, cut the drop-in A/B comparison plate ([`M01-antenna-window-TRIAL.dxf`](../../delivery/YETI60-E73/02-mechanical/antenna-trial/M01-antenna-window-TRIAL.dxf) · [`antenna-window-trial.json`](../../delivery/YETI60-E73/06-validation/antenna-window-trial.json)), which adds a single **`6.00 × 14.20 mm`** (`R0.60` corners) window reducing steel projection over the antenna from **`39 mm² → 0 mm²`** (including `±0.30 mm` XY tolerance) while preserving all 60 key cutouts, all 28 mounts, `4.14 mm` web to `SW62`, and `2.51 mm` outer-edge web:

![Steel plate window, nearest switch cutout and E73 antenna region](../../delivery/YETI60-E73/02-mechanical/antenna-trial/M01-antenna-window-TRIAL.svg)

*(Note: Adopt the window plate permanently only after rebuilding the firmware pair for its updated plate fingerprint and recalibrating all 60 keys.)*

---

## 3. Four-Angle `2 m` & `3 m` First-Article Test Protocol

1. **Open-stack baseline**: Before closing the case, pair `normal.hex` on battery/simulator power (USB unplugged) and type `≥ 100` keystrokes at **`2 m`** and **`3 m`** from the antenna end to the host.
2. **Closed-case 4-orientation matrix**: Assemble the complete M05 shell, `M01` plate, and qualified battery pack. At **`2 m`** and **`3 m`**, rotate the keyboard through **`0°`, `90°`, `180°`, and `270°`** (including normal two-hand typing with the right palm near the lower-right corner), log `≥ 100` keystrokes + key releases per distance, observe a `60 s` idle window for phantom keys or disconnects, and verify cold power-cycle reconnect at `3 m`.
3. **Pass criteria**: Zero dropped, duplicated, stuck, or phantom keys and zero link drops across all orientations, recorded in the [First-Article Checklist](first-article-checklist.md).
