English | [Chinese](harness-study.zh-CN.md)

# E73 9-Conductor 3D Routing & Clearance Study

This study documents the continuous 3D wire-solid collision, bend-radius, and endpoint-polarity checks backing the **CORNER-07** nine-conductor internal harness ([`harness-study.json`](../../hardware/e73-hhkb-corner/audit/harness-study.json) · [`e73-corner-harness-spec.json`](../../hardware/e73-corner-harness-spec.json)). For hands-on crimping, twisting, and M05/relieved-trial wire lengths, follow [Stage 3: Case & Harness](../installation/03-case-and-harness.md).

![Nine-conductor coordinate plan](../engineering/images/e73-corner-harness.png)

---

## 1. Harness Topology & Connector Summary

| Harness | Mainboard Header | Opposite End | Pin-to-Pin Net Assignment |
|---|---|---|---|
| **USB (`4` wires)** | `J4` (`SM04B-SRSS-TB` → `SHR-04V-S`) | `C5` (`SHR-04V-S`) | `1→1` USB supply, `2→2` `D−`, `3→3` `D+`, `4→4` `GND` |
| **Power bridge (`2` wires)** | `J5` (`SM02B-SRSS-TB`, rotated `180°` → `SHR-02V-S`) | `J1` (`SHR-04V-S`) | `J5.1 → J1.1` `VBUS`, `J5.2 → J1.4` `GND` (`J1.2`/`J1.3` empty) |
| **Battery (`3` wires)** | `J2` (`SM03B-SRSS-TB` → `SHR-03V-S`) | Protected 1S pack (`[0, 14, 4.5] mm` local exit) | `1` `PACK+` (Red), `2` `PACK−` (Black), `3` separate `10k` `NTC` (Yellow) |

Total net loose housings/contacts across all 9 conductors: **`3 × SHR-04V-S`**, **`1 × SHR-02V-S`**, **`1 × SHR-03V-S`**, and **`15 × SSH-003T-P0.2-H`** contacts (the 3 battery contacts + `SHR-03V-S` housing are supplied attached to the custom pack). All conductors use 28 AWG stranded copper with **measured insulation `OD ≤ 0.65 mm`**.

---

## 2. Geometric & Tolerance Scope Verified in CAD

- **Full continuous round-wire solids**: Models all 9 conductors (plus conservative full outer tubes around the twisted `D−`/`D+` pair) rather than sparse point samples.
- **Obstacle closure**: Checks against all 75 fitted component envelopes (with explicit incoming Z-height bounds), 28 installed PCB fasteners, C5 STEP + 4 fasteners, mated plug bodies, mainboard PCB, top/bottom shells (`~2.01 mm` minimum retained rear-channel wall after case tolerance), and the `85 × 43 × 4.8 mm` maximum battery envelope.
- **Three PCB thickness endpoints**: Evaluated at **`1.44 mm`**, **`1.6062 mm` (nominal)**, and **`1.76 mm`**, enforcing **`≥ 4.0 mm`** static bend radius, **`±0.25 mm`** global route-motion envelope (`±0.10 mm` relative within non-twisted same-harness pairs), and **`≥ 0.15 mm`** residual clearance (`0.156 mm` worst inter-harness gap, `0.165 mm` worst PCB gap).

---

## 3. Reproducing the Routing Study

```sh
"${KICAD_PYTHON:-python3}" scripts/export_e73_harness_map.py
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_corner_harness.py --publish
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/draw_e73_corner_harness.py
```
