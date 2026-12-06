[English](README.md) | 简体中文

# E73 开发、工程架构与首件验证总指南

本文档面向开发者与工程审查人员，说明 **YETI60 E73 (CORNER-07)** 的仓库目录架构、可编辑硬件／CAD／固件源码位置、跨平台验证工具链、工程核算报告以及首件实物测试规程。

- 需要清点库存、采购元件或外发打板打印？请前往 **[购买与制造指南](../purchasing/README.zh-CN.md)**。
- 需要动手焊接、刷机校准或组装拆修？请前往 **[安装与组装指南](../installation/README.zh-CN.md)**。

---

## 1. 仓库目录结构与受控源码边界

| 目录路径 | 职责定位与当前状态 |
|---|---|
| `hardware/e73-hhkb-corner/` | **当前 E73 CORNER-07 主线 KiCad 工程**（`EC60-nRF52840.kicad_pro`／`.kicad_pcb`）、本地 `YAECKB.pretty` 封装库、75 件采购 CSV、`audit/` 审查报告与图表，以及 `firmware/` 已发布的 HEX／BIN 与验证清单 |
| `firmware/yeti60/` | **可移植 C 语言静电容扫描核心**（`core.c`、`calibration.c`、自动生成的 `board_pins.h`），供实机固件与主机 ASan／UBSan 模拟共用（[说明](../../firmware/yeti60/README.zh-CN.md)） |
| `firmware/target/` | **ZMK 目标板级模块**（`yeti60` 自定义 nRF52840 板定义、SAADC／GPIO 驱动、USB／蓝牙电源路径策略、校准串口命令、`west.yml` 锁定清单；[说明](../../firmware/target/README.zh-CN.md)） |
| `mechanical/` | 共享 FELK60 派生 CAD 模型（`generated/yeti60-top.step`、`yeti60-standoff-46.step`）、`e73-fit/yeti60-e73-niz-m01.dxf` 定位板及堆叠／工艺 JSON 契约（[说明](../../mechanical/README.zh-CN.md)） |
| `renders/e73-corner-assembly/` | 绑定原生模型的 Blender Cycles 三维装配渲染图（整机、爆炸、内腔、底壳背面、主板背面）及 `manifest.json` |
| `delivery/YETI60-E73/` | **单目录离线交付快照包**（Gerber／钢网／理线件 ZIP、STEP／STL／DXF、固件 HEX、验证数据、离线 HTML 网页、`manifest.json` 及零第三方依赖校验脚本 `verify.py`） |
| `scripts/` 与 `tests/` | 自动化 CAD／CAM／固件构建脚本、哈希契约校验器、主机 C 测试（`tests/yeti60/`）、SPICE 电路（`tests/interference/afe.cir`）及 Python 单元测试（`tests/audit/`） |
| `variants/raytac/` | 独立自包含的 **Raytac MDBT50Q-1MV2** 方案目录树（[Raytac 手册](../../variants/raytac/BUILD.zh-CN.md)） |
| `EC60`, `felk60`, `zmk`, `hardware/usb-daughterboard/upstream` | 固定提交版本的上游 Git 子模块（保留开源署名与参考源） |

---

## 2. 工具链配置与快速校验命令

### 2.1 零第三方依赖快速完整性校验（仅需系统 Python 3.10+）

在任意 Linux、macOS 或 Windows 机器的仓库根目录直接运行：

```sh
# 1. 校验全仓中英文文档 (.md / .zh-CN.md) 成对导航、英文纯度及全部本地相对链接有效性
python3 scripts/check_project_docs.py

# 2. 校验 500+ 项源码与交付文件 SHA-256、Gerber/钢网/理线件压缩包一致性及离线网页链接
python3 scripts/check_e73_delivery.py

# 3. 校验 CORNER-07 PCB 指纹、普通版/校准版 HEX/BIN 哈希及 12 项主机测试报告签名
python3 scripts/check_e73_corner_firmware.py
```

*(在 `delivery/YETI60-E73/manifest.json` 所列实物验收门槛全部关闭前，执行 `python3 scripts/check_e73_delivery.py --require-release` 按设计预期返回退出码 `2`。)*

### 2.2 KiCad、CAD 与 CAM 构建环境

读取原生 `.kicad_pcb` 或重导出 STEP／STL／Gerber 的脚本通过环境变量自动定位工具（已内置 Linux `~/.cache/yeti60-tools` 与 macOS `/Applications/KiCad` 自动探测）：

- `KICAD_CLI`：KiCad 10 `kicad-cli` 路径（如 `~/.cache/yeti60-tools/bin/kicad-cli` 或系统 `PATH` 中的 `kicad-cli`）。
- `KICAD_PYTHON`：带 KiCad 10 `pcbnew` 模块的 Python 解释器（如 `~/.cache/yeti60-tools/bin/kicad-python3`）。
- `AUDIT_PYTHON`：`uv run` 加载 [`requirements-audit.txt`](../../requirements-audit.txt)（`OCP`、`ezdxf`、`shapely`、`matplotlib`、`pillow`）时使用的 Python 版本。

```sh
# 运行 E73 审计单元测试（使用 KICAD_PYTHON 运行可一并覆盖 pcbnew 信号路径与铜皮回读测试）
python3 -m unittest discover -s tests/audit -v

# 仅同步最新文档与离线 HTML 到 delivery/YETI60-E73/ 并刷新 manifest 哈希（秒级完成，无需重跑 CAD 布尔运算）
python3 scripts/build_e73_delivery.py --docs-only

# 完整重新生成 CAD 试片 + Gerber + 双面钢网 + 离线网页交付包（需 KICAD_CLI、KICAD_PYTHON 与 uv）
python3 scripts/build_e73_delivery.py
```

---

## 3. 从源码重编译固件与运行主机测试

固件构建在隔离临时目录（`.assembly-work/e73-corner/firmware-build/`）中执行，严格校验固定版本的 ZMK／Zephyr 工作区（`YETI60_ZMK_WORKSPACE`，默认 `~/.cache/yeti60-zmk-workspace`，锁定于 [`firmware/target/config/west.yml`](../../firmware/target/config/west.yml)）。`scripts/yeti60_build_environment.py` 自动支持本地 Zephyr SDK（`ZEPHYR_SDK_INSTALL_DIR`／`~/.cache/yeti60-tools/sdk`）或固定摘要的 `zmkfirmware/zmk-build-arm` Docker 容器：

```sh
# 仅核对原理图 XML 与 GPIO/SAADC/多路复用器引脚契约，不编译 ARM 镜像
python3 scripts/build_e73_corner_firmware.py --prepare-only

# 在隔离临时目录编译 normal + calibrator 并执行全部 12 项 ASan/UBSan 主机测试与 ELF 契约测试（不覆盖已发布固件）
python3 scripts/build_e73_corner_firmware.py --development-build

# 完整编译、通过全套回归测试并将最新 HEX/BIN 与 manifest 发布到 hardware/e73-hhkb-corner/firmware/
python3 scripts/build_e73_corner_firmware.py
```

---

## 4. 工程设计审查与首件验收文档索引

### 4.1 硬件、结构与工艺工程审查报告

| 文档 | 覆盖范围与绑定证据 |
|---|---|
| **[KiCad 工程文件与版本核对](project-files.zh-CN.md)** | 区分 `CORNER-07`（`hardware/e73-hhkb-corner/`）与历史中间版本并核验关键器件坐标 |
| **[CORNER-07 右下角布局与布线审查](corner-review.zh-CN.md)** | 模组／连接器坐标、新增 `119` 个通孔（全板 `852` 孔）、严格 DRC（`0` 错误／`0` 未连接）、天线净空与复现脚本 |
| **[功耗预算、充电裕量与 PCB 工艺核算](power-and-process.zh-CN.md)** | `OPA350`／主控续航敏感度公式、`BQ24074` 充电／截止／定时器计算、`500 mA` 主机电流预算、`60 °C` `0.426 Ω` 压降及过孔安全间距 |
| **[钻孔、阻焊与双面钢网开口审查](aperture-review.zh-CN.md)** | `852` 孔 CAM 间距核查（背面 `≥0.230 mm`、正面 `≥0.328 mm`）及 `U5`／`U6` 分窗散热盘锡膏覆盖率（`58.36%`／`53.97%`） |
| **[9 芯线束三维路由与间隙研究](harness-study.zh-CN.md)** | `1.44 / 1.6062 / 1.76 mm` 三档板厚下的连续圆管实体碰撞与绝缘间隙证明 |
| **[关壳拆装与 25 mm 垂直抬升研究](case-service-study.zh-CN.md)** | `J2`／`J4` 轴向拔出包络、7 种姿态导线进给余量及停放后 `25 mm` 垂直抬升间隙验证 |
| **[离线集中交付包说明](delivery-guide.zh-CN.md)** | `delivery/YETI60-E73/` 目录组织与离线校验方法 |

### 4.2 首件实物测试与验收规程

| 测试规程 | 样机实测内容与记录要求 |
|---|---|
| **[12 阶段首件验收总表与逐键矩阵](first-article-checklist.zh-CN.md)** | 从板厂 CAM 审核直至合壳射频／温升的 12 步签收总表＋[`key-acceptance.csv`](../../delivery/YETI60-E73/06-validation/key-acceptance.csv) |
| **[开放台架电源、NTC 模拟器与热插拔浪涌测试](bench-power-test.zh-CN.md)** | 背面测试焊盘图、`J2` `2.2k / 10k / 33k` 温控跳变测试、USB500／USB100／挂起切换及 `≤50 µC` 热插拔浪涌校验（`check_e73_usb_inrush.py`） |
| **[12 Mb/s USB 全速信号完整性测试](usb-signal-test.zh-CN.md)** | `88.26 Ω` 板级差分阻抗模型、ngspice 线束阻抗扫描及全速枚举／TDR 实测步骤 |
| **[2–3 m 蓝牙距离与开窗定位板 A/B 测试](ble-range-test.zh-CN.md)** | M05 天线周边介质、可选 `6.00 × 14.20 mm` 天线开窗定位板试片 DXF 及四向 `2 m`／`3 m` 实测记录表 |
| **[6σ 有界逐键校准算法说明](../testing/calibration.zh-CN.md)** | `firmware/yeti60/calibration.c` 整数方差 `6σ` 保护带公式与异常剔除条件 |
