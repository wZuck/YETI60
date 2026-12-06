English | [Chinese](aperture-review.zh-CN.md)

# CORNER-07 Drill, Solder Mask & Stencil Aperture Review

[`cam-apertures.json`](../../delivery/YETI60-E73/06-validation/cam-apertures.json) verifies every Excellon via hit across all **852** through-vias against the exported front/back solder-mask and solder-paste Gerbers in [`YETI60-E73-gerbers-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-gerbers-REVIEW.zip) and [`YETI60-E73-stencils-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip). Zero holes intersect nominal openings or fall below the conservative drill-shift reserve (`sqrt(2) × 0.075 + 0.130/2 + 0.0002 = 0.17127 mm`; [JLCPCB capabilities](https://jlcpcb.com/capabilities/Capabilities)).

---

## 1. Before-and-After Aperture & Ground-Via Repairs

Earlier CORNER-06 artwork ([archived report](https://github.com/wZuck/YETI60/blob/e94fe4ee2e16914f796e27543dccfbd14cb4bbc7/delivery/YETI60-E73/06-validation/cam-apertures.json)) had tight back-side via-to-opening gaps (`0.100 mm` at `U5.17`/`U6.11`, `0.130 mm` at `C42.2`, `0.143 mm` at `D2.1`, `0.175 mm` at `SW1.1`). CORNER-07 resolves all five without using filled/capped HDI vias:

- **`C42` & `SW1` openings**: Trimmed `0.10 mm` from `C42` inner mask/paste edges and `0.06 mm` from `SW1` outer `Y` edges while keeping copper pads unchanged.
- **`D2.1` ground via**: Relocated to `(315.516, 122.070) mm` (`0.30 / 0.60 mm` drill/land).
- **`U5.17` (`BQ24074`) & `U6.11` (`TPS63031`) exposed thermal pads**: Retained original thermal vias and copper lands while enlarging tenting mask islands and splitting the stencil paste windows ([TI SLUA271C §4.4](https://www.ti.com/lit/an/slua271c/slua271c.pdf)).

---

## 2. Verified CORNER-07 CAM Metrics

| Metric | Verified Value |
|---|---:|
| **Minimum via-drill gap to front mask / paste (`F.Mask` / `F.Paste`)** | **`0.328 mm`** |
| **Minimum via-drill gap to back mask / paste (`B.Mask` / `B.Paste`)** | **`0.230 mm`** |
| **Smallest conservative drill-shift residual across all 852 vias** | **`0.059 mm`** |
| **`U5.17` exposed-pad paste coverage / min stencil web / area ratio (`0.125 mm`)** | **`58.36%`** / `0.17 mm` / `1.15` |
| **`U6.11` exposed-pad paste coverage / min stencil web / area ratio (`0.125 mm`)** | **`53.97%`** / `0.78 mm` / `1.56` |
| **Order stencil cut counts (`0.12 mm`, `JP1` & `J3` omitted)** | **`43` front / `234` back** (`0` cuts `< 0.66` area ratio) |
| **Native DRC & copper parity ([`DRC-routing-open.json`](../../hardware/e73-hhkb-corner/audit/DRC-routing-open.json))** | **`0` errors, `0` opens, `4,718` copper segments** |

Both `58.36%` (`U5`) and `53.97%` (`U6`) sit squarely inside TI's `50–70%` exposed-pad solder-paste coverage window. Confirm mask registration with the PCB fabricator and inspect first-article paste transfer and X-ray/thermal performance during bring-up.
