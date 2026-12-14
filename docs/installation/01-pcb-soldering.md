English | [Chinese](01-pcb-soldering.zh-CN.md)

# Stage 1: Bare-PCB Reflow & Bench Bring-Up

Use the complete 12-step illustrated soldering manual to populate all **75 fitted mainboard references** in stages and verify the power rails before flashing firmware:

- **Interactive Illustrated Web Guide (Recommended)**: [`docs/assembly/e73-corner/soldering.html`](../assembly/e73-corner/soldering.html)
- **Markdown Printable Guide**: [`docs/assembly/e73-corner/soldering.md`](../assembly/e73-corner/soldering.md)
- **75-Part Purchase & Reference CSV**: [`hardware/e73-hhkb-corner/mainboard-purchase.csv`](../../hardware/e73-hhkb-corner/mainboard-purchase.csv)

---

## Essential Rules Before Applying Solder Paste

1. **Inspect the bare 4-layer PCB first**:
   - Confirm outline (`285.0 × 94.6 mm`), ENIG flatness across all 60 front EC electrodes, tented through-vias, and intact solder-mask islands on `U5`, `U6`, `C42`, and `SW1`.
   - With a multimeter in continuity/resistance mode, confirm **no bare-board short** between `+3.3V`, `USB_5V` (`VBUS`/`USB_FEED`), `VSYS`, `BAT_CELL` (battery positive), and `GND`.
2. **Keep `JP1` and `J3` clean of solder**:
   - `JP1` is an unpopulated AFE gain jumper (`R16`/`R17` already set nominal gain `101`); leave `JP1` open.
   - `J3` is a bare 6-pad `1.27 mm`-pitch SWD pogo contact array; solder domes on `J3` cause uneven spring-pin contact.
   - Both sites are already omitted from the [`0.12 mm` stencil ZIP](../../delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip).
3. **Reflow the back side (`B.Paste`) BEFORE the front module (`F.Paste`)**:
   - **Back side first (74 parts)**: Align the `0.12 mm` `B.Paste` stencil using `J4`, `U5`, and `SW1` at three separated corners. Pay close attention to the split thermal-pad paste windows on **`U5` (`BQ24074`)** and **`U6` (`TPS63031`)**, diode/LED polarity (`D2`), IC pin-1 markers (`U2–U8`), and fine-pitch `1.0 mm` JST SH headers (`J1`, `J2`, `J4`, `J5`).
   - **Staged power check before `U1` (optional/recommended in the 12-step guide)**: Verify zero rail shorts, apply a current-limited `5.0 V` (`50 mA` initial screening limit) bench supply through `J1` (with `SW100` ON and **no battery connected**), and confirm a clean **`3.3 V`** (`3.20–3.40 V` screening window) output across `C45` before placing `U1`.
   - **Front side (`U1` `E73-2G4M08S1C` only)**: Support the populated underside on standoffs/spacers so back-side parts sit clear of the work surface. Align the `0.12 mm` `F.Paste` stencil (43 openings) to `U1` in the front lower-right corner. **`E73` has five connected bottom ground/thermal lands — edge hand-soldering alone is insufficient**; use controlled hot-air or reflow so all hidden bottom pads wet without bridging.

---

## Post-Solder Bench Sanity Check

Before moving to [Stage 2: Firmware Flashing & Calibration](02-firmware-and-calibration.md):

1. Keep the real lithium battery **disconnected**.
2. Check unpowered resistance across `C40` (`U5 IN`), `C42` (`VSYS`), `C45` (`+3.3V`), and `C32` (`U1 VBUS`) relative to `GND`.
3. Connect the `C5 → J4` 4-wire USB harness and `J5 → J1` 2-wire power bridge (`J5.1 → J1.1`, `J5.2 → J1.4`; leave `J1.2`/`J1.3` empty) after continuity-testing every pin end-to-end.
4. Apply current-limited `5.0 V` (`50 mA` initial screening limit), switch `SW100` ON, and confirm stable **`3.3 V`** (`3.20–3.40 V`) on `C45.1` and `J3.1` (`VTref`) with normal quiescent current and zero localized heating. Disconnect the bench supply completely before connecting a host USB cable or J-Link probe.
