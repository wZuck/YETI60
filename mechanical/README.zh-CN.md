[English](README.md) | 简体中文

# YETI60 机械 CAD 与结构规范总览

本目录存放源自 [fredlb/felk60](https://github.com/fredlb/felk60)（保持原始外尺寸 `325.700 × 125.200 × 31.190 mm` 不缩放）的共享基础壳体 STEP、不锈钢定位板 DXF 及 JSON 结构公差契约。`variants/raytac/mechanical` 通过符号链接指向本目录以复用基础几何。

---

## E73 CORNER-07 与 Raytac 机械文件对照表

请严格按所选方案使用配套文件，切勿跨方案混装：

| 结构部件 | 当前 E73 CORNER-07 选用文件 | Raytac SH3 选用文件（`variants/raytac/`） |
|---|---|---|
| **上壳** | [`generated/yeti60-top.step`](generated/yeti60-top.step)（交付包 `02-mechanical/top.stl`） | [`generated/yeti60-top.step`](generated/yeti60-top.step) |
| **底壳与检修盖** | **M05／让位试装底壳＋`J2`／`J4` 检修盖**，位于 [`hardware/e73-hhkb-corner/mechanical/service-case-m05/`](../hardware/e73-hhkb-corner/mechanical/service-case-m05/bottom-m05-REVIEW.step)（[打印下单](../docs/purchasing/pcb-and-mechanical-ordering.zh-CN.md#m05-让位版-stl-上传清单)） | 短 USB 修补底壳，位于 [`variants/raytac/hardware/usb-short-route/`](../variants/raytac/hardware/usb-short-route/MECHANICAL-FIT.zh-CN.md)（基础派生源 [`generated/yeti60-bottom.step`](generated/yeti60-bottom.step)） |
| **304 不锈钢定位板 (`1.60 mm`)** | [`e73-fit/yeti60-e73-niz-m01.dxf`](e73-fit/yeti60-e73-niz-m01.dxf)（`28 × M2×0.4` 攻牙孔，`H26` 不开孔，外轮廓内收 `0.40 mm`） | [`felk60_plate_hhkb.plate-mount.dxf`](felk60_plate_hhkb.plate-mount.dxf)（`variants/raytac/` 内进阶为 `C04` 版） |
| **黄铜转接支柱 (`28` 颗)** | [`generated/yeti60-standoff-46.step`](generated/yeti60-standoff-46.step)（肩长 `4.50 ±0.03 mm`＋`0.10 mm` 绝缘圆片 ＝ `4.60 mm` 堆叠间距） | 同一 `YETI60-STANDOFF-46` 规格 |
| **上下垫条胶棉（每面 4 条 `33 × 3 mm`）** | 下侧 **`2.0 mm`** ＋ 上侧 **`1.2 mm`** | 下侧 **`2.0 mm`** ＋ 上侧 **`1.2 mm`** |
| **堆叠与制板公差契约** | [`assembly-spec.json`](assembly-spec.json) · [`pcb-fabrication-spec.json`](pcb-fabrication-spec.json) · [`yeti60-key-mechanism.e73.json`](yeti60-key-mechanism.e73.json) | [`assembly-spec.raytac.json`](assembly-spec.raytac.json) · [`yeti60-key-mechanism.json`](yeti60-key-mechanism.json) |

*(注：`felk60_plate_hhkb.audited.dxf` 仅修复三处上游 DXF 字典句柄，作为 `1.2 mm` 原始基准图供派生校验比对。)*

---

## E73 机械实操与工程审查入口

- **CNC 与 SLA 3D 打印下单参数**：[PCB、钢网、CNC 与 3D 打印下单指南](../docs/purchasing/pcb-and-mechanical-ordering.zh-CN.md)
- **壳体修孔、冷粘嵌件与 9 芯线束**：[第 3 步：M05 外壳修孔、嵌件与 9 芯线束制作](../docs/installation/03-case-and-harness.zh-CN.md)
- **试片检验、NiZ 轴体与钢板卫星轴组装**：[第 4 步：定位板试片、NiZ 轴体、卫星轴与垫片组装](../docs/installation/04-switches-and-plate.zh-CN.md)
- **底部检修工具与 25 mm 垂直抬升证明**：[第 5 步：整机合壳与安全拆机](../docs/installation/05-service-and-disassembly.zh-CN.md) · [关壳拆装研究](../docs/development/case-service-study.zh-CN.md)
