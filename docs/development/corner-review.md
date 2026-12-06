English | [Chinese](corner-review.zh-CN.md)

# E73 CORNER-07 Placement, Routing & Fit Review

**Selected Development Baseline (Order Release Open)**: [`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro) and [`hardware/e73-corner-spec.json`](../../hardware/e73-corner-spec.json) place the `E73-2G4M08S1C` module on the **front (`F.Cu`)** in the unused lower-right HHKB corner while keeping all 74 other parts on the **back (`B.Cu`)** and reusing the unchanged **UDB C5 JSH** daughterboard.

![Actual PCB geometry and corner detail](../../hardware/e73-hhkb-corner/audit/corner-layout.png)

---

## 1. Controlled Component Coordinates & Layout Rules

Coordinates are KiCad top-view (`F.Cu`) millimetre coordinates:

| Reference | Origin `(X, Y) mm` | Angle | Side & Role |
|---|---|---|---|
| `U1` (`E73-2G4M08S1C`) | `(332.0, 195.0)` | `0°` | **Front**; body occupies `X 332–350, Y 182–195 mm` |
| `J4` (`USB_C5_INPUT`) | `(346.1, 110.7)` | `90°` | **Back**; retained pose mating with 4-wire C5 harness |
| `J5` (`USB_POWER_OUT`) | `(335.5, 117.5)` | `180°` | **Back**; rotated forward ([`e73-corner-j5-repair.json`](../../hardware/e73-corner-j5-repair.json)) |
| `C30` (`10 µF` 0603) | `(327.8, 187.8)` | `180°` | **Back**; relocated `+3.3V` bulk decoupling (`~2.34 mm` trace to `U1.19`) |
| `C31` (`100 nF` 0402) | `(329.0, 189.7)` | `180°` | **Back**; local `+3.3V` HF decoupling (`~1.17 mm` to `U1.19`) |
| `C32` (`4.7 µF` 0603) | `(336.5, 194.0)` | `180°` | **Back**; local `USB_5V` decoupling beside `U1.27` |
| `R24`, `R25` (`100 kΩ` 0402) | `(319.0, 194.0)` / `(323.0, 194.0)` | `−90°` / `180°` | **Back**; retained `COL14` / `COL13` pull-downs shared by active keys |

Key layout invariants verified by [`placement-check.json`](../../hardware/e73-hhkb-corner/audit/placement-check.json):
- **60 active HHKB electrodes preserved**: Only unused corner electrodes `SW72`/`SW73` (copper pads, not purchased switches) were removed; all 60 active keys, 43 module pin nets, and 29 PCB mounting features (`26 × H*` + `3` outline holes/slots; `28` installed mounts with `H26` left empty) are preserved.
- **Straight `285.0 × 94.6 mm` board edge**: Restores the straight right edge without the old upper-right wing.
- **Paired USB full-speed routing**: `0.30 mm` `B.Cu` traces at `0.50 mm` center-to-center spacing (`0.20 mm` gap) over continuous `In2.Cu` ground (`COL14` backbone moved to `In1.Cu` to keep the `In2.Cu` ground corridor unbroken), transitioning through two ordinary vias to `U1`.
- **Ordinary mechanical through-vias only**: **33** module/USB escape vias + **86** routed/repair vias = **119** newly generated `0.50 / 0.30 mm` tented through-vias outside SMD pads (**852** through-vias across the entire board).

---

## 2. Antenna Keepout & Mechanical Z-Height Limits

- **Antenna region**: The ceramic antenna at the right end of `U1` (`X 347–350, Y 182–195 mm`, `39 mm²`) has a verified 4-layer copper keepout to the right board edge. However, the `1.60 mm` 304 stainless plate still projects above this `39 mm²` band at `1.10 mm` Z clearance—see the [2–3 m BLE Range & Window-Plate Trial](ble-range-test.md) for physical testing and the optional window-cutout plate DXF.
- **Installed height limits (`4.60 mm` plate-to-PCB gap)**: Maximum installed component heights including solder fillets are **`3.2 mm`** (`U1` front; `J2`/`J4`/`J5` back), **`1.0 mm`** (`C30`, `C32`, `C44`, `U6`), **`0.65 mm`** (`C31`), and **`0.60 mm`** (`R24`, `R25`, `R45–R47`).

---

## 3. Automated Verification Status

| Gate | Verified Artifact & Result |
|---|---|
| **Placement & strict native DRC** | [`placement-check.json`](../../hardware/e73-hhkb-corner/audit/placement-check.json) — `60` keys, `43` U1 pins, `0` DRC errors, `0` unconnected items, `0` schematic parity diffs (`100` inherited non-purchased electrode courtyard warnings verified) |
| **Fault-injection witnesses** | [`placement-faults.json`](../../hardware/e73-hhkb-corner/audit/placement-faults.json) — rejects wrong GPIO, electrode overlap, copper inside antenna keepout, and wrong `J5` rotation |
| **USB reference & whole ground** | [`USB-reference.json`](../../hardware/e73-hhkb-corner/audit/USB-reference.json) — continuous `In2.Cu` reference and stitched ground network verified ([signal model](usb-signal-test.md)) |
| **3D component & switch bounds** | [`local-models.json`](../../hardware/e73-hhkb-corner/audit/local-models.json) · [`corner-fit.json`](../../hardware/e73-hhkb-corner/audit/corner-fit.json) — clears 60 NiZ `16×16 mm` envelopes, 6 stab housings, 3 wire bands, and 28 mounts across `1.44–1.76 mm` PCB thickness |
| **Power, CAM & firmware** | [Power & Process](power-and-process.md) · [Aperture Review](aperture-review.md) · [`firmware/manifest.json`](../../hardware/e73-hhkb-corner/firmware/manifest.json) — all automated checks pass; physical first-article gates remain open |

---

## 4. Reproducing the Corner Audit Checks

Run from the repository root using your configured `KICAD_PYTHON` (KiCad 10 `pcbnew`) and `uv` environment ([Developer Guide](README.md#22-cad-cam--kicad-audit-environment)):

```sh
"${KICAD_PYTHON:-python3}" scripts/check_e73_corner.py --require-routed
"${KICAD_PYTHON:-python3}" scripts/test_e73_corner.py
"${KICAD_PYTHON:-python3}" scripts/export_e73_corner_geometry.py
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_corner_usb.py --require-pass
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_usb_local_models.py --base hardware/e73-hhkb-corner --work .assembly-work/e73-corner/models --kicad-python "${KICAD_PYTHON:-python3}"
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_corner_fit.py
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/draw_e73_corner.py
```
