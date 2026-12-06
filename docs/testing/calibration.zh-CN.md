[English](calibration.md) | 简体中文

# 6σ 有界逐键静电容校准算法规范

本文档定义 [`firmware/yeti60/calibration.c`](../../firmware/yeti60/calibration.c) 所实现的整数 `6σ` 保护带阈值计算与异常剔除规则，已由 [`tests/yeti60/calibration.c`](../../tests/yeti60/calibration.c) 在主机 ASan／UBSan 下验证（[CORNER-07 测试证据](../../hardware/e73-hhkb-corner/firmware/calibration.json)）。实机 SWD 烧录与串口逐键校准步骤请见[第 2 步：固件刷写与 60 键校准](../installation/02-firmware-and-calibration.zh-CN.md)。

---

## 1. 采样与持久化契约摘要

1. 装齐不锈钢定位板、45g 硅胶碗、60 根锥簧及绝缘支柱（`4.60 mm` 标称堆叠）后再开始采样。
2. 打开校准固件的 USB CDC 串口（`115200 8N1`），全部松开按键发送 `yeti_calibrate release`（采集 `128` 帧；重跑 `release` 会清空已采集的按下数据）。
3. 对照 [`firmware/target/calibration-keys.csv`](../../firmware/target/calibration-keys.csv)（[Raytac 键表](../../variants/raytac/firmware/target/calibration-keys.csv)）中的 **60 个有效键位**，**先按到底保持不动**再发送 `yeti_calibrate press ROW COL`（采集 `128` 点；不带坐标的旧 `press` 命令直接拒绝），其余 15 个空置矩阵位屏蔽不采。
4. 用 `yeti_calibrate status` 检查全部 60 键有效（并可用 `yeti_calibrate timing` 查看 SAADC 采样时序诊断计数）后，执行 `yeti_calibrate save` 将带 CRC32 的 `308` 字节校准记录写入 NVS（`0xF0000–0xFFFFF`）。
5. 保留 `0xF0000–0xFFFFF` 设置区升级同批次 `normal` 固件。校准版本指纹同时绑定引脚契约、设备树、原生 PCB 字节、扫描时序与算法，任一变动均要求重新校准；严禁跨键盘拷贝校准记录。

---

## 2. 保护带阈值公式与拒绝条件

每种状态要求 `≥ 64` 个有标签样本（目标机默认采 `128` 个）。凡出现 `≥ 4090` 饱和码、松开至按下净跨度 `< 32` ADC 码，或扣除 `6σ` 保护带后可用窗口 `< 4` 码，均采用 64 位整数方差累积计算予以拒绝：

```text
sigma  = ceil(sqrt(ceil(sample_variance)))
G      = max(6 * sigma_released, 6 * sigma_pressed, 1 code)
bottom = released_max + G + 1
top    = pressed_min  - G - 1
要求:   pressed_min - released_max >= 32  且  top - bottom >= 4
low    = bottom + floor(0.35 * (top - bottom))
high   = bottom + floor(0.65 * (top - bottom))
```

上式严格保证 `released_max + G < low < high < pressed_min - G`。整机在 USB 充电与蓝牙电池供电两种工况下的抗扰表现须按[首件逐项验收表](../development/first-article-checklist.zh-CN.md)实测确认。
