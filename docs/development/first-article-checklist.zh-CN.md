[English](first-article-checklist.md) | 简体中文

# CORNER-07 首件逐项验收总表与 60 键实测记录

请为每一台物理样机单独复制一份本验收表及 [`key-acceptance.csv`](../../delivery/YETI60-E73/06-validation/key-acceptance.csv)。测试前先登记 [`manifest.json`](../../delivery/YETI60-E73/manifest.json) 中的 PCB 与固件 SHA-256 摘要、实测板厚、C5 子板编号、电池包编号、底壳版本（标准 `M05` 或让位版）、环境温度、主机系统、数据线及仪器型号。任何自动化 CAD／CAM 报告均不可直接替代实测数据。

---

## 1. 十二阶段首件实物签收总表

| 阶段 | 实测内容与参照规程 | 合格判据 |
|---|---|---|
| **1. 板厂 CAM 审核** | 对照[PCB 与钢网下单指南](../purchasing/pcb-and-mechanical-ordering.zh-CN.md)核对工程预览与叠层：4 层铜箔、槽孔／非金属化孔、`C42`／`C48`／`D2` 地孔、`U5`／`U6` 阻焊岛，以及 `0.12 mm` 双钢网（正面 `43` 孔／背面 `234` 孔，`JP1`／`J3` 不开孔） | 板厂确认按原图及普通四层工艺生产，无未获批图形改动 |
| **2. 裸板飞针电测** | 向板厂提供包内 [`EC60-nRF52840.d356`](../../delivery/YETI60-E73/01-pcb/gerbers/EC60-nRF52840.d356)，索取 CAM 网表比对与裸板开短路测试结论 | 网表 `0` 差异、飞针电测 `0` 开短路；记录盖油过孔免测范围 |
| **3. 分步焊接与上电** | 按[第 1 步：空板焊接](../installation/01-pcb-soldering.zh-CN.md)先焊背面 `B.Paste`、再焊正面 `F.Paste` `U1`（共 75 件），完成断电测阻与 `5 V → 3.3 V` 限流上电 | 无短路、静态电流正常、`C45` 与 `J3.1` 稳定输出 `3.3 V`、无局部过热 |
| **4. SWD 烧录与枚举** | 不接电池，经 `J3` 烧录 `calibrator.hex`（[第 2 步](../installation/02-firmware-and-calibration.zh-CN.md)），断电冷启回读 `Mem32 0x00000000 2`（`200100A0 0000D25D`），经 `C5` 测试电脑枚举 | 校验通过、冷启向量一致、电脑稳定识别 `12 Mb/s` 全速设备（[USB 信号测试](usb-signal-test.zh-CN.md)） |
| **5. 台架电源与温控模拟** | 使用 `3.70 V` 双向电池模拟器与 `2.2k / 10k / 33k` NTC 测试线完整执行[台架电源测试](bench-power-test.zh-CN.md)（枚举前 `≤100 mA`、枚举后 `≤500 mA`、浪涌 `≤50 µC`、挂起 `≤2.5 mA`、`SW100` 关机慢充） | 各状态 `EN1/EN2/CE`、高低温停充恢复、弱口电流折返及 `U1 VBUS`（`4.35–5.50 V`）均合格且不掉线复位 |
| **6. 定位板试片配合** | 在 [`plate-fit-coupon.dxf`](../../delivery/YETI60-E73/02-mechanical/plate-fit-coupon.dxf) 的 `1U`、`2.25U` 与 `6U`（`95.25 mm`）孔内试装 `K01–K06` 样件（[第 4 步](../installation/04-switches-and-plate.zh-CN.md#1-不锈钢配合试片首件检验)） | 实测板厚 `1.55–1.60 mm`，卡扣牢固平贴，大键中间及两端全行程顺畅无刮擦 |
| **7. 台架 60 键校准与全测** | 装好定位板／胶碗／锥簧＋28 套支柱（`H26` 空置），采集保存 60 键后保设置升级 `normal.hex`，填写台架版[`逐键记录表`](#逐键实测记录) | 全部 60 键、Fn 层、修饰键松键顺序及大键边缘回弹均准确无连击漏码 |
| **8. 真电池包充放电验收** | 核对供方签署的[电池包询价规格](../purchasing/battery-pack-rfq.zh-CN.md)图纸（`≤85 × 43 × 4.8 mm`）、极性、独立 `10k` NTC 与 `15–43 °C` 独立硬件断充，实测完整充放电曲线 | 安全定时内正常恒压截止、温升合规、独立高低温断充有效、关机漏电达标 |
| **9. SLA 理线件首件试片** | 修整前理线件连体架并在地板试片上穿入 4 根 `≤0.65 mm` 导线试装（[理线件详解](../installation/retainers.zh-CN.md)） | 精修后薄壁均 `≥ 0.30 mm`，导线轴向推拉顺畅、侧边胶膜粘接可靠 |
| **10. 固化壳体与冷粘嵌件** | 测量后固化上下壳及两块检修盖，精修盲孔冷粘 `4×M3 + 8×M2` 嵌件，测试外部 USB-C 插头插合深度（[第 3 步](../installation/03-case-and-harness.zh-CN.md)） | 螺钉垂直顺畅入扣、检修盖齐平无干涉、USB-C 完全插到底、四贴脚垫平放不翘脚 |
| **11. M05 干试装与提板** | 装入无电 9 芯线束、临时理线件与惰性电池量规；用[夹爪](../installation/service-tool.zh-CN.md)与[停放支架](../installation/parking-support.zh-CN.md)按 `J2 → J4` 解锁停放，垂直提板 `25 mm` 并逆序复装 | 全程无卡线、硬撬、端子受力或插头回弹，多次循环顺畅 |
| **12. 合壳整机终检** | 装入合格保护电池包正式合壳；复测合壳版[`逐键记录表`](#逐键实测记录)（有线边充边打＋拔线蓝牙），并完成[2–3 m 蓝牙距离测试](ble-range-test.zh-CN.md)与温升记录 | `2 m` 与 `3 m` 四向无丢码误触断连，充电芯片与电池包温升落在允许窗口内 |

---

## 逐键实测记录

请分别在第 7 阶段（开放台架）与第 12 阶段（合壳终检）各填写一份 [`delivery/YETI60-E73/06-validation/key-acceptance.csv`](../../delivery/YETI60-E73/06-validation/key-acceptance.csv)。表中每行对应物理序号（`0–59`）、行列 `(row, col)`、PCB 电极编号及编译绑定的 ZMK HID 键码（如 `Esc` 为 `0x07/0x29`）：

1. **`usb_while_charging` 列**：确认电脑已枚举配置且电池／模拟器端充电电流为正值，在边充边用状态下通过 USB HID 逐行测试。
2. **`ble_on_battery` 列**：拔掉 USB 数据线，确认自动切至电池供电蓝牙主机后逐行测试；随后重新插回 USB 线，确认立即切回 USB 优先并恢复充电。（请使用可显示按下／抬起及修饰键位的底层 HID 抓包工具，避免输入法或普通文本框掩盖单按修饰键或通道来源。）
3. **测试动作说明（`action` 列）**：
   - `center`：键帽正中按下并松开。
   - `left_edge` / `right_edge`：`Enter`、`Left Shift` 与 `Space` 左右最外端按压回弹（须准确触发单键且不卡键）。
   - `with_fn`：按住 `Fn` 点按目标键后再松开 `Fn`。
   - `release_fn_first`（`Fn + 1 → F1`）：按住 `Fn` 再按住 `1`，**先松开 `Fn` 再松开 `1`**——报文须干净触发并释放 `F1`（`0x07/0x3A`）而不漏出数字 `1`，随后单按 `1` 正常输出基础层 `1`。
   - 另行核验 `Fn + Q..T` 槽位切换与 `Fn + 400 ms 内双击 Backspace` 单槽位清配对功能（[第 2 步](../installation/02-firmware-and-calibration.zh-CN.md#4-日常有线蓝牙切换多设备槽位与安全清配对)）。
