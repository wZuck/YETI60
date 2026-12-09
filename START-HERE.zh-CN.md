[English](START-HERE.md) | 简体中文

# 从这里开始 —— YETI60 五步快速上手路线图

请先选定一套硬件方案，并全程使用该方案配套的 PCB、定位板、外壳、线束和固件。两套方案均直接复用已制作的 **UDB C5 JSH** USB-C 子板。

## 方案 A：E73 CORNER-07（主线方案）

按以下五个阶段依次推进：

1. **采购物料与外发加工** —— 清点现有库存，补购主板 67 件元件与静电容结构件，按参数下四层 PCB、双面 0.12 mm 钢网、CNC 钢定位板与 **M05 让位试装版** SLA 树脂壳／理线件毛坯，并按定制询价或个人 DIY 4 条硬性要求准备带 `10k` NTC 的三线保护电池包：
   - [购买与制造总览](docs/purchasing/README.zh-CN.md)
   - [75 件 BOM 与库存抵扣](docs/purchasing/bom-and-inventory.zh-CN.md) · [PCB、钢网与 3D 打印下单](docs/purchasing/pcb-and-mechanical-ordering.zh-CN.md) · [电池包规格与 DIY 替代要求](docs/purchasing/battery-pack-rfq.zh-CN.md)
2. **空板焊接与限流上电** —— 按分阶段顺序回流焊接主板（先焊背面 `B.Paste` 电源与模拟器件，再焊正面 `F.Paste` `U1` E73 模组），不接真实电池完成台架 3.3 V 上电检查：
   - [第 1 步：空板焊接与上电](docs/installation/01-pcb-soldering.zh-CN.md) · [12 步图文焊接网页](docs/assembly/e73-corner/soldering.zh-CN.html)
3. **刷写固件与 60 键校准** —— 通过背面 `J3` SWD 触点刷入 `calibrator.hex`，装好定位板／胶碗／锥簧后完成 60 键有界采样保存，并以保留设置分区的方式升级至 `normal.hex`：
   - [第 2 步：固件刷写与 60 键校准](docs/installation/02-firmware-and-calibration.zh-CN.md)
4. **壳体嵌件、线束制作与整机合壳** —— 冷粘黄铜嵌件，精修 16 件刚性理线件并裁切 17 片保持胶膜，压接 9 芯 M05 线束，用惰性电池量规试装无误后合壳：
   - [安装与整机视图总览](docs/installation/README.zh-CN.md) · [第 3 步：外壳与线束](docs/installation/03-case-and-harness.zh-CN.md) · [第 4 步：轴体与定位板](docs/installation/04-switches-and-plate.zh-CN.md) · [第 5 步：底部检修与拆机](docs/installation/05-service-and-disassembly.zh-CN.md)
5. **首件实物验收或二次开发** —— 执行台架电源／USB／蓝牙距离／温升首件测试，或查阅 KiCad／CAD／ZMK 源码与工程核算：
   - [开发与验证总指南](docs/development/README.zh-CN.md) · [首件逐项验收表](docs/development/first-article-checklist.zh-CN.md) · [集中交付包 (`delivery/YETI60-E73/`)](delivery/YETI60-E73/START-HERE.zh-CN.md) · [E73 完整索引](BUILD.zh-CN.md)

## 方案 B：Raytac MDBT50Q-1MV2（`variants/raytac/`）

- [Raytac 制作手册](variants/raytac/BUILD.zh-CN.md) · [PCB、钢网与首件下单参数](variants/raytac/hardware/usb-short-route/FIRST-ARTICLE.zh-CN.md) · [无外壳台架验收](variants/raytac/OPEN-BENCH.zh-CN.md)
