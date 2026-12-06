[English](delivery-guide.md) | 简体中文

# YETI60 E73 —— 集中离线交付包使用指南

本文档是自包含 **E73 CORNER-07** 离线交付目录（`delivery/YETI60-E73/`）的总入口。拷贝或归档时请保持整个目录结构完整。在解压后的目录内随时运行 `python3 verify.py`（仅依赖 Python 3 标准库），即可一键核验全部文件 SHA-256、压缩包内容、固件与 PCB 一致性以及本地链接（[`manifest.json`](../../delivery/YETI60-E73/manifest.json)）。

> [!IMPORTANT]
> **工程审查快照（尚未放行量产）**：包内 CORNER-07 主板光绘、双面 `0.12 mm` 钢网、M05 让位试装壳体与连体理线件、9 芯线长表及普通版／校准版固件均已绑定同一源码哈希。板厂 CAM 确认、定制电池包签图、树脂／定位板样件试配及首件电气／射频／温升实测仍待完成。

---

## 1. 购买与制造下单 (`01-pcb/`, `02-mechanical/`, `03-bom/`)

| 任务 | 交付包内对应文档与生产文件 |
|---|---|
| **下四层 PCB、`0.12 mm` 双钢网、CNC 定位板与 SLA 树脂打印单** | [PCB、钢网、CNC 与 3D 打印下单指南](../purchasing/pcb-and-mechanical-ordering.zh-CN.md) · [M05 让位版 STL 上传清单](../purchasing/pcb-and-mechanical-ordering.zh-CN.md#m05-让位版-stl-上传清单) |
| **清点库存并采购 75 件主板元件（库存 8／补购 67）、紧固件与工具** | [电子 BOM、结构紧固件与库存抵扣](../purchasing/bom-and-inventory.zh-CN.md) · [75 件主板补购 CSV](../../hardware/e73-hhkb-corner/mainboard-purchase.zh-CN.csv) |
| **向电芯厂询价定制单节保护电池包** | [单节保护电池包询价规格 (`YETI60-BAT-1600-1S`)](../purchasing/battery-pack-rfq.zh-CN.md) |
| **打开或核对可编辑 KiCad 工程源码** | [KiCad 工程文件与版本核对](project-files.zh-CN.md) |

---

## 2. 焊接、刷机校准与整机组装 (`02-mechanical/`, `04-assembly/`, `05-firmware/`)

| 阶段 | 交付包内实操指南 |
|---|---|
| **安装总览与三维视图** | [安装路线图与 5 张整机装配渲染图](../installation/README.zh-CN.md) |
| **第 1 步：空板分步焊接** | [12 步图文焊接教程](../assembly/e73-corner/soldering.zh-CN.md) · [交互式网页版](../assembly/e73-corner/soldering.zh-CN.html) |
| **第 2 步：SWD 刷机与校准** | [SWD 刷写、60 键校准与蓝牙日常操作](../installation/02-firmware-and-calibration.zh-CN.md) |
| **第 3 步：外壳、嵌件与 9 芯线束** | [M05 外壳修孔、嵌件与 9 芯线束制作](../installation/03-case-and-harness.zh-CN.md) · [16 件理线件与 17 片胶膜详解](../installation/retainers.zh-CN.md) |
| **第 4 步：定位板、轴体与卫星轴** | [定位板试片、NiZ 轴体、卫星轴与垫片组装](../installation/04-switches-and-plate.zh-CN.md) |
| **第 5 步：拔插夹爪与停放支架** | [M05 平行夹爪拔插工具](../installation/service-tool.zh-CN.md) · [M05 插头停放支架](../installation/parking-support.zh-CN.md) |

---

## 3. 工程审查证据与首件实物验收 (`06-validation/`)

| 验收环节 | 交付包内审查报告与测试规程 |
|---|---|
| **12 阶段首件实物签收总表** | [首件逐项验收表与 60 键测试矩阵](first-article-checklist.zh-CN.md) |
| **开放台架电源、NTC 模拟器与热插拔浪涌** | [开放台架电源与充电测试](bench-power-test.zh-CN.md) |
| **USB 12 Mb/s 信号完整性与 2–3 m 蓝牙距离** | [USB 全速信号路径测试](usb-signal-test.zh-CN.md) · [蓝牙距离与开窗定位板对比测试](ble-range-test.zh-CN.md) |
| **电气、CAM、热耗散与机械干涉核算报告** | [CORNER-07 布局审查](corner-review.zh-CN.md) · [功耗、充电与工艺审查](power-and-process.zh-CN.md) · [钻孔、阻焊与钢网审查](aperture-review.zh-CN.md) · [9 芯线束路由研究](harness-study.zh-CN.md) · [关壳拆装与抬升研究](case-service-study.zh-CN.md) |
