English | [Chinese](README.zh-CN.md)

# YETI60 ZMK Target Firmware Module

This ZMK module binds the portable scan core ([`../yeti60/`](../yeti60/README.md)) to nRF52840 GPIO/SAADC and the schematic-derived pin contract. ZMK provides USB HID, BLE HID, bonding across five host profiles, and NVS settings persistence. The custom `yeti60` board uses the internal LF RC oscillator, no DK LEDs, and direct SWD boot at `0x00000000`.

---

## 1. Reproducible Build (Local Zephyr SDK or Docker)

Initialize a west workspace at `~/.cache/yeti60-zmk-workspace` (`YETI60_ZMK_WORKSPACE`) locked to [`config/west.yml`](config/west.yml). ZMK is pinned to `https://github.com/wZuck/zmk` at `0862fc0f8c864834007986efcaf52f292ea6d37d` (adding configurable connectable advertising intervals `ZMK_BLE_ADV_INT_MIN/MAX`).

`scripts/yeti60_build_environment.py` automatically compiles using either a local Zephyr SDK (`ZEPHYR_SDK_INSTALL_DIR` / `~/.cache/yeti60-tools/sdk`) or the digest-pinned `zmkfirmware/zmk-build-arm` Docker container. Build and verify the **CORNER-07** firmware pair from the repository root:

```sh
python3 scripts/build_e73_corner_firmware.py
python3 scripts/check_e73_corner_firmware.py
```

Published `.hex` and `.bin` images and all 12 host/target verification reports are written to [`hardware/e73-hhkb-corner/firmware/`](../../hardware/e73-hhkb-corner/firmware/manifest.json). The `.hex` additionally writes `UICR.NFCPINS` (`0x1000120C = 0xFFFFFFFE`) to release `P0.09` (`APLEX_EN_PIN_1`) and `P0.10` (`PGOOD_N`) as GPIOs—always use `.hex` for initial SWD programming (`AIN4` scan, `AIN3` battery; never flash a Raytac binary onto E73).

---

## 2. Calibration, USB/BLE PowerPath Policy & Idle Gating

- **Guarded 60-key calibration**: Flash `calibrator` `.hex` first, run `yeti_calibrate release`, hold each of the 60 keys before `yeti_calibrate press <row> <col>`, check `yeti_calibrate status` (and optional `yeti_calibrate timing`), and run `yeti_calibrate save` before upgrading to `normal` while preserving `0xF0000–0xFFFFF`. Full operational steps: [Stage 2: SWD Flashing & Calibration](../../docs/installation/02-firmware-and-calibration.md) · [`6σ` algorithm](../../docs/testing/calibration.md) · [60-key map](calibration-keys.csv).
- **Concurrent `USB500` charging + automatic USB HID priority**:

  | Host USB State | BQ24074 Charger Policy | Active HID Transport |
  |---|---|---|
  | Attached, unconfigured | Charging disabled (`USB100`, `/CE=1`) | Connected BLE profile (if any) |
  | Configured (`500 mA` accepted) | Charging enabled (`USB500`, `/CE=0`) | **USB takes automatic priority** |
  | USB suspended | Charging disabled, input Hi-Z (`1/1/1`) | ZMK suspend; resumes with host |
  | USB detached | No USB charging | Active BLE profile fallback |

- **Idle AFE gating & regulator mode**: Scanning runs at `4 ms` while active, switching after `30 s` idle to `30 ms` with `U8` (`AFE_EN`) gating off `OPA350` between idle frames (`CONFIG_ZMK_SLEEP=n` because EC keys cannot wake nRF System OFF). E73 selects `REG1` LDO mode with `REG0` DC/DC disabled (`0 dBm` TX, `15–30 ms` BLE connection request, `200–300 ms` connectable advertising).
