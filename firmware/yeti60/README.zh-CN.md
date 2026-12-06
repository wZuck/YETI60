[English](README.md) | 简体中文

# YETI60 可移植 nRF52840 静电容控制核心

`core.c` 与 `calibration.c` 实现与硬件平台解耦的静电容矩阵扫描状态机、双帧滞回消抖、`6σ` 有界校准、模拟前端空闲门控（`yeti_afe()`）以及 USB／蓝牙切换清键逻辑。`board_pins.h` 从原理图 XML 与 E73-2G4M08S1C 引脚契约自动生成（扫描通道 `P0.28 / AIN4`，电池采样 `P0.05 / AIN3`）。

---

## 主机 ASan/UBSan 模拟验证与覆盖面

在仓库根目录校验 CORNER-07 引脚契约或执行完整隔离构建与 ASan／UBSan 主机测试：

```sh
python3 scripts/build_e73_corner_firmware.py --prepare-only
python3 scripts/build_e73_corner_firmware.py --development-build
```

主机测试（`tests/yeti60/sim.c`）在开启 AddressSanitizer 与 UndefinedBehaviorSanitizer 下编译真实 C 核心源码，覆盖：
- 全部 75 个矩阵交叉点（`5 × 15`）、两片 `74HC4051` 地址与使能时序、单行激励及显式放电／建立／采样等待；
- 双阈值滞回、两帧按下／释放消抖以及固定种子的 `2,000` 帧滞回带内噪声稳定性；
- ADC 故障整帧原子中止与清键、`U8`（`AFE_3V3`）断电门控与唤醒等待、`USB100`／`USB500`／挂起控制、按住按键切换 USB↔BLE 时防卡键重试、6 键无冲上限、电池 `1 MΩ : 1 MΩ` 分压开启 `50 ms` 建立等待（`0.6 V` 基准、`1/6` 增益）以及同步回调重入拦截。

---

## 边界说明与板级集成

主机模拟通过打桩回调检验 C 控制逻辑，真实 nRF52840 GPIO／SAADC 驱动与 ZMK USB／蓝牙协议栈由 [`../target/`](../target/README.zh-CN.md) 接入。CORNER-07 已发布的模拟结果与源码哈希保存在 [`hardware/e73-hhkb-corner/firmware/yeti60-firmware-simulation.json`](../../hardware/e73-hhkb-corner/firmware/yeti60-firmware-simulation.json)。
