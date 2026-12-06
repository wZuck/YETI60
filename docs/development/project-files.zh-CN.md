[English](project-files.md) | 简体中文

# 打开并核对正确的 E73 KiCad 工程

当前选定的正面右下角 E73 主板版本为 **CORNER-07**：

- **可编辑 KiCad 工程文件**：[`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro)
- **可编辑 KiCad PCB 文件**：[`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pcb)
- **离线交付包内源码副本**：`delivery/YETI60-E73/01-pcb/source/`（包含全部原理图分页、`YAECKB.kicad_sym`、`YAECKB.pretty/` 封装库及本地 3D STEP 模型）

> [!WARNING]
> **切勿仅凭文件名 `EC60-nRF52840` 区分版本**：为保留上游开源署名，多套分支共用该文件名（其中 `hardware/e73-usb-repair/EC60-nRF52840.kicad_pcb` 仅为只读中间比对基线，`variants/raytac/` 为另一套 Raytac 模组工程）。请务必打开 `hardware/e73-hhkb-corner/`（或 `delivery/YETI60-E73/01-pcb/source/`）并核对下表特征坐标。

---

## 1. KiCad PCB 编辑器快速特征核对表

| 检查项 | 当前选定 `CORNER-07` 主板的预期特征 |
|---|---|
| **`U1` (`E73-2G4M08S1C`)** | **正面 (`F.Cu`)**，封装原点 `(332.0, 195.0) mm`，角度 `0°`（本体范围 `X 332–350, Y 182–195 mm`） |
| **`C30` (`10 µF` 0603 退耦电容)** | **背面 (`B.Cu`)**，`(327.8, 187.8) mm`，`180°`（紧邻 `U1.19` 供电出口与 `(329.0, 189.7) mm` 处的 `C31`） |
| **`J5` (`2` 针电源桥母座)** | **背面 (`B.Cu`)**，`(335.5, 117.5) mm`，**`180°`**（朝前旋转以避让 M05 USB 线束） |
| **`J4` (`4` 针 USB 输入座)** | **背面 (`B.Cu`)**，`(346.1, 110.7) mm`，`90°` |
| **板框外轮廓 (`Edge.Cuts`)** | **`285.0 × 94.6 mm`** 右侧平直板边（已去除旧右上天线侧翼） |
| **有效感应电极数** | **60** 个 HHKB 有效键位（右下角未用的 `SW72`／`SW73` 铜箔电极已移除） |
| **叠层与过孔走线统计** | 普通四层 FR-4（`1.6 mm`），**852** 个机械贯通过孔，**4,718** 段铜箔走线与圆弧 |

---

## 2. CORNER 系列关键演进节点与哈希校验

- **CORNER-01..04（`b523e60` → `d8c1bf0`）**：将 `U1` 迁至正面右下角，完成普通四层通孔全连通布线（零 DRC 错误、零未连接），清理残桩并将 `J5` 旋转至 `180°`。
- **CORNER-05..06**：加宽三段 USB 正极供电走线（`20 °C` 铜皮总阻降至 `0.133 Ω`），加大 `C42`、`C48`、`SW1.2` 接地过孔间距。
- **CORNER-07（`a438425` → `8e448f8`）**：扩大 `U5`／`U6` 散热盘阻焊桥并采用分窗锡膏口，内收 `C42`／`SW1` 开口并外移 `D2` 地孔（全板 852 孔距开口均 `≥0.230 mm`）；将 `C30` 从旧右上残桩迁至 `(327.8, 187.8) mm`（全板共 `4,718` 段走线），并配套正反双面 `0.12 mm` 钢网（正面 `43` 孔／背面 `234` 孔）。

注意 `.kicad_pro` 修改时间不反映每次走线调整——请始终通过 [`delivery/YETI60-E73/manifest.json`](../../delivery/YETI60-E73/manifest.json) 与 [`hardware/e73-hhkb-corner/firmware/manifest.json`](../../hardware/e73-hhkb-corner/firmware/manifest.json) 中的 `source_PCB_sha256`（运行 `python3 scripts/check_e73_delivery.py`）确认板图与固件严格同源。PCB 内继承的上游 MX 轴体 3D 路径仅作占位，真实 NiZ／M05 装配关系以[三维装配视图](../installation/README.zh-CN.md)为准。
