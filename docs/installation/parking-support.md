English | [Chinese](parking-support.zh-CN.md)

# M05 Plug Parking Supports

The `J2` and `J4` parking supports bolt onto the M05 underside cover inserts and cradle the exposed `Ø2 mm` guide pins of both [parallel-jaw service tools](service-tool.md), holding the unplugged `J2` and `J4` housings `0.45 mm` lower so the PCB/plate deck can lift `25 mm` straight up without catching ([`m05-parking-support.json`](../../hardware/e73-hhkb-corner/audit/m05-parking-support.json) · [`m05-lift.json`](../../hardware/e73-hhkb-corner/audit/m05-lift.json)).

![J2 and J4 parking supports fitted to the M05 underside](../../hardware/e73-hhkb-corner/audit/m05-parking-support.png)

---

## 1. Parts Required for One Set

| Part | Qty | File / Specification |
|---|---:|---|
| **`J2` carrier & rod shelf** | 1 + 1 | Carrier [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-carrier.stl) / [STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-carrier.step) + Shelf [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-rod-shelf.stl) / [STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-rod-shelf.step) |
| **`J4` carrier & rod shelf** | 1 + 1 | Carrier [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-carrier.stl) / [STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-carrier.step) + Shelf [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-rod-shelf.stl) / [STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-rod-shelf.step) |
| **Shelf brass inserts & screws** | 4 + 4 | Cold-bond `4 ×` knurled `M2 × 0.4` (`OD 3.2 × 2.5 mm`) inserts into the carrier bores (`Ø3.35 × 3.2 mm` deep); fasten shelves with `4 × M2 × 5 mm` screws |
| **Carrier mounting screws** | 4 | Reuse the four low-head `M2 × 0.4 × 4 mm` access-cover screws |
| **Saddle shims & nylon zip-ties** | 4 + 4 | Smooth insulating shims (`0.436 mm` for `1.44 mm` PCB, **`0.270 mm` nominal for `1.6062 mm` PCB**, `0.116 mm` for `1.76 mm` PCB) + `4 ×` zip-ties (`≤ 2.2 × 0.8 mm` strap) |

Print all four resin parts at `100%` scale in `mm`, post-cure, finish the carrier `M2` bores, and cold-bond the 4 shelf inserts before use.

---

## 2. Operating Sequence

1. Remove `cover-J2` and `cover-J4` and bolt both carriers onto the cover inserts **before** inserting the jaw tools.
2. Grip and withdraw `J2` (`+Y` `4.50 mm`), lower `0.45 mm`, raise the `J2` rod shelf from below with the matching saddle shims, fasten two `M2 × 5 mm` screws, and cinch two zip-ties around the guide pins so the tool cannot slide or bounce upward.
3. Repeat at `J4` (`−X` `4.00 mm`, lower `0.45 mm`), confirm free wire feed through the retainers, and perform the `25 mm` vertical deck lift ([Stage 5](05-service-and-disassembly.md)). Reverse (`J4` seated before `J2`) during reassembly.
