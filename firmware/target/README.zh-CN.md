[English](README.md) | 简体中文

# YETI60 ZMK 目标板级固件模块

本 ZMK 模块将可移植扫描核心（[`../yeti60/`](../yeti60/README.zh-CN.md)）绑定到 nRF52840 GPIO／SAADC 与原理图引脚契约。ZMK 提供 USB HID、蓝牙 HID、5 组设备槽位绑定与 NVS 持久存储；自定义 `yeti60` 板采用内部低频 RC 时钟，从地址 `0x00000000` 经 SWD 直接启动。

---

## 1. 可复现编译（支持本地 Zephyr SDK 或 Docker）

使用 [`config/west.yml`](config/west.yml) 在 `~/.cache/yeti60-zmk-workspace`（`YETI60_ZMK_WORKSPACE`）初始化固定版本的 west 工作区。ZMK 锁定于 `https://github.com/wZuck/zmk` 提交 `0862fc0f8c864834007986efcaf52f292ea6d37d`（仅增加可配置广播间隔 `ZMK_BLE_ADV_INT_MIN/MAX`）。

`scripts/yeti60_build_environment.py` 自动识别本地 Zephyr SDK（`ZEPHYR_SDK_INSTALL_DIR`／`~/.cache/yeti60-tools/sdk`）或固定摘要的 `zmkfirmware/zmk-build-arm` Docker 容器。在仓库根目录编译并校验 **CORNER-07** 双固件包：

```sh
python3 scripts/build_e73_corner_firmware.py
python3 scripts/check_e73_corner_firmware.py
```

发布的 `.hex`／`.bin` 镜像与全部 12 份验证报告输出至 [`hardware/e73-hhkb-corner/firmware/`](../../hardware/e73-hhkb-corner/firmware/manifest.json)。其中 `.hex` 额外将 `0x1000120C` 处的 `UICR.NFCPINS` 写为 `0xFFFFFFFE` 以释放 `P0.09`（`APLEX_EN_PIN_1`）与 `P0.10`（`PGOOD_N`）为普通 GPIO——首次烧录务必使用 `.hex`（扫描 `AIN4`、电池 `AIN3`，严禁混刷 Raytac 固件）。

---

## 2. 逐键校准、边充边用策略与空闲门控

- **60 键有界校准**：先刷入 `calibrator` `.hex`，执行 `yeti_calibrate release`，逐个按住目标键执行 `yeti_calibrate press <row> <col>`，`yeti_calibrate status`（及可选 `yeti_calibrate timing`）核验全过后再执行 `yeti_calibrate save`，随后保留末尾 `0xF0000–0xFFFFF` 分区升级 `normal` 固件。完整操作见[第 2 步：SWD 刷写与 60 键校准](../../docs/installation/02-firmware-and-calibration.zh-CN.md) · [`6σ` 算法](../../docs/testing/calibration.zh-CN.md) · [60 键坐标表](calibration-keys.csv)。
- **`USB500` 边充边用与自动 USB 优先策略**：

  | 主机 USB 状态 | BQ24074 充电控制 | 按键上报通道 |
  |---|---|---|
  | 已插入，尚未枚举配置 | 禁止充电（`USB100`，`/CE=1`） | 已连接的蓝牙槽位（若有） |
  | 已枚举接受 `500 mA` | 允许充电（`USB500`，`/CE=0`） | **自动切换为 USB 优先** |
  | USB 挂起 (Suspend) | 禁止充电，输入高阻（`1/1/1`） | ZMK 挂起处理，唤醒后恢复 USB |
  | USB 拔出 | 停止 USB 充电 | 自动切回当前蓝牙槽位 |

- **空闲模拟前端门控与稳压模式**：激活打字态按 `4 ms` 扫描，空闲满 `30 s` 切至 `30 ms` 并由 `U8`（`AFE_EN`）在帧间关断 `OPA350`（因静电容键无法唤醒 System OFF，`CONFIG_ZMK_SLEEP=n`）。E73 启用 `REG1` LDO 并关闭 `REG0` DC/DC（`0 dBm` 发射，`15–30 ms` 连接间隔请求，`200–300 ms` 可连接广播间隔）。
