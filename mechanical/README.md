English | [Chinese](README.zh-CN.md)

# YETI60 Mechanical CAD Overview

This directory holds shared base CAD models, DXF switch plates, and JSON dimensional contracts derived from [fredlb/felk60](https://github.com/fredlb/felk60) (`325.700 × 125.200 × 31.190 mm` unscaled case exterior). `variants/raytac/mechanical` symlinks here so base geometry and contracts remain single-sourced across variants.

---

## Active E73 CORNER-07 vs Raytac Mechanical Files

Do **not** mix plates, bottom shells, or wire-length tables between variants:

| Component | Active E73 CORNER-07 Selection | Raytac SH3 Selection (`variants/raytac/`) |
|---|---|---|
| **Top shell** | [`generated/yeti60-top.step`](generated/yeti60-top.step) (`delivery/YETI60-E73/02-mechanical/top.stl`) | [`generated/yeti60-top.step`](generated/yeti60-top.step) |
| **Bottom shell & covers** | **M05 / relieved-trial bottom + `J2`/`J4` covers** in [`hardware/e73-hhkb-corner/mechanical/service-case-m05/`](../hardware/e73-hhkb-corner/mechanical/service-case-m05/bottom-m05-REVIEW.step) ([Ordering](../docs/purchasing/pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list)) | Short-USB revised bottom in [`variants/raytac/hardware/usb-short-route/`](../variants/raytac/hardware/usb-short-route/MECHANICAL-FIT.md) (base input [`generated/yeti60-bottom.step`](generated/yeti60-bottom.step)) |
| **304 stainless plate (`1.60 mm`)** | [`e73-fit/yeti60-e73-niz-m01.dxf`](e73-fit/yeti60-e73-niz-m01.dxf) (`28 × M2×0.4` tapped axes, `H26` omitted, `0.40 mm` outer inset) | [`felk60_plate_hhkb.plate-mount.dxf`](felk60_plate_hhkb.plate-mount.dxf) (`C04` revision in `variants/raytac/`) |
| **Brass standoffs (`28` pcs)** | [`generated/yeti60-standoff-46.step`](generated/yeti60-standoff-46.step) (`4.50 ±0.03 mm` shoulder + `0.10 mm` polyimide disc = `4.60 mm` stack) | Same `YETI60-STANDOFF-46` specification |
| **Gaskets (`4 × 33 × 3 mm` / side)** | **`2.0 mm`** lower stock + **`1.2 mm`** upper stock | **`2.0 mm`** lower stock + **`1.2 mm`** upper stock |
| **Stack & process contracts** | [`assembly-spec.json`](assembly-spec.json) · [`pcb-fabrication-spec.json`](pcb-fabrication-spec.json) · [`yeti60-key-mechanism.e73.json`](yeti60-key-mechanism.e73.json) | [`assembly-spec.raytac.json`](assembly-spec.raytac.json) · [`yeti60-key-mechanism.json`](yeti60-key-mechanism.json) |

*(Note: `felk60_plate_hhkb.audited.dxf` preserves the upstream `1.2 mm` FELK60 HHKB reference geometry with repaired DXF dictionary handles for derivation audits.)*

---

## Related E73 Guides

- **CNC & SLA 3D-printing order settings**: [PCB, Stencil, CNC & 3DP Ordering](../docs/purchasing/pcb-and-mechanical-ordering.md)
- **Shell bore finishing, inserts & 9-wire harness**: [Stage 3: M05 Shell Inspection, Inserts & 9-Wire Harness](../docs/installation/03-case-and-harness.md)
- **Switch coupon, NiZ assembly & stabilizers**: [Stage 4: Plate Coupon, NiZ Switches, Stabilizers & Gasket Stack](../docs/installation/04-switches-and-plate.md)
- **Service tools & 25 mm vertical deck lift**: [Stage 5: Case Closure & Safe Disassembly](../docs/installation/05-service-and-disassembly.md) · [Case Service Study](../docs/development/case-service-study.md)
