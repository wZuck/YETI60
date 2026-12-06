[English](README.md) | 简体中文

# YETI60 固件总览

本目录存放 **YETI60** 的静电容固件核心与目标板级源码：

- **`firmware/yeti60/`（[可移植 C 扫描核心](yeti60/README.zh-CN.md)）**：与平台解耦的 C99 扫描与消抖状态机（`core.c`）、`6σ` 有界校准算法（`calibration.c`）以及从原理图自动生成的 GPIO／SAADC／多路复用器引脚契约（`board_pins.h`），配合 `tests/yeti60/` 在主机端启用 ASan／UBSan 进行严格消毒测试。
- **`firmware/target/`（[ZMK nRF52840 板级模块](target/README.zh-CN.md)）**：自定义 `yeti60` ZMK 板级定义、nRF52840 GPIO／SAADC 驱动（`scanner.c`，含单端负底噪钳位与上电偏移校准）、USB／蓝牙电源路径充电控制（`usb_policy.c`）、防误触单槽位蓝牙清配对及 60 键 HHKB 键位映射。
- **已发布的 E73 CORNER-07 固件包**：预编译 `normal` 与 `calibrator` `.hex`／`.bin` 镜像及 12 份验证报告位于 [`hardware/e73-hhkb-corner/firmware/`](../hardware/e73-hhkb-corner/firmware/manifest.json)（交付包内对应 `delivery/YETI60-E73/05-firmware/`），可随时运行 `python3 scripts/check_e73_corner_firmware.py` 校验。

---

## 相关指南入口

- **SWD 烧录、60 键采样校准与日常蓝牙操作**：[第 2 步：SWD 固件刷写、60 键校准与日常操作](../docs/installation/02-firmware-and-calibration.zh-CN.md)
- **从源码重编译固件与运行主机模拟测试**：[开发与工程总指南 —— 固件编译](../docs/development/README.zh-CN.md#3-从源码重编译固件与运行主机测试)
- **上游开源致谢**：原始 EC60 QMK 代码保留在 `EC60` 子模块中，遵循 [GPL-2.0 许可证](LICENSE.GPL-2.0)。
