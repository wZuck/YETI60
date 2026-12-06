[English](retainers.md) | 简体中文

# E73 线束理线件：连体毛坯精修与 17 片胶膜安装详解

**E73 CORNER-07 / M05** 内部线束共使用 **16 件刚性树脂理线件**与 **17 片裁切折叠聚酰亚胺保持胶膜**（合计 `33` 件），将 9 根 28 AWG 导线约束在安全通道内，避免与背面器件、紧固件或抬升运动干涉。

- **33 件完整编号与文件总表**：[`delivery/YETI60-E73/02-mechanical/retention/parts.zh-CN.csv`](../../delivery/YETI60-E73/02-mechanical/retention/parts.zh-CN.csv)
- **16 件单件 STL 压缩包（参考）**：[`M05-retainer-STLs-REVIEW.zip`](../../delivery/YETI60-E73/02-mechanical/retention/M05-retainer-STLs-REVIEW.zip)
- **1:1 胶膜裁切模板（带 50 mm 比例尺）**：[`film-blanks.zh-CN.svg`](../../hardware/e73-hhkb-corner/mechanical/retention/film-blanks.zh-CN.svg)

![M05 内部线束路径图](../../hardware/e73-hhkb-corner/audit/m05-harness-plan.zh-CN.png)

---

## 1. 为什么采用连体 SLA 毛坯架及如何切分精修

单个微型理线件小于嘉立创普通 SLA 单件起印尺寸下限（`5×5×5 mm` 或 `10×2×2 mm`；[`m05-retainer-process.json`](../../delivery/YETI60-E73/06-validation/m05-retainer-process.json)）。在 **M05 让位试装方案**中，全部 16 件理线件合并为 **3 个带 `2.00 × 2.00 mm` 连杆与工艺背板的可打印连体毛坯架**（[下单上传链接](../purchasing/pcb-and-mechanical-ordering.zh-CN.md#m05-让位版-stl-上传清单)）：

| 连体毛坯 STL | 包含零件（共 16 件） | 切分图纸与精修尺寸目标 |
|---|---|---|
| [`M05-front-guides-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-guides-SLA-COUPON.stl)（`12.25 × 22.00 × 2.16 mm`） | **4 件**：`USB-F1-base`、`USB-F1-lid`、`USB-F2-base`、`USB-F2-lid` | [切分图](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/cut-map.svg) · [配合参考 STEP](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/fit-reference-DO-NOT-UPLOAD.step) · [`m05-usb-retainer-coupon.json`](../../delivery/YETI60-E73/06-validation/m05-usb-retainer-coupon.json)。锯断连杆前先编号标记；修去每侧 `0.30 mm` 加工余量至底座 **`5.65 × 2.00 × 1.86 mm`**、上盖 **`5.65 × 2.00 × 1.81 mm`**（实测剩余薄壁 `≥0.30 mm`；先在 [`M05-front-floor-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-floor-SLA-COUPON.stl) 地板试片上预检） |
| [`M05-case-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-case-guides-SLA-BLANKS.stl)（`8.00 × 41.90 × 4.55 mm`） | **5 件**：`USB-R1`、`USB-R2`、`USB-R3`、`BAT-R1`、`BAT-R2` | [切分图](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/cut-map.svg) · [精修尺寸表](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/finishing.zh-CN.csv) · [`m05-retained-guide-blanks.json`](../../delivery/YETI60-E73/06-validation/m05-retained-guide-blanks.json)。先标 `#1–#5` 再切连杆；修去底部 `2.40 mm` 工艺背板与两侧各 `0.60 mm` 余量；在 `USB-R1..R3` 的 `Y = 3.65–5.10 mm` 段修出 `1.39 mm` 台阶，确认型面误差 `≤0.05 mm`、剩余壁厚 `≥0.30 mm` |
| [`M05-power-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-power-guides-SLA-BLANKS.stl)（`8.00 × 47.40 × 4.01 mm`） | **7 件**：`PWR-R1..R5`、`PWR-F-upper`、`PWR-F-lower` | 对照同一份[切分图](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/cut-map.svg)与[精修尺寸表](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/finishing.zh-CN.csv)标记 `#1–#7`；修去 `2.40 mm` 背板与两侧各 `0.60 mm` 余量，并在 `PWR-F-lower` 中段 `Y = 0.70–4.30 mm` 修出 `0.55 mm` 凹槽（保留两端凸肩） |

*(若使用可加工微小单件的精密树脂／CNC 渠道制作标准非让位 M05 理线件，可直接解压 [`M05-retainer-STLs-REVIEW.zip`](../../delivery/YETI60-E73/02-mechanical/retention/M05-retainer-STLs-REVIEW.zip)：[USB-R1](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-R1.stl)..[R3](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-R3.stl)、[USB-F1-base](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F1-base.stl)／[lid](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F1-lid.stl)、[USB-F2-base](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F2-base.stl)／[lid](../../hardware/e73-hhkb-corner/mechanical/retention/print/USB-F2-lid.stl)、[PWR-R1](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-R1.stl)..[R5](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-R5.stl)、[PWR-F-upper](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-F-upper.stl)／[lower](../../hardware/e73-hhkb-corner/mechanical/retention/print/PWR-F-lower.stl)、[BAT-R1-M05](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-M05.stl)／[BAT-R2-M05](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R2-M05.stl)。)*

---

## 2. 17 片聚酰亚胺保持胶膜选材与裁切

- **胶膜材料**：候选 **3M 5413** 带胶聚酰亚胺薄膜胶带（[技术手册](https://multimedia.3m.com/mws/media/136011O/3m-polyimide-film-tape-5413-tds.pdf)，典型厚 `0.069 mm`）；到货必须用千分尺实测**含胶总厚 `≤ 0.075 mm`**。
- **裁切与贴合**：按 **100% 原始比例（关闭页面缩放）**打印 [`film-blanks.zh-CN.svg`](../../hardware/e73-hhkb-corner/mechanical/retention/film-blanks.zh-CN.svg)，先用卡尺复核图上 `50 mm` 比例尺无误后裁出全部 **17** 片（`3` 片 USB 后跨带、`4` 片 USB 前侧面 `2.00 × 1.40 mm` 拼缝贴、`2` 片电池跨带、`5` 片电源后跨带、`2` 片电源分线侧贴、`1` 片电源分线下跨带）。严禁把胶膜参考 `.step` 当成 3D 打印件！折叠跨带两端各留有 `0.5 mm` 修边余量，贴合后修齐，不得伸出碰到相邻导线或焊盘，且须确保导线在槽内仍能顺畅轴向滑动以配合 `J2`／`J4` 拔插。

---

## 3. 安装坐标基准与干试装顺序

打印用局部 STL 姿态并非实际安装姿态——请务必对照带整机坐标的装配参考 STEP（如 [`USB-R1.step`](../../hardware/e73-hhkb-corner/mechanical/retention/assembly-reference/USB-R1.step)、[`BAT-R1-M05.step`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/harness/BAT-R1-M05.step)）与下图定位：

![理线件安装位置平面图](../engineering/images/e73-retention.zh-CN.png)

1. **底壳理线件（7 件）**：将 `USB-R1..R3`、`USB-F1-base`、`USB-F2-base` 及 `BAT-R1`／`BAT-R2`（中心 `X = 186, 189 mm, Y = −106.60 mm`）临时定位到后固化 M05 底壳（标称胶缝 `0.10 mm`）。
2. **主板背面理线件（6 件）**：在已焊好的无电主板背面临时定位 `PWR-R1..R5` 与 `PWR-F-upper`，避开器件、过孔与 `J3` 触点。
3. **嵌入导线并试贴上盖与胶膜（3 件盖板＋17 片胶膜）**：将 9 根导线（`OD ≤ 0.65 mm`；单线槽 `R = 0.50 mm`、双绞槽 `R = 1.01 mm`）对号嵌入槽内，合上 `USB-F1-lid`、`USB-F2-lid` 与 `PWR-F-lower` 并贴好侧边胶膜，完整验证无电 `J2`／`J4` 拔出停放与 `25 mm` 垂直提板无干涉后（[`m05-usb-retainer-recess.json`](../../delivery/YETI60-E73/06-validation/m05-usb-retainer-recess.json) · [`retention-study.json`](../../hardware/e73-hhkb-corner/audit/retention-study.json) · [`retention-prints.json`](../../hardware/e73-hhkb-corner/audit/retention-prints.json)），再实施正式环氧点胶固化。
