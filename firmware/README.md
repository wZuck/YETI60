English | [Chinese](README.zh-CN.md)

# YETI60 Firmware Overview

This directory contains the shared electrocapacitive firmware sources for **YETI60**:

- **`firmware/yeti60/` ([Portable C Scan Core](yeti60/README.md))**: Hardware-independent C99 state machine (`core.c`), `6σ` guarded calibration engine (`calibration.c`), and schematic-derived GPIO/SAADC/mux pin contract (`board_pins.h`). Exercised on the host under AddressSanitizer and UndefinedBehaviorSanitizer via `tests/yeti60/`.
- **`firmware/target/` ([ZMK nRF52840 Target Module](target/README.md))**: Custom `yeti60` ZMK board, nRF52840 GPIO/SAADC driver (`scanner.c`, including single-ended negative-floor noise clamping and one-time offset calibration), USB/BLE PowerPath charger state policy (`usb_policy.c`), guarded single-slot bond clear, and 60-key HHKB keymap.
- **Published E73 CORNER-07 Images**: Pre-built `normal` and `calibrator` `.hex`/`.bin` binaries and 12 host/target verification reports live in [`hardware/e73-hhkb-corner/firmware/`](../hardware/e73-hhkb-corner/firmware/manifest.json) (and `delivery/YETI60-E73/05-firmware/`). Verify them anytime with `python3 scripts/check_e73_corner_firmware.py`.

---

## Where to Go Next

- **Flash SWD images, calibrate all 60 keys, or switch BLE profiles**: [Stage 2: SWD Flashing, 60-Key Calibration & BLE Operation](../docs/installation/02-firmware-and-calibration.md)
- **Rebuild firmware from source or run host ASan/UBSan tests**: [Developer Guide — Firmware Build](../docs/development/README.md#3-rebuilding-firmware--running-host-sanitizer-tests)
- **Original upstream QMK attribution**: Retained in the `EC60` Git submodule under [GPL-2.0](LICENSE.GPL-2.0).
