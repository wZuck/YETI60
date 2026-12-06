English | [Chinese](case-service-study.zh-CN.md)

# E73 Closed-Case Service, Cable Feed & 25 mm Deck-Lift Study

This study documents why the **M05** underside service ports (`cover-J2`, `cover-J4`), parallel-jaw extraction tools, and parking supports are required, and summarizes the continuous CAD motion proofs across all three PCB thickness endpoints (`1.44`, `1.6062`, and `1.76 mm`). Operational disassembly/closure instructions are in [Stage 5: Case Closure & Safe Disassembly](../installation/05-service-and-disassembly.md).

- **Bound CAD motion reports**: [`service-motion.json`](../../hardware/e73-hhkb-corner/audit/service-motion.json) · [`service-leads.json`](../../hardware/e73-hhkb-corner/audit/service-leads.json) · [`service-reference.json`](../../hardware/e73-hhkb-corner/audit/service-reference.json) · [`m05-lift.json`](../../hardware/e73-hhkb-corner/audit/m05-lift.json) · [`m05-usb-retainer-recess.json`](../../delivery/YETI60-E73/06-validation/m05-usb-retainer-recess.json)

![Top view of the seated and parked battery lead and USB loop](../../hardware/e73-hhkb-corner/audit/service-lead-paths.png)

---

## 1. Key Findings Driving the M05 Service Architecture

1. **Top-down tool access is blocked by the PCB**: A straight `2 × 2 mm` probe approaching `J2` or `J4` from above intersects the mainboard by `5.76–7.04 mm³`, ruling out top-side release after removing the upper shell.
2. **Power-over-USB crossover enables clean deck lift**: Routing the `J5 ↔ J1` power bridge **above** the USB cable near `X ≈ 193 mm` prevents the rising power wires from catching `USB D+` during vertical deck removal (`≥ 0.15 mm` certified interval gap across all 14 moving-vs-stationary conductor pairs through `0–25 mm` lift).
3. **Ordered release (`J2` first, `J4` second) + `0.45 mm` parking drop**:
   - Withdrawing `J2` **`4.50 mm`** along `+Y` and `J4` **`4.00 mm`** along `−X`, then lowering each unplugged housing **`0.45 mm`** onto its [parking support](../installation/parking-support.md), clears the rising deck and components by **`> 0.50 mm`**.
   - During withdrawal, the battery leads bow ahead of `BAT-R1`/`BAT-R2` (`X = 162.6 → 186/189 mm`) and the front USB loop deflects up to `2 mm`. Across all **7 modeled poses** (`seated`, `J2-halfway`, `J2-axial-end`, `J2-parked`, `J4-halfway`, `J4-axial-end`, `both-parked`), free-length variation stays `< 0.06 mm`, USB pair skew stays `< 0.005 mm`, static bend radius stays `≥ 4.0 mm`, and residual air gap stays **`≥ 0.150 mm`** (with the extended front floor relief in the M05 relieved-trial bottom).
4. **Plate & deck 25 mm vertical sweep**:
   - Tolerance-expanded steel plate outline clears the lower shell by **`0.188 mm`** minimum throughout the `25 mm` vertical lift (`service-reference.json`).
   - All 122 moving deck envelopes and 58 moving-power-wire pairs clear the 22 stationary case/pack/guide envelopes and 7 stationary conductors by **`≥ 0.150 mm`** (`0.174 mm` tightest rigid gap at `1.76 mm` PCB thickness).

---

## 2. Remaining Physical Qualification Boundary

CAD interval proofs bound rigid bodies and idealized centerline tubes; physical first-article testing ([First-Article Checklist](first-article-checklist.md)) is still required to qualify real SH contact release force, wire sliding friction through the polyimide-taped guides, tool grip repeatability, and repeated service cycles.
