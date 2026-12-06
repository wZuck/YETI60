[English](harness-study.md) | 简体中文

# E73 9 芯内部线束三维路由与间隙研究

本文档记录支撑 **CORNER-07** 九芯内部线束设计的连续三维圆管碰撞、最小弯曲半径及针脚极性校验模型（[`harness-study.json`](../../hardware/e73-hhkb-corner/audit/harness-study.json) · [`e73-corner-harness-spec.json`](../../hardware/e73-corner-harness-spec.json)）。实际压接、双绞及 M05／让位版裁线长度请按[第 3 步：外壳与线束制作](../installation/03-case-and-harness.zh-CN.md)执行。

![九芯线束三维坐标规划图](../engineering/images/e73-corner-harness.zh-CN.png)

---

## 1. 线束拓扑与连接器汇总

| 线束分组 | 主板端连接器 | 对端接口 | 逐针电气连接关系 |
|---|---|---|---|
| **USB 线束（4 芯）** | `J4`（`SM04B-SRSS-TB` → `SHR-04V-S`） | `C5`（`SHR-04V-S`） | `1→1` USB 电源、`2→2` `D−`、`3→3` `D+`、`4→4` `GND` |
| **电源桥（2 芯）** | `J5`（旋转 `180°` 的 `SM02B-SRSS-TB` → `SHR-02V-S`） | `J1`（`SHR-04V-S`） | `J5.1 → J1.1` `VBUS`、`J5.2 → J1.4` `GND`（`J1.2`／`J1.3` 空置） |
| **电池引线（3 芯）** | `J2`（`SM03B-SRSS-TB` → `SHR-03V-S`） | 保护电池包（局部 `[0, 14, 4.5] mm` 出线） | `1` `PACK+`（红）、`2` `PACK−`（黑）、`3` 独立 `10k` `NTC`（黄） |

全机 9 根导线合计插壳与压接端子净量：**`3 × SHR-04V-S`**、**`1 × SHR-02V-S`**、**`1 × SHR-03V-S`** 及 **`15 × SSH-003T-P0.2-H`** 端子（其中电池包自带 `SHR-03V-S` 与 3 枚端子）。导线统一采用**实测绝缘外径 `OD ≤ 0.65 mm`** 的 28 AWG 多股软铜线。

---

## 2. CAD 连续实体检查范围与公差边界

- **全长连续圆管实体建模**：对全部 9 根导线（及 `D−`／`D+` 双绞线对的完整外包络管）建立连续三维实体，而非离散抽样点。
- **全障碍物闭环求交**：覆盖全部 75 只主板实装器件包络（带限高约束）、28 套安装紧固件、C5 子板与 4 套螺钉、插头插合体、主板、上下壳体（后线槽扣除壳体公差后剩余壁厚约 `2.01 mm`）以及 `85 × 43 × 4.8 mm` 极限电池包体。
- **三档板厚包络验证**：同时校核 **`1.44 mm`**、**`1.6062 mm`（标称）** 与 **`1.76 mm`** 三档板厚，满足最小静态弯曲半径 **`≥ 4.0 mm`**、全局走线摆动包络 **`±0.25 mm`**（同束非双绞线相对包络 `±0.10 mm`）及扣除余量后的最小净间隙 **`≥ 0.15 mm`**（实测最紧线束间距 `0.156 mm`、对板净距 `0.165 mm`）。

---

## 3. 复现线束路由检查命令

```sh
"${KICAD_PYTHON:-python3}" scripts/export_e73_harness_map.py
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_corner_harness.py --publish
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/draw_e73_corner_harness.py
```
