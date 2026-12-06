English | [Chinese](project-files.zh-CN.md)

# Open & Verify the Correct E73 KiCad Project

The active lower-right, front-mounted E73 mainboard is **CORNER-07**:

- **Editable KiCad project**: [`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro)
- **Editable KiCad PCB**: [`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb)
- **Bundled offline copy**: `01-pcb/source/` inside `delivery/YETI60-E73/` (includes all schematic sheets, `YAECKB.kicad_sym`, `YAECKB.pretty/`, and local 3D STEP models)

> [!WARNING]
> **Do Not Identify Boards by Filename Alone**: Upstream attribution retains the shared stem `EC60-nRF52840` across variants (`hardware/e73-usb-repair/EC60-nRF52840.kicad_pcb` is a read-only intermediate comparison baseline, and `variants/raytac/` is the separate Raytac MDBT50Q module tree). Always open `hardware/e73-hhkb-corner/` (or `delivery/YETI60-E73/01-pcb/source/`) and verify the coordinates below.

---

## 1. Visual & Coordinate Checks in KiCad PCB Editor

| Feature | Expected Value on Selected `CORNER-07` Board |
|---|---|
| **`U1` (`E73-2G4M08S1C`)** | **Front (`F.Cu`)**, footprint origin `(332.0, 195.0) mm`, `0°` (`X 332–350, Y 182–195 mm`) |
| **`C30` (`10 µF` 0603 bulk decoupling)** | **Back (`B.Cu`)**, `(327.8, 187.8) mm`, `180°` (beside `C31` at `(329.0, 189.7) mm` near `U1.19`) |
| **`J5` (`2`-pin power bridge)** | **Back (`B.Cu`)**, `(335.5, 117.5) mm`, **`180°`** (rotated forward for M05 cable clearance) |
| **`J4` (`4`-pin USB input)** | **Back (`B.Cu`)**, `(346.1, 110.7) mm`, `90°` |
| **Board outline (`Edge.Cuts`)** | **`285.0 × 94.6 mm`** straight right edge (upper-right RF wing removed) |
| **Active key electrodes** | **60** HHKB sensing positions (`SW72`/`SW73` corner electrodes removed) |
| **Stack & vias** | Ordinary 4-layer FR-4 (`1.6 mm`), **852** mechanical through-vias, **4,718** copper trace/arc segments |

---

## 2. CORNER Revision Milestones & Digest Verification

- **CORNER-01..04 (`b523e60` → `d8c1bf0`)**: Relocated `U1` to the lower-right HHKB corner, completed 4-layer ordinary-via routing with zero DRC/unconnected errors, removed copper stubs, and rotated `J5` to `180°`.
- **CORNER-05..06**: Widened three USB supply spans (`0.133 Ω` total positive PCB trace resistance at `20 °C`) and increased `C42`, `C48`, and `SW1.2` ground-via clearances.
- **CORNER-07 (`a438425` → `8e448f8`)**: Enlarged `U5`/`U6` exposed-pad mask islands with split stencil windows, trimmed `C42`/`SW1` mask openings, moved the `D2` ground via (`≥0.230 mm` drill-to-opening gap across all 852 vias), relocated `C30` from the legacy top-right stub to `(327.8, 187.8) mm` (`4,718` total copper segments), and paired two-sided `0.12 mm` stencils (`43` front / `234` back cuts).

Note that `.kicad_pro` does not change on every trace edit—always verify board identity via `source_PCB_sha256` in [`delivery/YETI60-E73/manifest.json`](../../delivery/YETI60-E73/manifest.json) and [`hardware/e73-hhkb-corner/firmware/manifest.json`](../../hardware/e73-hhkb-corner/firmware/manifest.json) (`python3 scripts/check_e73_delivery.py`). Historic MX switch 3D references inside `.kicad_pcb` are upstream placeholders; use the [Installation Assembly Views](../installation/README.md) for the actual NiZ/M05 mechanical stack.
