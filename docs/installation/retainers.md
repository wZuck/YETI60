English | [Chinese](retainers.zh-CN.md)

# E73 Cable Retainers: Carrier Finishing & 17-Film Placement

The **E73 CORNER-07 / M05** internal harness uses **16 rigid resin guides** and **17 cut/folded polyimide film pieces** (`33` total pieces) to keep all nine 28 AWG conductors clear of components, fasteners, and moving parts during closed-case service.

- **Master 33-row part & file CSV**: [`delivery/YETI60-E73/02-mechanical/retention/parts.csv`](../../delivery/YETI60-E73/02-mechanical/retention/parts.csv)
- **Individual 16-part STL archive (reference)**: [`M05-retainer-STLs-REVIEW.zip`](../../delivery/YETI60-E73/02-mechanical/retention/M05-retainer-STLs-REVIEW.zip)
- **1:1 film cutting template (50 mm scale bar)**: [`film-blanks.svg`](../../hardware/e73-hhkb-corner/mechanical/retention/film-blanks.svg)

![M05 seated cable paths](../../hardware/e73-hhkb-corner/audit/m05-harness-plan.png)

---

## 1. Why Connected SLA Carriers Are Used (and How to Trim Them)

Individual guide pieces are smaller than JLC3DP's ordinary SLA single-part size floor (`5×5×5 mm` or `10×2×2 mm`; [`m05-retainer-process.json`](../../delivery/YETI60-E73/06-validation/m05-retainer-process.json)). For the **M05 relieved trial**, all 16 guides are grouped into **three printable connected SLA carriers** ([upload links](../purchasing/pcb-and-mechanical-ordering.md#m05-relieved-trial-stl-upload-list)) with `2.00 × 2.00 mm` sprues and sacrificial backing stock:

| Carrier STL | Contained Guides (16 Total) | Cut Map & Finishing Target |
|---|---|---|
| [`M05-front-guides-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-guides-SLA-COUPON.stl) (`12.25 × 22.00 × 2.16 mm`) | **4 parts**: `USB-F1-base`, `USB-F1-lid`, `USB-F2-base`, `USB-F2-lid` | [Cut map](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/cut-map.svg) · [Fit STEP](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/fit-reference-DO-NOT-UPLOAD.step) · [`m05-usb-retainer-coupon.json`](../../delivery/YETI60-E73/06-validation/m05-usb-retainer-coupon.json). Label all 4 parts before sawing sprues; finish `0.30 mm` stock per side to **`5.65 × 2.00 × 1.86 mm` (base)** and **`5.65 × 2.00 × 1.81 mm` (lid)** (`≥0.30 mm` measured web; dry-fit on the [`M05-front-floor-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-floor-SLA-COUPON.stl) pilot first) |
| [`M05-case-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-case-guides-SLA-BLANKS.stl) (`8.00 × 41.90 × 4.55 mm`) | **5 parts**: `USB-R1`, `USB-R2`, `USB-R3`, `BAT-R1`, `BAT-R2` | [Cut map](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/cut-map.svg) · [Finishing CSV](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/finishing.csv) · [`m05-retained-guide-blanks.json`](../../delivery/YETI60-E73/06-validation/m05-retained-guide-blanks.json). Label parts `#1–#5` before sawing; remove `2.40 mm` bottom backing and `0.60 mm` per transverse side; cut the `1.39 mm` roof step over `Y = 3.65–5.10 mm` on `USB-R1..R3`; verify `≤0.05 mm` surface error and `≥0.30 mm` remaining web |
| [`M05-power-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-power-guides-SLA-BLANKS.stl) (`8.00 × 47.40 × 4.01 mm`) | **7 parts**: `PWR-R1..R5`, `PWR-F-upper`, `PWR-F-lower` | Label `#1–#7` on the same [cut map](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/cut-map.svg) & [finishing CSV](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/finishing.csv); remove `2.40 mm` backing and `0.60 mm` side stock; finish the `0.55 mm` center recess (`Y = 0.70–4.30 mm`) on `PWR-F-lower` |

*(If using a micro-SLA / CNC polymer shop capable of printing the un-enlarged individual guides for a standard non-relieved M05 bottom, extract [`M05-retainer-STLs-REVIEW.zip`](../../delivery/YETI60-E73/02-mechanical/retention/M05-retainer-STLs-REVIEW.zip) directly: [USB-R1](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-R1.stl)..[R3](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-R3.stl), [USB-F1-base](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F1-base.stl)/[lid](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F1-lid.stl), [USB-F2-base](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F2-base.stl)/[lid](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F2-lid.stl), [PWR-R1](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-R1.stl)..[R5](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-R5.stl), [PWR-F-upper](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-F-upper.stl)/[lower](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-F-lower.stl), [BAT-R1-M05](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-M05.stl)/[BAT-R2-M05](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R2-M05.stl).)*

---

## 2. Cutting the 17 Polyimide Retention Films

- **Material**: Candidate **3M 5413** adhesive-backed polyimide tape ([TDS](https://multimedia.3m.com/mws/media/136011O/3m-polyimide-film-tape-5413-tds.pdf), `0.069 mm` typical); **verify actual received total thickness `≤ 0.075 mm` including adhesive** with a micrometer.
- **Cutting & folding**: Print [`film-blanks.svg`](../../hardware/e73-hhkb-corner/mechanical/retention/film-blanks.svg) at **100% scale (no fit-to-page)** and verify its `50 mm` scale bar with calipers. Cut all **17** pieces (`3` USB rear straps, `4` USB front `2.00 × 1.40 mm` side patches, `2` battery straps, `5` power rear straps, `2` power fan-out side patches, `1` lower power fan-out strap). Never 3D-print the film `.step` reference models! Folded straps include `0.5 mm` trim allowance per end—trim flush to the guide so no tape projects into neighboring wires or PCB pads, and make sure wires can still slide axially along their grooves during `J2`/`J4` extraction.

---

## 3. Placement Coordinate Reference & Dry-Fit Order

Print orientation in the local STL files is **not** installed orientation—always match installed pose and coordinates to the case-coordinate assembly STEP files (e.g., [`USB-R1.step`](../../hardware/e73-hhkb-corner/mechanical/retention/assembly-reference/USB-R1.step), [`BAT-R1-M05.step`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-M05.step)) and diagram below:

![Retainer placement plan](../engineering/images/e73-retention.png)

1. **Case-mounted guides (7 parts)**: Position `USB-R1..R3`, `USB-F1-base`, `USB-F2-base`, and `BAT-R1`/`BAT-R2` (`X = 186, 189 mm, Y = −106.60 mm`) against the cured M05 shell (`0.10 mm` nominal bondline).
2. **PCB-mounted guides (6 parts)**: Position `PWR-R1..R5` and `PWR-F-upper` on the soldered mainboard underside, keeping vias, components, and `J3` SWD pads clear.
3. **Seat wires & trial-fit covers/films (3 covers + 17 films)**: Lay all 9 conductors in their assigned channels (`≤0.65 mm` wire OD; single groove `R = 0.50 mm`, twisted pair `R = 1.01 mm`), cap `USB-F1-lid`, `USB-F2-lid`, and `PWR-F-lower` with their side-seam film patches, and verify full unpowered `J2`/`J4` withdrawal and `25 mm` deck lift ([`m05-usb-retainer-recess.json`](../../delivery/YETI60-E73/06-validation/m05-usb-retainer-recess.json) · [`retention-study.json`](../../hardware/e73-hhkb-corner/audit/retention-study.json) · [`retention-prints.json`](../../hardware/e73-hhkb-corner/audit/retention-prints.json)) before final epoxy bonding.
