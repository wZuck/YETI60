English | [Chinese](02-firmware-and-calibration.zh-CN.md)

# Stage 2: SWD Flashing, 60-Key Calibration & Daily Operation

This guide covers programming the pre-built **CORNER-07** firmware over `J3` SWD, capturing guarded per-key electrocapacitive thresholds, upgrading to normal firmware without erasing calibration, and managing Bluetooth profiles. (To recompile firmware from C/ZMK source, see the [Developer Guide](../development/README.md#3-rebuilding-firmware--running-host-sanitizer-tests).)

- **Firmware Manifest**: [`hardware/e73-hhkb-corner/firmware/manifest.json`](../../hardware/e73-hhkb-corner/firmware/manifest.json) (or `05-firmware/manifest.json` in the delivery folder)
- **Step 1 Image (Calibrator HEX)**: [`hardware/e73-hhkb-corner/firmware/releases/calibrator/yeti60-e73.hex`](../../hardware/e73-hhkb-corner/firmware/releases/calibrator/yeti60-e73.hex)
- **Step 2 Image (Normal HEX)**: [`hardware/e73-hhkb-corner/firmware/releases/normal/yeti60-e73.hex`](../../hardware/e73-hhkb-corner/firmware/releases/normal/yeti60-e73.hex)

> [!WARNING]
> **Always Flash `.hex` (Not Raw `.bin`) on Initial Programming**: The `.hex` file starts at `0x00000000` (no USB UF2 bootloader) and programs `UICR.NFCPINS` (`0x1000120C = 0xFFFFFFFE`) so `P0.09` (`APLEX_EN_PIN_1` mux enable) and `P0.10` (`PGOOD_N`) operate as GPIOs instead of NFC antenna pins. Never flash a Raytac binary onto an E73 board.

---

## 1. J3 SWD Pinout & Initial Calibrator Flash

1. **Verify `J3` 6-pin pogo map & power**:
   - Install [SEGGER J-Link Commander](https://kb.segger.com/J-Link_Commander) and use a `3.3 V`-capable J-Link probe.
   - Keep the real battery **disconnected**. Power the mainboard from a single verified source (`SW100` ON) and confirm `3.3 V` on `J3.1` (`VTref` — reference sense input only, **never** back-power the board from the probe or connect two competing `5 V` supplies!).
   - **`J3` backside pad assignments**: `Pin 1 = VTref (3.3 V)`, `Pin 2 = SWDIO`, `Pin 3 = GND`, `Pin 4 = SWDCLK`, `Pin 5 = RESET_N`, `Pin 6 = GND` (match the orientation shown in [Step 10 of the Soldering Guide](../assembly/e73-corner/soldering.html#step-10)).
2. **Flash `calibrator/yeti60-e73.hex`**:
   Open a terminal in `hardware/e73-hhkb-corner/firmware/` (or `delivery/YETI60-E73/05-firmware/`) and run (`JLink.exe` on Windows):

   ```sh
   JLinkExe -device nRF52840_xxAA -if SWD -speed 1000 -autoconnect 1
   ```

   At the `J-Link>` prompt:

   ```text
   r
   h
   loadfile releases/calibrator/yeti60-e73.hex
   r
   g
   q
   ```

3. **Cold-boot verification readback**:
   - Disconnect the J-Link probe and completely remove board power, then reapply power so the calibrator boots cold.
   - Reconnect J-Link and run `Mem32 0x00000000 2` (decline any unlock/erase prompt!), confirming the first two words match the CORNER-07 calibrator vector (`200100A0 0000D25D`), then enter `g` and `q`.
   - *(Note on blank nRF52840 Fxx+ silicon: if initial programming or cold readback is blocked by factory `APPROTECT`, run [Nordic `nrfutil device recover`](https://docs.nordicsemi.com/r/bundle/nrfutil/page/nrfutil-device/guides/programming_recovery.html/recovering-nrf52-nrf54l-and-nrf91-series-devices) **once** on the blank board and re-flash `calibrator/yeti60-e73.hex`. Never run `recover` after calibrating, as it erases the `0xF0000–0xFFFFF` settings partition!)*

---

## 2. Assemble the Sensing Stack & Capture All 60 Keys

Finger-touching bare PCB pads does **not** calibrate the keyboard. Assemble the `1.60 mm` stainless plate, 60 NiZ housings/sliders, 45g silicone domes, 60 conical springs, and 28 insulated standoffs ([Stage 4: Switches & Plate](04-switches-and-plate.md)) on an insulating bench support first.

1. Disconnect any external bench supply, then plug the keyboard (`C5`) into your host computer with a USB data cable.
2. Open the calibrator's USB CDC serial port (`115200 8N1`, no flow control) using a second keyboard, and keep the [60-key row/column map](../assembly/e73-corner/calibration-keys.csv) handy:

   ![60-key decimal row,col calibration coordinates](../assembly/e73-corner/images/calibration.svg)

3. **Capture released baseline (128 frames)**: Leave all keys untouched and send:

   ```text
   yeti_calibrate release
   ```

   Wait for the `128`-frame completion message (re-running `release` resets prior pressed captures).
4. **Capture each of the 60 keys (`row col` in decimal)**:
   - Press and **hold** the target key all the way down **before** sending its command (e.g., top-left `Esc` at `0,0`):

     ```text
     yeti_calibrate press 0 0
     ```

   - Keep the key held steady until the `128`-sample completion message prints, then release it. Repeat for all 60 active keys (for stabilized keys, press the keycap normally; the 6 side stabilizer stems are passive).
5. **Inspect margins, timing & save to NVS**:
   - Run `yeti_calibrate status` to inspect per-key sample counts, released/pressed extrema, and `6σ` guard margins ([algorithm details](../testing/calibration.md)), and `yeti_calibrate timing` to inspect diagnostic SAADC pulse-to-sample tick bounds. Re-run `yeti_calibrate press <row> <col>` on any rejected key until all 60 keys report valid.
   - Persist the `308`-byte CRC32-protected record to flash (`0xF0000–0xFFFFF`):

     ```text
     yeti_calibrate save
     ```

---

## 3. Upgrade to Normal Firmware (Preserving Calibration & Bonds)

> [!CAUTION]
> `nrfutil device program` defaults to a **full-chip erase**, which wipes your calibration and Bluetooth bonds! Always use `prepare-normal-update.py` and the explicit `ERASE_RANGES_TOUCHED_BY_FIRMWARE` option below.

Working inside `delivery/YETI60-E73/05-firmware/` (or using `scripts/prepare_e73_normal_update.py` from the repo root), close J-Link Commander and run ([`nrfutil` setup](https://docs.nordicsemi.com/r/bundle/nrfutil/page/guides/installing_commands.html/installing-latest-commands)):

```sh
nrfutil install device
nrfutil device list
PROBE=123456789   # Replace with your J-Link serial number

# 1. Build an application-only (< 0xF0000) HEX and back up settings
python3 prepare-normal-update.py prepare yeti60-e73-update.hex
nrfutil device read --serial-number "$PROBE" --address 0x1000120C --bytes 4
nrfutil device read --serial-number "$PROBE" --address 0xF0000 --bytes 65536 --to-file settings-before.hex
python3 prepare-normal-update.py check-settings settings-before.hex

# 2. Flash only touched application sectors, then verify settings are untouched
nrfutil device program --serial-number "$PROBE" --firmware yeti60-e73-update.hex \
  --options chip_erase_mode=ERASE_RANGES_TOUCHED_BY_FIRMWARE,verify=VERIFY_READ,reset=RESET_NONE
nrfutil device read --serial-number "$PROBE" --address 0xF0000 --bytes 65536 --to-file settings-after.hex
python3 prepare-normal-update.py compare-settings settings-before.hex settings-after.hex

# 3. Reset into normal firmware once same_settings == true
nrfutil device reset --serial-number "$PROBE"
```

*(Keep `settings-before.hex` private and local—it contains your calibration data and any saved BLE bonding keys. Changing domes, springs, housings, plate thickness, or firmware calibration version requires a fresh 60-key capture.)*

---

## 4. Daily USB/BLE Switching, Profiles & Single-Slot Bond Reset

- **Automatic USB priority + charging**: Plugging into a USB data host enumerates `USB500` charging and routes HID over USB automatically (even while Bluetooth stays connected). Unplugging USB falls back immediately to the active Bluetooth profile; charge-only adapters do not enumerate as a USB host.
- **Idle power saving**: Active scanning runs at `4 ms` (`250 Hz`); after `30 s` idle with no held key, scanning slows to `30 ms` and gates the `OPA350` AFE via `U8` (`AFE_EN`), waking back to `4 ms` on the first key edge.
- **Select Bluetooth profile (`0–4`)**: Hold **`Fn`** (`ROW3/COL14`, bottom-right corner) and tap **`Q`**, **`W`**, **`E`**, **`R`**, or **`T`**.
- **Guarded single-slot Bluetooth clear**: Select the target profile slot (`Fn + Q..T`), then hold **`Fn`** and **double-tap `Backspace` within `400 ms`**. A single `Fn + Backspace` tap or long hold intentionally does nothing so bonds cannot be wiped accidentally; other profile slots and calibration remain untouched.
