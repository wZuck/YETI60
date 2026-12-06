[English](corner-review.md) | 简体中文

# E73 CORNER-07 右下角布局、布线与装配边界审查

**当前选定开发基线（尚未放行量产）**：[`hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro`](../../hardware/e73-hhkb-corner/EC60-nRF52840.kicad_pro) 与 [`hardware/e73-corner-spec.json`](../../hardware/e73-corner-spec.json) 将 `E73-2G4M08S1C` 模组置于主板**正面（`F.Cu`）**未使用的标准 HHKB 右下角，其余 74 只实装元件保留在**背面（`B.Cu`）**，并原样复用 **UDB C5 JSH** 子板。

![CORNER-07 实际板图几何与右下角细节](../../hardware/e73-hhkb-corner/audit/corner-layout.zh-CN.png)

---

## 1. 受控器件坐标与核心布局规则

以下均为 KiCad 正面（`F.Cu`）视角毫米坐标：

| 位号 | 封装原点 `(X, Y) mm` | 角度 | 贴装面与设计职责 |
|---|---|---|---|
| `U1` (`E73-2G4M08S1C`) | `(332.0, 195.0)` | `0°` | **正面**；模组本体占据 `X 332–350, Y 182–195 mm` |
| `J4` (`USB_C5_INPUT`) | `(346.1, 110.7)` | `90°` | **背面**；保持原位连接 C5 四芯 USB 线束 |
| `J5` (`USB_POWER_OUT`) | `(335.5, 117.5)` | `180°` | **背面**；朝前旋转 180° 避让 USB 线束（[`e73-corner-j5-repair.json`](../../hardware/e73-corner-j5-repair.json)） |
| `C30` (`10 µF` 0603) | `(327.8, 187.8)` | `180°` | **背面**；就近布置于 `U1.19` 供电出口旁（走线长约 `2.34 mm`） |
| `C31` (`100 nF` 0402) | `(329.0, 189.7)` | `180°` | **背面**；`U1.19` 高频退耦电容（走线长约 `1.17 mm`） |
| `C32` (`4.7 µF` 0603) | `(336.5, 194.0)` | `180°` | **背面**；紧邻 `U1.27` 的 `USB_5V` 退耦电容 |
| `R24`, `R25` (`100 kΩ` 0402) | `(319.0, 194.0)` / `(323.0, 194.0)` | `−90°` / `180°` | **背面**；有效键位共用的 `COL14`／`COL13` 列下拉电阻 |

由 [`placement-check.json`](../../hardware/e73-hhkb-corner/audit/placement-check.json) 自动强制校验的不变量：
- **完整保留 60 个有效 HHKB 电极**：仅移除右下角未使用的 `SW72`／`SW73` 铜箔电极（非采购零件）；全部 60 个有效键位、43 个模组引脚网络及 29 处板载安装特征（`26 × H*`＋`3` 处板框槽孔；实际安装 `28` 套支柱，`H26` 留空）保持不变。
- **恢复 `285.0 × 94.6 mm` 平直右板边**：去除早期右上角凸出天线翼。
- **成对参考地 USB 走线**：背面 `B.Cu` 采用 `0.30 mm` 线宽、`0.50 mm` 中心距（`0.20 mm` 线距）紧耦合差分走线，将原右侧 `COL14` 干线从 `In2.Cu` 迁往 `In1.Cu` 以腾出连续无割裂的 `In2.Cu` 参考地走廊，末端经两个普通通孔换层接入 `U1`。
- **全板纯机械贯通过孔**：包含 **33** 个模组／USB 扇出过孔与 **86** 个信号及修补过孔，合计 **119** 个新增 `0.50 / 0.30 mm` 双面盖油通孔（均不叠在 SMD 焊盘内；全板贯通过孔总数为 **852** 个）。

---

## 2. 天线净空与垂直安装限高边界

- **板载陶瓷天线区**：`U1` 右端 `3 mm` 天线带（`X 347–350, Y 182–195 mm`，`39 mm²`）至右板边已设四层全净空禁布区。但上方 `1.60 mm` 304 不锈钢定位板在正投影上仍覆盖该 `39 mm²` 区域（垂直净距 `1.10 mm`）——实机测试流程与可选天线开窗定位板对比方案详见[2–3 m 蓝牙距离测试](ble-range-test.zh-CN.md)。
- **器件安装限高（板间名义净高 `4.60 mm`）**：计入焊锡后的最大允许高度为 **`3.2 mm`**（正面 `U1`；背面 `J2`／`J4`／`J5`）、**`1.0 mm`**（`C30`、`C32`、`C44`、`U6`）、**`0.65 mm`**（`C31`）与 **`0.60 mm`**（`R24`、`R25`、`R45–R47`）。

---

## 3. 自动化检查结论与待测边界

| 检查门类 | 绑定证据与当前状态 |
|---|---|
| **布局与严格原生 DRC** | [`placement-check.json`](../../hardware/e73-hhkb-corner/audit/placement-check.json) —— `60` 键、`43` 模组脚、`0` DRC 错误、`0` 未连接、`0` 原理图差异（继承的 `100` 条非采购电极庭院警告已受控核验） |
| **故障注入负向测试** | [`placement-faults.json`](../../hardware/e73-hhkb-corner/audit/placement-faults.json) —— 自动拦截错误 GPIO、电极重叠、天线区敷铜侵入及 `J5` 错误朝向 |
| **USB 参考地与全地连通** | [`USB-reference.json`](../../hardware/e73-hhkb-corner/audit/USB-reference.json) —— `In2.Cu` 连续参考面与伴随地过孔全连通通过（[阻抗模型](usb-signal-test.zh-CN.md)） |
| **三维器件与轴座包络** | [`local-models.json`](../../hardware/e73-hhkb-corner/audit/local-models.json) · [`corner-fit.json`](../../hardware/e73-hhkb-corner/audit/corner-fit.json) —— 在 `1.44–1.76 mm` 板厚区间避开 60 个 `16×16 mm` NiZ 轴座、6 个卫星轴座、3 条钢丝带及 28 套支柱 |
| **电源、CAM 与固件** | [功耗与工艺审查](power-and-process.zh-CN.md) · [开口审查](aperture-review.zh-CN.md) · [`firmware/manifest.json`](../../hardware/e73-hhkb-corner/firmware/manifest.json) —— 自动化检查全部通过，实物首件验收仍待完成 |

---

## 4. 复现右下角工程检查命令

在仓库根目录通过已配置的 `KICAD_PYTHON`（KiCad 10 `pcbnew`）与 `uv` 环境依次运行（[环境说明](README.zh-CN.md#22-kicadcad-与-cam-构建环境)）：

```sh
"${KICAD_PYTHON:-python3}" scripts/check_e73_corner.py --require-routed
"${KICAD_PYTHON:-python3}" scripts/test_e73_corner.py
"${KICAD_PYTHON:-python3}" scripts/export_e73_corner_geometry.py
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_corner_usb.py --require-pass
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_usb_local_models.py --base hardware/e73-hhkb-corner --work .assembly-work/e73-corner/models --kicad-python "${KICAD_PYTHON:-python3}"
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/check_e73_corner_fit.py
uv run --python "${AUDIT_PYTHON:-3.12}" --with-requirements requirements-audit.txt python scripts/draw_e73_corner.py
```
