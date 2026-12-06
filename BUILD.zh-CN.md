[English](BUILD.md) | 简体中文

# YETI60 E73 (CORNER-07) —— 总目录与分角色索引

**当前选定 E73 方案**：**CORNER-07**（`Ebyte E73-2G4M08S1C` 正面贴装于标准 HHKB 未用的右下角，普通四层 `1.6 mm` FR-4 主板，带 `J2`／`J4` 检修盖的 **M05** 底壳，9 芯 SH 线束，直接复用现有 **UDB C5 JSH** USB-C 子板）。

> [!IMPORTANT]
> **工程审查状态说明**：原生 KiCad 布线／DRC、CAM 光绘／双面钢网回读、三维线束／理线件公差与配套 ZMK／SAADC 固件均已通过自动化校验。工厂 CAM／DFM 审核、定制电池包供方签图、树脂／胶膜／定位板样件配合及首件电气／射频／温升实测仍未关闭（未完成项关闭前，`python3 scripts/check_e73_delivery.py --require-release` 按设计继续返回非零状态）。

全部 E73 文档已清晰拆分为**购买与制造**、**安装与组装**、**开发与验证**三大板块。如需单目录离线包及网页版手册，请打开 [`delivery/YETI60-E73/index.zh-CN.html`](delivery/YETI60-E73/index.zh-CN.html)（[Markdown 入口](delivery/YETI60-E73/START-HERE.zh-CN.md)）。Raytac 方案请查阅其独立入口 [`variants/raytac/BUILD.zh-CN.md`](variants/raytac/BUILD.zh-CN.md)。

---

## 1. 购买与制造指南（Purchasing & Manufacturing）

用于清点现有库存、采购电子元件与结构件，并向工厂提交 PCB、钢网、CNC、SLA 3D 打印及定制电池包订单。

| 文档 | 核心内容 |
|---|---|
| **[购买与制造总览](docs/purchasing/README.zh-CN.md)** | 单把键盘全套物料分类总表、成品总成与散件防重买规则、建议下单先后顺序 |
| **[电子 BOM、结构件与库存抵扣](docs/purchasing/bom-and-inventory.zh-CN.md)** | 主板 75 件完整清单（库存抵扣 8 件／净补购 67 件）、[主板补购 CSV](hardware/e73-hhkb-corner/mainboard-purchase.zh-CN.csv)、可选 C5 裸板 7 件清单、M01–M21 结构紧固件、耗材与共用工具 |
| **[PCB、钢网、CNC 与 3D 打印下单指南](docs/purchasing/pcb-and-mechanical-ordering.zh-CN.md)** | 嘉立创普通四层板参数、0.12 mm 正反双钢网参数、304 不锈钢定位板与黄铜支柱加工要求、M05 让位试装版 STL 上传清单 |
| **[单节保护电池包询价规格](docs/purchasing/battery-pack-rfq.zh-CN.md)** | `YETI60-BAT-1600-1S`（`≤85 × 43 × 4.8 mm`）供方签图要求、4.16–4.23 V／500 mA 指标、15–43 °C 独立温控断充、独立 10k NTC 及 SH3 引线长度 |

---

## 2. 安装、焊接与刷机校准指南（Installation, Assembly & Calibration）

PCB 空板、元器件与结构样件到货后，按以下五个实操阶段顺序完成制作。

| 阶段 | 文档 |
|---|---|
| **总览与装配图** | **[安装路线图与三维装配视图](docs/installation/README.zh-CN.md)** —— 整机外观、爆炸图、底壳内线束、底壳背面检修盖与主板背面渲染图 |
| **第 1 步：焊接** | **[空板分步回流焊与限流上电](docs/installation/01-pcb-soldering.zh-CN.md)** · [12 步图文焊接教程](docs/assembly/e73-corner/soldering.zh-CN.md)（[网页版](docs/assembly/e73-corner/soldering.zh-CN.html)）—— 双面锡膏规则（背面 `B.Paste`＋正面 `F.Paste` `U1`）、底部散热盘焊接与 5 V 限流检查 |
| **第 2 步：固件** | **[SWD 刷写、60 键校准与日常使用](docs/installation/02-firmware-and-calibration.zh-CN.md)** —— `J3` 弹簧针定义、`calibrator.hex` 首次烧录、USB 串口 60 键采样校准、保留设置分区刷入 `normal.hex` 及蓝牙槽位清除 |
| **第 3 步：壳与线** | **[M05 外壳修孔、嵌件与 9 芯线束制作](docs/installation/03-case-and-harness.zh-CN.md)** · [16 件理线件与 17 片胶膜详解](docs/installation/retainers.zh-CN.md) —— SLA 到货尺寸验收、冷粘黄铜嵌件、理线件毛坯修整、端子压接双绞与惰性电池量规试装 |
| **第 4 步：轴与板** | **[定位板试片、NiZ 轴体、卫星轴与垫片组装](docs/installation/04-switches-and-plate.zh-CN.md)** —— 1U／2.25U／6U 试片核验、GMK 钢板卫星轴＋`95.25 mm` 6U 钢丝、60 键胶碗／锥簧、28 套支柱（`H26` 空置）及 `2.0 / 1.2 mm` 垫条 |
| **第 5 步：拆修** | **[底部检修盖、拔插工具与垂直抬升拆机](docs/installation/05-service-and-disassembly.zh-CN.md)** · [平行夹爪工具](docs/installation/service-tool.zh-CN.md) · [插头停放支架](docs/installation/parking-support.zh-CN.md) —— `J2`／`J4` 解锁停放与 25 mm 垂直抬升 |

---

## 3. 开发、工程架构与验证指南（Development, Engineering & Validation）

面向硬件／固件开发者、设计审查人员及首件实物测试人员。

| 领域 | 文档 |
|---|---|
| **架构与构建** | **[开发与工程总指南](docs/development/README.zh-CN.md)** · [KiCad 工程文件与版本核对](docs/development/project-files.zh-CN.md) · [离线交付包说明](docs/development/delivery-guide.zh-CN.md) · [固件架构概览](firmware/README.zh-CN.md) · [机械 CAD 概览](mechanical/README.zh-CN.md) |
| **工程设计审查** | [CORNER-07 布局与布线审查](docs/development/corner-review.zh-CN.md) · [功耗预算、充电裕量与 PCB 工艺](docs/development/power-and-process.zh-CN.md) · [钻孔、阻焊与钢网开口审查](docs/development/aperture-review.zh-CN.md) · [9 芯线束三维路由研究](docs/development/harness-study.zh-CN.md) · [关壳拆装与抬升干涉研究](docs/development/case-service-study.zh-CN.md) |
| **首件实物验收** | **[12 阶段首件验收总表与逐键记录](docs/development/first-article-checklist.zh-CN.md)** · [开放台架电源、NTC 模拟器与浪涌测试](docs/development/bench-power-test.zh-CN.md) · [12 Mb/s USB 信号完整性测试](docs/development/usb-signal-test.zh-CN.md) · [2–3 m 蓝牙距离与开窗定位板对比测试](docs/development/ble-range-test.zh-CN.md) |
