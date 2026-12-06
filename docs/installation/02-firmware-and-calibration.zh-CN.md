[English](02-firmware-and-calibration.md) | 简体中文

# 第 2 步：SWD 固件刷写、60 键校准与蓝牙日常操作

本文档说明如何通过背面 `J3` SWD 触点刷入预编译 **CORNER-07** 固件、完成 60 键有界静电容校准、在不擦除校准数据的前提下升级正式固件，以及日常 USB／蓝牙切换与单槽位清配对操作。（如需从 C／ZMK 源码重新编译固件，请参阅[开发与工程指南](../development/README.zh-CN.md#3-从源码重编译固件与运行主机测试)。）

- **固件哈希清单**：[`hardware/e73-hhkb-corner/firmware/manifest.json`](../../hardware/e73-hhkb-corner/firmware/manifest.json)（交付包内对应 `05-firmware/manifest.json`）
- **第一步刷入（校准固件 HEX）**：[`hardware/e73-hhkb-corner/firmware/releases/calibrator/yeti60-e73.hex`](../../hardware/e73-hhkb-corner/firmware/releases/calibrator/yeti60-e73.hex)
- **第二步升级（日常正式固件 HEX）**：[`hardware/e73-hhkb-corner/firmware/releases/normal/yeti60-e73.hex`](../../hardware/e73-hhkb-corner/firmware/releases/normal/yeti60-e73.hex)

> [!WARNING]
> **首次烧录必须使用 `.hex`（切勿直接刷 `.bin`）**：本工程应用从地址 `0x00000000` 直接启动（无 USB UF2 引导器），且 `.hex` 额外包含 `UICR.NFCPINS`（`0x1000120C = 0xFFFFFFFE`）配置记录，用于将 `P0.09`（`APLEX_EN_PIN_1` 多路开关使能）与 `P0.10`（`PGOOD_N`）从默认 NFC 天线脚释放为普通 GPIO。切勿混刷 Raytac 版固件。

---

## 1. J3 SWD 针脚核对与首次刷入校准固件

1. **核对 `J3` 6 触点针序与供电**：
   - 安装 [SEGGER J-Link Commander](https://kb.segger.com/J-Link_Commander)，使用支持 `3.3 V` 电平的 J-Link 调试器。
   - 保持真实锂电池**断开**。通过单一已验证的供电路径给主板上电（拨开 `SW100`），实测 `J3.1` 为 `3.3 V`（`J3.1` 仅为 `VTref` 电平参考输入，**严禁**由调试器反向供电或同时并接两路 `5 V` 电源！）。
   - **主板背面 `J3` 触点定义**：`1 = VTref (3.3 V)`、`2 = SWDIO`、`3 = GND`、`4 = SWDCLK`、`5 = RESET_N`、`6 = GND`（方向对照 [12 步焊接教程第 10 步](../assembly/e73-corner/soldering.zh-CN.html#step-10)）。
2. **烧录 `calibrator/yeti60-e73.hex`**：
   在 `hardware/e73-hhkb-corner/firmware/`（或交付包 `delivery/YETI60-E73/05-firmware/`）目录下打开终端运行（Windows 为 `JLink.exe`）：

   ```sh
   JLinkExe -device nRF52840_xxAA -if SWD -speed 1000 -autoconnect 1
   ```

   在 `J-Link>` 提示符下依次输入：

   ```text
   r
   h
   loadfile releases/calibrator/yeti60-e73.hex
   r
   g
   q
   ```

3. **断电冷启动回读校验**：
   - 取下探针并彻底断开主板供电，重新上电让校准固件完成一次冷启动。
   - 重新连接 J-Link 运行 `Mem32 0x00000000 2`（期间若弹出解锁／擦除提示请一律拒绝），确认前两个 32 位字为 `200100A0 0000D25D`，随后输入 `g` 与 `q` 退出。
   - *(注：对于全新出厂带 `APPROTECT` 锁保护的 nRF52840 Fxx+ 芯片，仅在首次烧录或冷启回读报访问保护时按 [Nordic `nrfutil device recover` 指南](https://docs.nordicsemi.com/r/bundle/nrfutil/page/nrfutil-device/guides/programming_recovery.html/recovering-nrf52-nrf54l-and-nrf91-series-devices)执行**一次**全片解锁并重刷 `calibrator.hex`；完成校准后严禁执行 `recover`，否则会清空 `0xF0000–0xFFFFF` 设置区！)*

---

## 2. 装好静电容机构并完成 60 键逐键校准

用手指直接触碰裸铜焊盘**不能**代表真实键程电容。请先在绝缘垫高支架上装好 `1.60 mm` 钢定位板、60 套 NiZ 轴座滑块、45g 硅胶碗、60 根锥簧及 28 套绝缘支柱（详见[第 4 步：轴体与定位板组装](04-switches-and-plate.zh-CN.md)）。

1. 拔除任何外部台架稳压源，用支持数据的 USB 线将键盘（`C5`）连接电脑。
2. 准备另一把键盘输入命令，用串口终端（`115200 8N1`，无流控）打开校准固件枚举出的 USB CDC 串口，对照 [60 键行列坐标表](../assembly/e73-corner/calibration-keys.csv)与下图操作：

   ![60 键十进制 row,col 校准坐标图](../assembly/e73-corner/images/calibration.zh-CN.svg)

3. **采集全松开基线（128 帧）**：双手离开键盘确保全部按键处于自然松开状态，发送：

   ```text
   yeti_calibrate release
   ```

   等待终端提示 `128` 帧采集完成（重新执行 `release` 会清空此前已采集的按下数据）。
4. **逐键采集全部 60 个有效键位（十进制 `row col`）**：
   - **先按到底并保持按住**目标键帽，再发送对应坐标命令（例如左上角 `Esc` 为 `0,0`）：

     ```text
     yeti_calibrate press 0 0
     ```

   - 保持按到底直至终端打印 `128` 次采样完成提示后再松手；依次完成全部 60 个有效键位（大键正常按压键帽即可，两侧共 6 个卫星轴假轴无感应弹簧）。
5. **检查 `6σ` 裕量、采样时序并写入闪存**：
   - 发送 `yeti_calibrate status` 查看每键采样数、松开／按下极值与 `6σ` 保护带是否全部合格（[算法规则](../testing/calibration.zh-CN.md)），并可用 `yeti_calibrate timing` 查看 SAADC 扫描脉冲至采样计数统计；若有未通过键位，可单独重测该键 `yeti_calibrate press <row> <col>`。
   - 确认全部 60 键合格后，将带 CRC32 校验的 `308` 字节校准记录保存至 NVS（`0xF0000–0xFFFFF`）：

     ```text
     yeti_calibrate save
     ```

---

## 3. 保留校准数据升级为日常正式固件

> [!CAUTION]
> `nrfutil device program` 默认执行**全片擦除**，会抹掉刚保存的校准阈值与蓝牙配对记录！请务必按下方流程使用 `prepare-normal-update.py` 并指定 `ERASE_RANGES_TOUCHED_BY_FIRMWARE` 局部擦写参数。

在 `delivery/YETI60-E73/05-firmware/` 目录下（或仓库根目录调用 `scripts/prepare_e73_normal_update.py`），先关闭 J-Link Commander 以释放探针，依次执行（[`nrfutil` 安装说明](https://docs.nordicsemi.com/r/bundle/nrfutil/page/guides/installing_commands.html/installing-latest-commands)）：

```sh
nrfutil install device
nrfutil device list
PROBE=123456789   # 替换为你的 J-Link 序列号

# 1. 生成仅含 < 0xF0000 应用区的升级包，并备份校准设置区
python3 prepare-normal-update.py prepare yeti60-e73-update.hex
nrfutil device read --serial-number "$PROBE" --address 0x1000120C --bytes 4
nrfutil device read --serial-number "$PROBE" --address 0xF0000 --bytes 65536 --to-file settings-before.hex
python3 prepare-normal-update.py check-settings settings-before.hex

# 2. 仅擦写应用区扇区烧录正式固件，随后回读比对设置区未被改动
nrfutil device program --serial-number "$PROBE" --firmware yeti60-e73-update.hex \
  --options chip_erase_mode=ERASE_RANGES_TOUCHED_BY_FIRMWARE,verify=VERIFY_READ,reset=RESET_NONE
nrfutil device read --serial-number "$PROBE" --address 0xF0000 --bytes 65536 --to-file settings-after.hex
python3 prepare-normal-update.py compare-settings settings-before.hex settings-after.hex

# 3. 确认输出 same_settings == true 后复位启动正式固件
nrfutil device reset --serial-number "$PROBE"
```

*(请妥善本地保管 `settings-before.hex`，其中包含校准数据及蓝牙配对密钥，切勿上传公开仓库。日后凡更换胶碗、锥簧、轴座、定位板厚度或校准指纹版本，均须重新采集 60 键。)*

---

## 4. 日常有线／蓝牙切换、多设备槽位与安全清配对

- **插入 USB 自动优先＋边充边用**：插入电脑数据口并完成枚举后，固件自动开启 `USB500` 充电并强制优先走 USB HID 发送按键；拔下数据线后自动切回当前蓝牙槽位（仅充电头不会枚举为 USB 主机）。
- **空闲自动门控省电**：打字激活态以 `4 ms`（`250 Hz`）扫描；无按键保持满 `30 s` 后切入 `30 ms` 空闲扫描并通过 `U8`（`AFE_EN`）在帧间关断 `OPA350` 模拟前端，首个按键边沿立即恢复 `4 ms` 扫描。
- **切换 5 个蓝牙设备槽位（`0–4`）**：按住右下角 **`Fn`**（`ROW3/COL14`），点按 **`Q`**、**`W`**、**`E`**、**`R`** 或 **`T`**。
- **防误触单槽位清配对**：先切到目标蓝牙槽位（`Fn + Q..T`），再按住 **`Fn`** 并在 **`400 ms` 内连续双击 `Backspace`**，即可仅清除当前选中槽位的配对绑定（单击或长按 `Fn + Backspace` 均不会误清配对，其余蓝牙槽位及 60 键校准数据完整保留）。
