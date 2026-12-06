English | [Chinese](README.zh-CN.md)

# YETI60 Portable nRF52840 Control Core

`core.c` and `calibration.c` implement the platform-independent electrocapacitive scan state machine, two-frame hysteresis/debounce, `6σ` guarded calibration, AFE idle power gating (`yeti_afe()`), and USB/BLE HID handover logic. `board_pins.h` is generated from the schematic XML and E73-2G4M08S1C pin contract (`P0.28 / AIN4` scan ADC, `P0.05 / AIN3` battery ADC).

---

## Host Sanitizer Simulation & Coverage

Verify the pin contract against the CORNER-07 schematic or run the full isolated firmware + ASan/UBSan host suite from the repository root:

```sh
python3 scripts/build_e73_corner_firmware.py --prepare-only
python3 scripts/build_e73_corner_firmware.py --development-build
```

Compiled under AddressSanitizer and UndefinedBehaviorSanitizer (`tests/yeti60/sim.c`), the host test exercises:
- All 75 raw matrix intersections (`5 × 15`), `74HC4051` mux bank/channel sequencing, single-row open-drain excitation, and explicit discharge/settling/acquisition waits;
- Hysteresis, two-frame press/release debounce, and a deterministic `2,000`-frame noise stream inside the hysteresis band;
- Atomic frame abort and key release on ADC fault, `U8` (`AFE_3V3`) shutdown/wake settling, `USB100`/`USB500`/suspend controls, held-key USB↔BLE transport handover, `6KRO` rollover, send retries, `50 ms` battery-divider settling (`1 MΩ : 1 MΩ`, `0.6 V` ref, `1/6` gain), and callback reentrancy rejection.

---

## Scope & Integration

Host sanitizer simulation validates C control logic against mocked GPIO/ADC/HID callbacks (`usage[][]` test fixtures), whereas [`../target/`](../target/README.md) integrates the real nRF52840 GPIO/SAADC driver and ZMK USB/BLE stacks. Published CORNER-07 host simulation hashes and results live in [`hardware/e73-hhkb-corner/firmware/yeti60-firmware-simulation.json`](../../hardware/e73-hhkb-corner/firmware/yeti60-firmware-simulation.json).
