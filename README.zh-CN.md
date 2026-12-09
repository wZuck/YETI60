[English](README.md) | 简体中文

# YETI60

> **在线文档站**：[https://wzuck.github.io/YETI60/zh/](https://wzuck.github.io/YETI60/zh/)（[English](https://wzuck.github.io/YETI60/)）

**YETI60** 是适配 **FELK60** 外壳的单颗 nRF52840 无线蓝牙／有线 USB 双模 60% HHKB 静电容键盘。保留 60 个 HHKB 有效感应键位，采用 NiZ 轴座／滑块／胶碗／锥簧配合 Cherry／GMK 钢板卫星轴结构，并直接复用已制作的 **Unified Daughterboard C5 JSH** USB-C 子板。

电脑完成 USB 枚举配置后，键盘优先通过 USB HID 发送按键并通过 BQ24074 电源路径管理为单节保护锂电池充电；拔下 USB 数据线后自动切回当前激活的 ZMK 蓝牙配置槽位。

![YETI60 E73 CORNER-07 整机渲染](renders/e73-corner-assembly/assembled.png)

> [!IMPORTANT]
> **当前工程状态 —— 工程样机审查版（尚未放行量产下单）**
> 原生 KiCad DRC／ERC、Gerber／钻孔／双面钢网回读、9 芯线束三维间隙、16 件刚性理线件＋17 片聚酰亚胺胶膜以及配套 ZMK／SAADC 固件均已通过自动化校验。工厂 CAM／DFM 工程确认、定制保护电池包供方签图、树脂壳与钢定位板试装样件以及首件电气／射频／温升实物验收仍待完成。

---

## E73 分阶段文档导航

仓库根目录主线方案为 **E73 CORNER-07**（`Ebyte E73-2G4M08S1C` 正面贴装于标准 HHKB 未用的右下角，`285.0 × 94.6 mm` 普通四层板，推荐首件采用带 `J2`／`J4` 底部检修盖的 **M05 让位试装底壳**）。首次制作建议按 **[START-HERE.zh-CN.md](START-HERE.zh-CN.md)** 五步推进，或按阶段直达：

| 阶段分区 | 适用场景 | 核心入口与分册 |
|---|---|---|
| **1. 购买与下单** | 75 件 BOM、库存抵扣、PCB／钢网／CNC／SLA 下单参数、定制与 DIY 三线电池要求 | **[购买总览](docs/purchasing/README.zh-CN.md)** · [BOM 与库存抵扣](docs/purchasing/bom-and-inventory.zh-CN.md) · [PCB、钢网与 3D 打印下单](docs/purchasing/pcb-and-mechanical-ordering.zh-CN.md) · [电池规格与 DIY 替代要求](docs/purchasing/battery-pack-rfq.zh-CN.md) |
| **2. 焊接、刷机与组装** | 空板分步焊接、SWD 刷机、60 键校准、M05 外壳嵌件与 9 芯线束、NiZ 轴体与拆修 | **[安装路线图](docs/installation/README.zh-CN.md)** · [第 1 步：PCB 焊接](docs/installation/01-pcb-soldering.zh-CN.md)（[12 步图文网页](docs/assembly/e73-corner/soldering.zh-CN.html)） · [第 2 步：固件与校准](docs/installation/02-firmware-and-calibration.zh-CN.md) · [第 3 步：外壳与线束](docs/installation/03-case-and-harness.zh-CN.md) · [第 4 步：轴体与定位板](docs/installation/04-switches-and-plate.zh-CN.md) · [第 5 步：检修与拆机](docs/installation/05-service-and-disassembly.zh-CN.md) |
| **3. 首件测试与验收** | 12 阶段首件验收表、台架电源／NTC／浪涌测试、12 Mb/s USB 与蓝牙距离试验 | **[首件逐项验收表](docs/development/first-article-checklist.zh-CN.md)** · [台架电源与 NTC](docs/development/bench-power-test.zh-CN.md) · [USB 信号测试](docs/development/usb-signal-test.zh-CN.md) · [蓝牙距离测试](docs/development/ble-range-test.zh-CN.md) · [校准算法规范](docs/testing/calibration.zh-CN.md) |
| **4. 工程审查与源码** | 仓库架构、KiCad／CAD／ZMK 源码、自动化校验脚本与工程核算报告 | **[开发总指南](docs/development/README.zh-CN.md)** · [KiCad 工程核对](docs/development/project-files.zh-CN.md) · [CORNER-07 审查](docs/development/corner-review.zh-CN.md) · [功耗与工艺核算](docs/development/power-and-process.zh-CN.md) · [完整总索引](BUILD.zh-CN.md) |

- **独立离线交付包**：[`delivery/YETI60-E73/START-HERE.zh-CN.md`](delivery/YETI60-E73/START-HERE.zh-CN.md) · [离线网页手册 (`index.zh-CN.html`)](delivery/YETI60-E73/index.zh-CN.html) · 随时运行 `python3 scripts/check_e73_delivery.py` 校验完整性

---

## 两套硬件方案对比

请选定一套方案后使用其全套匹配的 PCB、定位板、底壳、线长表与固件，切勿跨方案混用。两套方案均直接复用现有 **UDB C5 JSH** 子板。

| 对比项 | E73 CORNER-07（主线根目录） | Raytac SH3（`variants/raytac/`） |
|---|---|---|
| 无线主控模组 | Ebyte `E73-2G4M08S1C`，PCB 正面右下角 | Raytac `MDBT50Q-1MV2`，PCB 背面右上侧翼 |
| 主板外形与工艺 | `285.0 × 94.6 mm`，普通四层 FR-4（`1.6 mm`） | `289.387 × 94.600 mm`，普通四层 FR-4（`1.6 mm`） |
| 主板实装元件 | 75 件（计划用库存 8 件／净补购 67 件）· [CSV](hardware/e73-hhkb-corner/mainboard-purchase.zh-CN.csv) | 75 件（计划用库存 8 件／净补购 67 件）· [CSV](variants/raytac/hardware/usb-short-route/mainboard-purchase.zh-CN.csv) |
| 不锈钢定位板 | `1.60 mm` 304 不锈钢（`M01` NiZ DXF，28 处安装孔，`H26` 不装） | `1.60 mm` 304 不锈钢（`C04` NiZ DXF，28 处安装孔，`H26` 不装） |
| 底壳与内部线束 | `M05`／让位试装底壳，`J2`／`J4` 检修盖，9 芯线束 | 短 USB 修补版底壳，9 芯 SH3 线束 |
| 文档入口 | [购买指南](docs/purchasing/README.zh-CN.md) · [安装指南](docs/installation/README.zh-CN.md) · [开发指南](docs/development/README.zh-CN.md) | [Raytac 制作手册](variants/raytac/BUILD.zh-CN.md) · [首件下单文件](variants/raytac/hardware/usb-short-route/FIRST-ARTICLE.zh-CN.md) · [无外壳台架验收](variants/raytac/OPEN-BENCH.zh-CN.md) |

---

## 上游致谢与许可证

本项目源自 [Cipulot/EC60](https://github.com/Cipulot/EC60)（[GPL-2.0](firmware/LICENSE.GPL-2.0)／[EC60 硬件许可](hardware/ec60-nrf52840/LICENSE.EC60)）与 [fredlb/felk60](https://github.com/fredlb/felk60)，USB-C 子板固定引用 [Unified-Daughterboard/UDB-C-JSH](https://github.com/Unified-Daughterboard/UDB-C-JSH/tree/2b6c52aa2de6f9f60ca99c6250e4bdf01e8f4eea)（[MIT](hardware/usb-daughterboard/LICENSE.upstream)）。完整保留上游署名、许可证、KiCad 工程文件名与库标识。早期 E73 迭代档案可在 [Git 历史记录](https://github.com/wZuck/YETI60/blob/55e544c34cd60b2066ff665839c5c3e544cc7021/docs/audit/README.zh-CN.md)查阅。
