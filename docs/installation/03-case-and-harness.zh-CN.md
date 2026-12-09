[English](03-case-and-harness.md) | 简体中文

# 第 3 步：M05 外壳验收、冷粘嵌件与 9 芯线束制作

本文档指导你对完全后固化的 **M05** SLA 外壳零件进行尺寸首检、精修盲孔并冷粘黄铜嵌件、压接双绞配套 **9 芯 SH 线束**，并在装入带电主板前使用惰性电池量规完成无电干试装。

- **SLA 打印文件与下单参数**：[PCB、钢网与 3D 打印下单指南](../purchasing/pcb-and-mechanical-ordering.zh-CN.md#m05-让位版-stl-上传清单)
- **理线件连体毛坯精修与胶膜裁切**：[16 件刚性理线件与 17 片胶膜详解](retainers.zh-CN.md)

![拆下 J2 与 J4 检修盖后的 M05 底壳视图](../../hardware/e73-hhkb-corner/audit/m05-access-exploded.png)

---

## 1. 树脂壳体到货首检、盲孔精修与冷粘黄铜嵌件

普通 SLA 公差（`100 mm` 内 `±0.20 mm`、超 `100 mm` `±0.30%`、孔径 `±0.30 mm`；[JLC3DP §10](https://jlc3dp.com/help/article/3d-printing-design-guideline)）宽于本项目功能基准面要求的 **`±0.15 mm`**（[`m05-print-fit.json`](../../delivery/YETI60-E73/06-validation/m05-print-fit.json)）。粘接嵌件前，请先逐项核验全部四件后固化壳体（上壳、`bottom-m05` 或让位底壳、`cover-J2`、`cover-J4`）：

| 检查部位 | 到货核验与底孔精修目标 | 对应安装的紧固件 |
|---|---|---|
| **上下壳止口配合与 4 处 M3 合壳孔** | 标称孔距 `300 × 90 mm`，底壳通孔 `Ø3.40 mm`；徒手合壳核对两条对角线后，将上壳 4 处盲孔带限深精修至 **`Ø4.85 ±0.05 mm × 深 3.50 mm`** | 冷粘 `4 × M3×0.5` 滚花黄铜嵌件（`OD 4.6 × 3.0 mm`）；合壳用 `4 × M3×5` 螺钉＋`0.30 mm` 平垫（`OD 5.5–5.8 mm`） |
| **可选：M3 底壳通孔干涉扩孔精修** | 仅当上下壳止口徒手贴合良好、但 `M3×5` 螺钉穿过底壳通孔（原孔 `≤Ø3.70 mm`）别劲时：在空底壳上以原导孔定心同轴扩孔至通孔 **`Ø3.90 ±0.05 mm`**、沉头孔 **`Ø6.80 ±0.05 mm`**（保持 `Z = 2.59 mm` 座面深度不变） | 扩孔后外侧最小剩余树脂壁厚仍 `≥0.50 mm`，座面厚 `2.15 mm` |
| **C5 子板安装座与 USB-C 插口** | 核对 `14 × 12.5 mm` 孔距，断电试插外部 USB-C 数据线确认插到底不刮擦壳体；将 4 处盲孔精修至 **`Ø3.35 ±0.05 mm × 深 2.90 mm`** | 冷粘 `4 × M2×0.4` 黄铜嵌件（`OD 3.2 × 2.5 mm`）；用 `4 × M2×4` 螺钉＋`0.30 mm` 绝缘垫片固定 C5 |
| **`J2` 与 `J4` 两块底部检修盖** | 孔距分别为 `25.35 mm`（`J2`）与 `17.00 mm`（`J4`），四周间隙 `0.35 mm`/侧；以局部承靠台面为基准将 4 处盲孔精修至 **`Ø3.35 ±0.05 mm × 深 2.90 mm`** | 冷粘 `4 × M2×0.4` 黄铜嵌件（`OD 3.2 × 2.5 mm`），嵌件外端面低于承靠面 **`0.30 mm`**；配 `4` 颗低头 `M2×4` 螺钉（`头径 ≤ 3.90, 头高 ≤ 1.50 mm`）。右后 SKUF 脚垫须完整贴在 `J4` 盖凹槽内且不遮挡两颗螺钉头 |

> [!CAUTION]
> **严禁向热固性 SLA 树脂热压嵌件！** 必须在未装入任何电子件的空壳上使用双组分结构环氧胶冷粘嵌件，严防溢胶进入内螺纹或走线槽，并等待完全固化后再进行后续试装。

---

## 2. 惰性电池配合量规试装

在放入真实锂电池前，先用绝缘树脂打印的惰性量规验证电池仓与出线余量（[STL](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.stl) · [STEP](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.step) · [`m05-pack-gauge.json`](../../delivery/YETI60-E73/06-validation/m05-pack-gauge.json)）：

1. 在量规表面醒目标注 **`仅限机械试装（MECHANICAL TEST ONLY）`**，用卡尺实测长宽高达到 **`85.00 × 43.00 × 4.80 mm`** 满尺寸上限（偏小打印件无法验证极限电池包配合）。
2. 用 `1 × SHR-03V-S`＋`3 × SSH-003T-P0.2-H`＋`3` 根 28 AWG 细线（`OD ≤ 0.65 mm`）按第 3 节自由线长压制一条专用假引线，将线尾粘固在量规顶面三道线槽内（局部 `X = 0, Z = 4.50 mm`，`1 / 2 / 3` 脚分别对应 `Y = 16 / 14 / 12 mm`）。
3. 线槽面朝上、出线端朝壳体 `−X`，在 `Z = −9.60 mm` 槽底三处支撑位垫入标称 **`0.20 mm`** 绝缘垫片，使量规下表面落在壳体 **`(228.5, −149.0, −9.40) mm`** 基准位。

---

## 3. 压接与双绞配套 9 芯内部线束

选用**实测绝缘外径 `OD ≤ 0.65 mm`** 的 28 AWG 多股软铜线（推荐 `CnC Tech 10064-28-1-0500-0XX-1-TS`，`OD 0.60 ±0.05 mm`；[`m05-wire-spec.json`](../../hardware/e73-hhkb-corner/audit/m05-wire-spec.json)）。

> [!IMPORTANT]
> **自由长度 ≠ 裁线总长**：CSV 表中数值均为胶壳尾面至胶壳尾面（或电池出线面）之间的**外露绝缘皮自由长度**。裁线前请先在样线上实测两端端子压入胶壳的吃线余量并**叠加到自由长度上**！请严格按所打印的底壳版本选用对应表格：
> - **M05 让位试装底壳＋加大前理线件（推荐首件基线）**：[`wire-lengths-relieved.zh-CN.csv`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/relieved-trial/wire-lengths-relieved.zh-CN.csv)
> - **标准 M05 底壳＋标准理线件（仅精密渠道参考）**：[`wire-lengths-m05.zh-CN.csv`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/wire-lengths-m05.zh-CN.csv)

![M05 内部线束路径与双绞工位图](../../hardware/e73-hhkb-corner/audit/m05-harness-plan.zh-CN.png)

| 线束分组 | 两端连接器与胶壳 | 脚位线序对照 | 走向与双绞要求 |
|---|---|---|---|
| **USB 线束（4 芯）** | `J4`（`SHR-04V-S`）↔ `C5`（`SHR-04V-S`），`8` 枚端子 | `1→1` VBUS（红）、`2→2` `D−`（白）、`3→3` `D+`（绿）、`4→4` GND（黑） | 白／绿数据对从 `J4` 向 `C5` 依次在 **T1**（`82.190 mm`，`3.060` 圈）、**T2**（`37.826 mm`，`0.613` 圈）、**T3**（`22.500 mm`，`0.327` 圈）完成双绞（[就位参考 STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/seated-wires-REFERENCE.step)） |
| **电源桥（2 芯）** | `J5`（`SHR-02V-S`）↔ `J1`（`SHR-04V-S`），`4` 枚端子 | `J5.1 → J1.1` VBUS（红）、`J5.2 → J1.4` GND（黑）；**`J1.2`／`J1.3` 空置** | 在 `X ≈ 193 mm` 交叉处从 USB 线束**上方**跨过 |
| **电池引线（3 芯）** | `J2`（`SHR-03V-S`）↔ 电池包／量规，`3` 枚端子 | `1` `PACK+`（红）、`2` `PACK−`（黑）、`3` `NTC`（黄） | 自由长度 `113.512 / 110.309 / 107.229 mm`；松弛弓形位于 `BAT-R1`／`BAT-R2`（`X = 186, 189 mm, Y = −106.60 mm`）前方 |

---

## 4. 通电前的理线件、检修盖与整套干试装

1. 按[理线件与胶膜详解](retainers.zh-CN.md)切分精修全部 **16 件刚性理线件**（`3` 件 `USB-R`、`4` 件 `USB-F` 底座／上盖、`7` 件 `PWR-*` 以及 `2` 件 M05 电池理线件 [BAT-R1-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-M05.step)／[BAT-R2-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R2-M05.step)），并用实测厚度 `≤0.075 mm` 的 `3M 5413` 胶带净裁 **17 片保持胶膜**（含折叠参考 [BAT-R1-film-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-film-M05.step)／[BAT-R2-film-M05.step](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R2-film-M05.step)）。
2. 在**不通电**状态下，将 **7 件底壳底座／理线件**（`USB-R1..R3`、`USB-F1/F2-base`、`BAT-R1/R2`）与 **6 件主板背面底座／理线件**（`PWR-R1..R5`、`PWR-F-upper`）临时定位，装入 C5 子板、惰性电池量规及 9 芯线束，扣合 **3 件配套盖板**（`USB-F1/F2-lid`、`PWR-F-lower`，合计 **16** 件刚性理线件），并用万用表复测每根针脚导通与极性。
3. 拆下 `J2`、`J4` 两块检修盖，按[第 5 步：底部检修与拆机](05-service-and-disassembly.zh-CN.md)完整演练一次夹爪拔插、支架停放与 25 mm 垂直抬升无干涉后，方可正式粘固理线件。
