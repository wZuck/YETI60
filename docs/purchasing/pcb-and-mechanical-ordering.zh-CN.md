[English](pcb-and-mechanical-ordering.md) | 简体中文

# E73 PCB、钢网、CNC 与 3D 打印下单指南

本文档汇总 **E73 CORNER-07** 主板 PCB、正反双面 SMT 钢网、CNC 金属件以及 SLA 3D 打印外壳／理线件毛坯的工厂下单参数。到货后的嵌件修孔、理线件精修与组装流程见[第 3 步：外壳与线束制作](../installation/03-case-and-harness.zh-CN.md)。

> [!IMPORTANT]
> **工程审查提示**：正式投产前请务必核对板厂 CAM 工程预览、叠层确认单、阻焊对位精度以及局部定位板／SLA 树脂试片尺寸。电子元器件与紧固件采购详见[购买总览](README.zh-CN.md)。

---

## 1. 主板 PCB 下单参数（嘉立创普通四层）

上传 [`01-pcb/YETI60-E73-gerbers-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-gerbers-REVIEW.zip)（源自原生 [`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb)）。若下单系统识别为双面板或擅自改动板框槽孔，请立即中止并退回核查。

| 下单选项 | 参数选择与工艺要求 |
|---|---|
| **主板数量** | 每把键盘装机 `1` 块；下单数量按板厂起订量（如 5 片） |
| **子板数量** | **新制 `0` 块** —— 直接复用已制作好的 UDB C5 JSH 子板 |
| **基材／层数** | FR-4 ／ **4 层铜箔**（`F.Cu`、`In1.Cu`、`In2.Cu`、`B.Cu` 全部上传） |
| **板框包围尺寸** | **`285.0 × 94.6 mm`**（按 `Edge.Cuts`、槽孔与安装孔 1:1 加工，严禁缩放） |
| **板材厚度** | **标称 `1.6 mm`**（装配公差已覆盖 `1.44–1.76 mm`） |
| **指定叠层** | **`JLC04161H-7628`**（外层 `1 oz / 35 µm`，内层 `0.5 oz / 15.2 µm`；核对 [`01-pcb/process-spec.json`](../../delivery/YETI60-E73/01-pcb/process-spec.json)） |
| **表面处理** | **沉金（ENIG）**（保证静电容感应焊盘与细间距 QFN／WSON 焊盘平整） |
| **过孔工艺** | **仅普通机械贯通过孔**，**双面过孔盖油（Tenting）**（最小孔径 `0.30 mm`／焊环 `0.50 mm`；**不选**盲埋孔、激光孔、树脂塞孔或电镀盖帽） |
| **阻焊与丝印** | 保留文件内全部阻焊桥岛（`U5`、`U6`、`C42`、`SW1`）及位号／极性丝印 |
| **裸板电测** | 要求板厂结合包内 [`EC60-nRF52840.d356`](../../delivery/YETI60-E73/01-pcb/gerbers/EC60-nRF52840.d356) IPC-D-356A 网表核对 CAM 网络并完成飞针开短路全测 |
| **随单钢网／SMT** | PCB 表单内的随单钢网与贴片选项均保持**关闭**（钢网按下方第 2 节独立下单；`placements.csv` 仅列出 75 只实装件坐标供参考） |

**CAM 光绘校验摘要**（[`cam-ordinary.json`](../../delivery/YETI60-E73/06-validation/cam-ordinary.json) · [`aperture-review.zh-CN.md`](../development/aperture-review.zh-CN.md)）：
- 闭合 `285.0 × 94.6 mm` 板框（40 段直线／圆弧）、**852** 个贯通过孔、**4,718** 段铜箔走线与圆弧、**584** 个贴片／过孔焊盘、1 个金属化圆孔、2 个 `2.20 × 5.00 mm` 金属化槽孔、30 个非金属化孔及 **1,457** 条 IPC-D-356A 网表记录均与原生 KiCad PCB 一一对应。
- 全板过孔钻孔至阻焊／锡膏开口的最小名义间距为 **`0.230 mm`**（保守钻偏裕量 `≥0.0587 mm`）。请要求工厂 CAM 工程师确认阻焊对位精度及 `U5`／`U6` 散热盘阻焊桥。参考：[嘉立创工艺能力](https://jlcpcb.com/capabilities/pcb-capabilities/) · [阻抗叠层](https://jlcpcb.com/impedance) · [Gerber 规范](https://jlcpcb.com/blog/prepare-perfect-gerber-files)。

---

## 2. 双面 SMT 钢网独立下单参数

将 [`01-pcb/YETI60-E73-stencils-REVIEW.zip`](../../delivery/YETI60-E73/01-pcb/YETI60-E73-stencils-REVIEW.zip) 作为独立的 **SMT 激光钢网**订单上传（[嘉立创钢网指南](https://jlcpcb.com/help/article/how-to-order-a-stencil)）。压缩包内含正面 `F_Paste.gtp`（仅 `U1`）、背面 `B_Paste.gbp`（背面 74 只实装件，已剔除 `JP1` 与 `J3` 开口）以及对齐用 `Edge_Cuts.gm1`。

| 钢网选项 | 参数选择 |
|---|---|
| **钢网类型与正反面** | 无框 304 激光切割不锈钢网；选 **Top + Bottom 分开两张**（正面 1 张＋背面 1 张） |
| **钢网外形尺寸** | 标准 **`380 × 280 mm`**（关闭自定义尺寸；确认有效图形区 `≥285.0 × 94.6 mm`，嘉立创该规格有效区为 `290 × 190 mm`） |
| **钢片厚度** | 客户指定：**正反两张均选 `0.12 mm`** |
| **基准点与抛光** | 无光学点（No fiducials）、标准工艺、不加纳米涂层 |
| **排版方向** | 每张单拼，主板长边平行于钢片长边，切割前核对工程预览图 |

将以下文字直接复制到钢网下单备注栏：

> `YETI60 E73 CORNER-07. Cut the supplied F_Paste and B_Paste layers 1:1 and preserve all aperture shapes and split thermal-pad windows. Use Edge.Cuts for alignment only. Keep JP1 and J3 uncut. Please send a cutting preview identifying Top and Bottom before laser cutting.`

**开口面积比核验**（`面积比 = 开口面积 ÷ (孔壁周长 × 钢片厚度)`，TI 工程下限 `0.66`；[`cam-apertures.json`](../../delivery/YETI60-E73/06-validation/cam-apertures.json) · [TI SLUA271C §4.3](https://www.ti.com/lit/an/slua271c/slua271c.pdf)）：
- **正面（`F.Paste`，仅 `U1`）**：**43** 个开口，`0.12 mm` 下最小面积比 **`2.000`**（低于 `0.66` 的开口数为 `0`）。
- **背面（`B.Paste`，最严处位于 `U5`）**：**234** 个开口，`0.12 mm` 下最小面积比 **`0.742`**（低于 `0.66` 的开口数为 `0`；若误选 `0.15 mm` 则有 `16` 处低于 `0.66`，请务必指定 **`0.12 mm`**！）。

---

## 3. CNC 不锈钢定位板与黄铜支柱

全部金属件按毫米、`100%` 比例加工。建议先切小试片与到货的 `K01–K06` 轴座／卫星轴完成实配确认，再加工整块定位板。

| 零件（装机净量） | 加工文件 | 材质与公差加工要求 |
|---|---|---|
| **定位板配合试片 (1)** | [`02-mechanical/plate-fit-coupon.dxf`](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.dxf) | `120 × 64 mm`，**304 不锈钢**，成品厚度 **`1.55–1.60 mm`**，内角半径 `≤0.30 mm`，去毛刺。[试片检验步骤](../installation/04-switches-and-plate.zh-CN.md#1-不锈钢配合试片首件检验) |
| **整块开关定位板 (1)** | [`02-mechanical/steel-plate.dxf`](../../delivery/YETI60-E73/02-mechanical/steel-plate.dxf) | **304 不锈钢**，CAD `1.60 mm`／成品 **`1.55–1.60 mm`**，60 个轴孔、3 组钢板卫星轴孔及 **28 处 `M2 × 0.4` 攻牙孔**（`H26` 不开孔）。切勿当作 PCB 或树脂件制作 |
| **黄铜转接支柱 (28)** | [`02-mechanical/standoff.step`](../../delivery/YETI60-E73/02-mechanical/standoff.step) · [`assembly-spec.json`](../../delivery/YETI60-E73/02-mechanical/assembly-spec.json) | 车削黄铜（`YETI60-STANDOFF-46`）：外径 `Ø3.5 mm`，肩长 **`4.50 ±0.03 mm`**，上端 `M2 × 0.4` 外牙长 `1.0 mm`，下端 `M1.6 × 0.35` 内盲孔牙深 `3.2 mm` |

---

## M05 让位版 STL 上传清单

> [!TIP]
> **推荐首件基线**：请直接采用下方成套的 **M05 让位试装版**底壳、加大前部理线件与让位线长表进行首件打印与试装（标准非让位 M05 文件仅保留在仓库中供精密加工渠道参考）。

进行 M05 让位试装时，将下方必选 STL 逐个作为独立条目上传，材质选**韧性工程 SLA 树脂**，单位 **`mm`、比例 `100%`**（切勿自行缩放或叠加任意缩水率；配合台阶、检修盖沉槽、线槽与嵌件孔禁止落支撑，打印后须完全后固化）。首件请先打印前部理线件连体架与独立地板试片验证配合，再打印完整底壳。让位底壳、加大前理线件与让位线长表须成套使用（[标准 M05 与让位试装说明](../installation/03-case-and-harness.zh-CN.md)）。

| 类别 | 直接上传 STL 文件 | 每文件数量 | 单位／比例 | 产出零件与用途 |
|---|---|---:|---|---|
| 外壳模型（1 / 4） | [`02-mechanical/top.stl`](../../delivery/YETI60-E73/02-mechanical/top.stl) | 1 | `mm` / 100% | 派生 FELK60 HHKB 上壳 |
| 外壳模型（2 / 4） | [`02-mechanical/service-case-m05/relieved-trial/bottom-m05-relieved-REVIEW.stl`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/relieved-trial/bottom-m05-relieved-REVIEW.stl) | 1 | `mm` / 100% | M05 让位试装底壳 |
| 外壳模型（3 / 4） | [`02-mechanical/service-case-m05/cover-J2-REVIEW.stl`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/cover-J2-REVIEW.stl) | 1 | `mm` / 100% | 可拆 `J2` 电池检修盖 |
| 外壳模型（4 / 4） | [`02-mechanical/service-case-m05/cover-J4-REVIEW.stl`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/cover-J4-REVIEW.stl) | 1 | `mm` / 100% | 可拆 `J4` USB 检修盖 |
| 理线件连体架（1 / 3） | [`02-mechanical/front-retainer-coupon/M05-front-guides-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-guides-SLA-COUPON.stl) | 1 | `mm` / 100% | 连体毛坯，修出 **4** 件前部加大 USB 理线件 |
| 理线件连体架（2 / 3） | [`02-mechanical/retained-guide-blanks/M05-case-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-case-guides-SLA-BLANKS.stl) | 1 | `mm` / 100% | 连体毛坯，修出 **5** 件底壳理线件（`3 USB-R + 2 BAT-R`） |
| 理线件连体架（3 / 3） | [`02-mechanical/retained-guide-blanks/M05-power-guides-SLA-BLANKS.stl`](../../delivery/YETI60-E73/02-mechanical/retained-guide-blanks/M05-power-guides-SLA-BLANKS.stl) | 1 | `mm` / 100% | 连体毛坯，修出 **7** 件主板电源桥理线件 |
| 独立地板首件试片 | [`02-mechanical/front-retainer-coupon/M05-front-floor-SLA-COUPON.stl`](../../delivery/YETI60-E73/02-mechanical/front-retainer-coupon/M05-front-floor-SLA-COUPON.stl) | 1（首件） | `mm` / 100% | 局部底壳凹槽试片，用于前理线件就位预检 |

- **配套让位试装 9 芯自由线长表**：[`02-mechanical/service-case-m05/relieved-trial/wire-lengths-relieved.zh-CN.csv`](../../delivery/YETI60-E73/02-mechanical/service-case-m05/relieved-trial/wire-lengths-relieved.zh-CN.csv)
- **连体毛坯切分与胶膜裁切图纸**：[16 件理线件与 17 片胶膜精修指南](../installation/retainers.zh-CN.md)

---

## 建议一并打印的试装与拆修工装

为安全完成无电干试装及底部插头拔插停放，建议用绝缘韧性树脂按 `mm`、`100%` 比例打印以下工装：

- **惰性电池包量规 (`85.00 × 43.00 × 4.80 mm`)**：[STEP](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.step) ／ [STL (`02-mechanical/service-case-m05/pack-gauge/`)](../../delivery/YETI60-E73/02-mechanical/service-case-m05/pack-gauge/M05-inert-pack-gauge.stl) —— [量规用法](../installation/03-case-and-harness.zh-CN.md#2-惰性电池配合量规试装)
- **M05 平行夹爪拔插工具（共做 2 把，需打印 4 件夹柄＋切割 4 片 `0.60 mm` 不锈钢夹片）**：[平行夹爪制作指南](../installation/service-tool.zh-CN.md)
- **M05 插头停放支架（`J2` 与 `J4` 支座及托架共 4 件）**：[停放支架制作指南](../installation/parking-support.zh-CN.md)
