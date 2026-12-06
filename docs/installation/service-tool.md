English | [Chinese](service-tool.zh-CN.md)

# M05 Parallel-Jaw Service Tool

The parallel-jaw tool reaches `J2` and `J4` through the M05 underside access openings and grips the outer side walls of the `SHR-03V-S` and `SHR-04V-S` housings near the wire exit without pulling on the wires ([JST SH dimensions](https://www.jst.com/wp-content/uploads/2025/06/eSH.pdf) · [JST handling precautions](https://www.jst-mfg.com/product/pdf/eng/handling_e.pdf)). Build **two complete tools** so both `J2` and `J4` stay held on the [parking supports](parking-support.md) during deck lift.

![Blade profile and opposing grips in the J2 position](../../hardware/e73-hhkb-corner/audit/m05-tool-drawing.png)

---

## 1. Parts Required for One Tool (Multiply ×2 for One Keyboard)

| Part | Qty per Tool | File / Specification |
|---|---:|---|
| **Printed grip** | 2 | [`parallel-grip.stl`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/tool/parallel-grip.stl) / [`parallel-grip.step`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/tool/parallel-grip.step) — tough insulating SLA resin, `100%` scale (`mm`) |
| **Stainless jaw blade** | 2 | [`blade-06mm-profile.dxf`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/tool/blade-06mm-profile.dxf) — `0.60 mm` spring stainless sheet, deburred all around |
| **Blade electrical insulation** | As needed | Thin, tough insulating film/coating over all metal entering the shell; **finished insulated blade thickness `≤ 0.80 mm`** |
| **Parallel guide pins** | 2 | `Ø2 × 25 mm` straight dowel pins (press/bonded in one grip, smooth sliding fit in the opposing grip) |
| **Blade mounting screws** | 4 sets | Low-head `M2 × 8 mm` screws + nuts (heads kept clear inside the inter-grip gap) |
| **Clamping thumbscrew** | 1 set | `M3 × 25 mm` screw + nut + washers in the lower central hole for controlled hand clamping |

---

## 2. Assembly & Unpowered Qualification

1. Rotate the second printed grip `180°` about its vertical axis so the two blade pockets face each other, bolt in both insulated blades at equal tip projection, fit the two `Ø2 × 25 mm` guide pins in the outer bores and the `M3 × 25 mm` screw in the center bore, and verify smooth, skew-free sliding.
2. Test grip force against a spare mated `SHR-03V-S` / `SHR-04V-S` header outside the keyboard first, confirming firm release without slipping, gouging the plastic housing, or nicking wire insulation.
3. With disconnected cables and the inert battery gauge in the M05 shell, verify the `4.50 mm` (`+Y` at `J2`) and `4.00 mm` (`−X` at `J4`) axial release strokes and `0.45 mm` downward parking drop ([CAD stroke audit](../../hardware/e73-hhkb-corner/audit/m05-tool.json)).
