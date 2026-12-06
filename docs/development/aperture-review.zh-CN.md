[English](aperture-review.md) | 简体中文

# CORNER-07 钻孔、阻焊与双面钢网开口审查

[`cam-apertures.json`](../../delivery/YETI60-E73/06-validation/cam-apertures.json) 将 [`YETI60-E73-gerbers-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-gerbers-REVIEW.zip) 与 [`YETI60-E73-stencils-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip) 中全部 **852** 个 Excellon 贯通过孔逐层与正反阻焊、锡膏光绘比对：零孔侵入名义开口，且全部满足保守钻偏预算（`sqrt(2) × 0.075 + 0.130/2 + 0.0002 = 0.17127 mm`；[嘉立创制造能力](https://jlcpcb.com/capabilities/Capabilities)）。

---

## 1. 开口与接地过孔优化措施

早期 CORNER-06 光绘（[历史归档](https://github.com/wZuck/YETI60/blob/e94fe4ee2e16914f796e27543dccfbd14cb4bbc7/delivery/YETI60-E73/06-validation/cam-apertures.json)）在背面 `U5.17`／`U6.11`（`0.100 mm`）、`C42.2`（`0.130 mm`）、`D2.1`（`0.143 mm`）及 `SW1.1`（`0.175 mm`）处过孔距开窗偏近。CORNER-07 在不依赖树脂塞孔电镀盖帽（HDI）的前提下完成全部优化：

- **`C42` 与 `SW1` 开口微调**：保持铜焊盘不变，将 `C42` 内侧阻焊／锡膏边内收 `0.10 mm`，将 `SW1` 外侧 `Y` 向开口边内收 `0.06 mm`。
- **`D2.1` 接地过孔迁移**：迁至 `(315.516, 122.070) mm`（`0.30 mm` 钻孔／`0.60 mm` 焊环）。
- **`U5.17` (`BQ24074`) 与 `U6.11` (`TPS63031`) 底部散热焊盘**：保留原散热过孔与铜皮，扩大过孔盖油阻焊岛并改为分窗式钢网开口（[TI SLUA271C §4.4](https://www.ti.com/lit/an/slua271c/slua271c.pdf)）。

---

## 2. CORNER-07 光绘实测指标汇总

| 校验指标 | 实测结果 |
|---|---:|
| **过孔钻孔至正面阻焊／锡膏最小间距 (`F.Mask` / `F.Paste`)** | **`0.328 mm`** |
| **过孔钻孔至背面阻焊／锡膏最小间距 (`B.Mask` / `B.Paste`)** | **`0.230 mm`** |
| **全板 852 孔扣除保守钻偏公差后的最小净余量** | **`0.059 mm`** |
| **`U5.17` 散热盘锡膏覆盖率 ／ 最小钢网桥宽 ／ 面积比 (`0.125 mm`)** | **`58.36%`** ／ `0.17 mm` ／ `1.15` |
| **`U6.11` 散热盘锡膏覆盖率 ／ 最小钢网桥宽 ／ 面积比 (`0.125 mm`)** | **`53.97%`** ／ `0.78 mm` ／ `1.56` |
| **下单双面钢网开口数（`0.12 mm`，已剔除 `JP1` 与 `J3`）** | **正面 `43` 孔 ／ 背面 `234` 孔**（面积比 `< 0.66` 数量为 `0`） |
| **原生 DRC 与铜皮一致性（[`DRC-routing-open.json`](../../hardware/e73-hhkb-corner/audit/DRC-routing-open.json)）** | **`0` 错误、`0` 未连接、全板 `4,718` 段走线** |

`U5`（`58.36%`）与 `U6`（`53.97%`）均处于 TI 推荐的 `50–70%` 散热焊盘锡膏覆盖区间。下单时请与板厂确认阻焊对位精度，并在首件回流焊后检查锡膏转移及充电温升。
