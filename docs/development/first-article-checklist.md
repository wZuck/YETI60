English | [Chinese](first-article-checklist.zh-CN.md)

# CORNER-07 First-Article Sign-Off & Key-by-Key Acceptance Record

Copy this checklist and [`key-acceptance.csv`](../../delivery/YETI60-E73/06-validation/key-acceptance.csv) for each physical prototype unit. Record the PCB and firmware SHA-256 digests from [`manifest.json`](../../delivery/YETI60-E73/manifest.json), measured PCB thickness, C5 board ID, battery pack serial, printed bottom revision (`M05` vs `M05-relieved`), ambient temperature, host OS, USB cable, and test instruments. Automated CAD/CAM reports never substitute for measured physical entries.

---

## 1. Twelve-Stage Physical Sign-Off Table

| Stage | Physical Check & Procedure | Pass Criteria |
|---|---|---|
| **1. Factory CAM** | Compare factory CAM preview & stack-up against [PCB & Stencil Ordering](../purchasing/pcb-and-mechanical-ordering.md): 4 copper layers, NPTH/slots, via drills at `C42`/`C48`/`D2`, mask islands at `U5`/`U6`, and `0.12 mm` stencils (`43` front / `234` back cuts, `JP1`/`J3` uncut) | Factory confirms exact geometry & ordinary 4-layer stack without unauthorized edits |
| **2. Bare-Board E-Test** | Provide [`EC60-nRF52840.d356`](../../delivery/YETI60-E73/01-pcb/gerbers/EC60-nRF52840.d356) to the PCB shop and request CAM netlist comparison + flying-probe open/short result | `0` net mismatches, `0` bare-board opens/shorts; note any unprobed tented vias |
| **3. Staged Soldering** | Populate all 75 references (`B.Paste` back first, `F.Paste` `U1` second) per [Stage 1: Soldering](../installation/01-pcb-soldering.md); check unpowered rails and current-limited `5 V → 3.3 V` | Zero shorts, normal quiescent current, clean `3.3 V` on `C45` & `J3.1`, zero hot spots |
| **4. SWD Flash & USB Enum** | With battery disconnected, flash `calibrator.hex` over `J3` ([Stage 2](../installation/02-firmware-and-calibration.md)), cold-cycle power, verify `Mem32 0x00000000 2` (`200100A0 0000D25D`), and enumerate full-speed USB via `C5` | Programmer verifies; cold readback matches; host enumerates `12 Mb/s` cleanly ([USB Signal Test](usb-signal-test.md)) |
| **5. Bench Power & NTC Sim** | Run all states in [Bench Power Test](bench-power-test.md) using a `3.70 V` bipolar battery simulator and `2.2k / 10k / 33k` NTC switch lead (`≤100 mA` unconfigured, `≤500 mA` configured, `≤50 µC` attach inrush, `≤2.5 mA` suspend, `SW100` OFF `USB100`) | All `EN1/EN2/CE` states, hot/cold TS cutoffs, VINDPM foldback, and `U1 VBUS` (`4.35–5.50 V`) pass without resets |
| **6. Plate Coupon Fit** | Fit `K01–K06` samples into the `1U`, `2.25U`, and `6U` (`95.25 mm`) openings of [`plate-fit-coupon.dxf`](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.dxf) ([Stage 4](../installation/04-switches-and-plate.md#1-trial-fit-coupon-inspection)) | Plate measures `1.55–1.60 mm`; clips hold firmly; smooth full stroke at center and both ends |
| **7. Open-Bench 60 Keys** | Assemble plate/domes/springs + 28 standoffs (`H26` empty), capture/save all 60 keys, upgrade to `normal.hex` preserving `0xF0000–0xFFFFF`, and log [`key-acceptance.csv`](#key-by-key-record) | All 60 keys, Fn bindings, modifier release orders, and stabilized edges pass without chatter or drops |
| **8. Qualified Battery Pack** | Verify vendor-signed [Battery Pack RFQ](../purchasing/battery-pack-rfq.md) drawing (`≤85 × 43 × 4.8 mm`), polarity, separate `10k` NTC, and independent `15–43 °C` cutoff; log full CC/CV/termination curves | Clean termination within timer, safe temperatures, verified independent thermal cutoff, low off-state draw |
| **9. SLA Retainer Pilot** | Trim the front guide carrier and dry-fit on the pilot floor coupon with 4× `≤0.65 mm` OD wires ([Retainers](../installation/retainers.md)) | Remaining webs `≥ 0.30 mm`; smooth axial wire feed and secure side-film retention |
| **10. Cured Shell & Inserts** | Measure post-cured `top`, `bottom`, `cover-J2`, `cover-J4`; finish bores, cold-bond `4×M3 + 8×M2` inserts, and check external USB-C mating ([Stage 3](../installation/03-case-and-harness.md)) | Straight screw entry, flush covers, full USB-C plug seating, level stance on 4 SKUF feet |
| **11. M05 Dry-Fit & Lift** | Fit unpowered 9-wire harness, temporary guides, and inert pack gauge; release `J2` → `J4` with [tools](../installation/service-tool.md) & [parking supports](../installation/parking-support.md), lift deck `25 mm`, and reverse | Zero pinched leads, forced motion, contact strain, or plug bounce across repeated cycles |
| **12. Closed-Case Final** | Close the full keyboard with the qualified pack; repeat [key-acceptance.csv](#key-by-key-record) on USB-while-charging and battery BLE, plus [2–3 m BLE Range](ble-range-test.md) and thermal logging | Zero dropped/phantom keys or link drops at `2 m` & `3 m`; cell and `U5` temperatures within spec |

---

## Key-by-key record

Copy [`delivery/YETI60-E73/06-validation/key-acceptance.csv`](../../delivery/YETI60-E73/06-validation/key-acceptance.csv) (one copy for Stage 7 open-bench and a second copy for Stage 12 closed-case). Every row joins the physical position (`0–59`), matrix `(row, col)`, PCB electrode ID, and compiled ZMK HID usage (e.g., `0x07/0x29` for `Esc`):

1. **`usb_while_charging` column**: With USB configured and positive battery/simulator charge current verified, test every row over USB HID.
2. **`ble_on_battery` column**: Unplug USB, verify automatic handover to a paired BLE host on battery power, test every row, then plug USB back in and confirm immediate return to USB priority + charging. (Use a raw HID event monitor rather than a plain text box so standalone modifiers, key-up events, and transport source are unambiguous.)
3. **Row action types**:
   - `center`: Normal center press and release.
   - `left_edge` / `right_edge`: Extreme outer ends of `Enter`, `Left Shift`, and `Space` (must actuate and release cleanly without sticking).
   - `with_fn`: Hold `Fn`, tap target key, release `Fn`.
   - `release_fn_first` (`Fn + 1 → F1`): Hold `Fn`, press and hold `1`, release `Fn` **before** releasing `1`—confirm `F1` (`0x07/0x3A`) asserts and clears cleanly without leaking `1`, and a subsequent tap of `1` emits base-layer `1`.
   - Separately verify `Fn + Q..T` profile switching and `Fn + double-tap Backspace` (`≤400 ms`) single-slot bond clear ([Stage 2](../installation/02-firmware-and-calibration.md#4-daily-usbble-switching-profiles--single-slot-bond-reset)).
