English | [Chinese](calibration.zh-CN.md)

# Guarded Per-Key `6σ` Calibration Specification

This document specifies the portable integer `6σ` threshold calculation and rejection rules implemented in [`firmware/yeti60/calibration.c`](../../firmware/yeti60/calibration.c) and verified under ASan/UBSan by [`tests/yeti60/calibration.c`](../../tests/yeti60/calibration.c) ([CORNER-07 suite report](../../hardware/e73-hhkb-corner/firmware/calibration.json)). For step-by-step SWD flashing and USB serial capture instructions, follow [Stage 2: Firmware Flashing & Calibration](../installation/02-firmware-and-calibration.md).

---

## 1. Capture Workflow Summary

1. Assemble the finished switch plate, 45g domes, conical springs, and insulated standoffs (`4.60 mm` nominal stack) before calibrating.
2. Open the calibrator's USB CDC console (`115200 8N1`), release all keys, and send `yeti_calibrate release` (`128` full scan frames; re-running `release` resets prior pressed captures).
3. For each of the **60 active keys** in [`firmware/target/calibration-keys.csv`](../../firmware/target/calibration-keys.csv) ([Raytac map](../../variants/raytac/firmware/target/calibration-keys.csv)), press and **hold** the key down before sending `yeti_calibrate press ROW COL` (`128` samples; bare unlabeled `press` is rejected). The remaining 15 raw matrix intersections are masked inactive.
4. Inspect margins with `yeti_calibrate status` (and diagnostic SAADC scan-window ticks with `yeti_calibrate timing`) and commit the `308`-byte CRC32-protected record to NVS (`0xF0000–0xFFFFF`) with `yeti_calibrate save` only after all 60 keys pass.
5. Upgrade to the matching `normal` image without erasing `0xF0000–0xFFFFF`. The stored calibration version fingerprint binds the pin map, devicetree, native PCB bytes, scanner timings, and algorithm—any change invalidates stored thresholds and requires recapture. Never copy calibration records across keyboards.

---

## 2. Guarded Threshold Equations & Rejection Criteria

Each state requires `≥ 64` labeled samples (`128` captured on target). Any sample saturating at `≥ 4090`, a pressed-to-released span `< 32` ADC codes, or an insufficient `6σ` separation (`top - bottom < 4` codes) is rejected using 64-bit integer variance accumulation:

```text
sigma  = ceil(sqrt(ceil(sample_variance)))
G      = max(6 * sigma_released, 6 * sigma_pressed, 1 code)
bottom = released_max + G + 1
top    = pressed_min  - G - 1
require: pressed_min - released_max >= 32  and  top - bottom >= 4
low    = bottom + floor(0.35 * (top - bottom))
high   = bottom + floor(0.65 * (top - bottom))
```

This guarantees `released_max + G < low < high < pressed_min - G` across all accepted captures. Verify physical operation under simultaneous USB charging and battery BLE in the [First-Article Checklist](../development/first-article-checklist.md).
