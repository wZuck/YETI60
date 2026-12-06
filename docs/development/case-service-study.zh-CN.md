[English](case-service-study.md) | 简体中文

# E73 关壳拆装、导线进给与 25 mm 垂直抬升干涉研究

本文档说明 **M05** 底部双检修窗（`cover-J2`、`cover-J4`）、平行夹爪工具与插头停放支架的工程推导依据，并汇总在 `1.44`、`1.6062` 与 `1.76 mm` 三档板厚下的连续三维运动包络证明。动手拆装与合壳步骤详见[第 5 步：整机合壳与安全拆机](../installation/05-service-and-disassembly.zh-CN.md)。

- **绑定运动学验证数据**：[`service-motion.json`](../../hardware/e73-hhkb-corner/audit/service-motion.json) · [`service-leads.json`](../../hardware/e73-hhkb-corner/audit/service-leads.json) · [`service-reference.json`](../../hardware/e73-hhkb-corner/audit/service-reference.json) · [`m05-lift.json`](../../hardware/e73-hhkb-corner/audit/m05-lift.json) · [`m05-usb-retainer-recess.json`](../../delivery/YETI60-E73/06-validation/m05-usb-retainer-recess.json)

![就位态与停放态下的电池引线弓形及前部 USB 线环俯视图](../../hardware/e73-hhkb-corner/audit/service-lead-paths.zh-CN.png)

---

## 1. 决定 M05 检修架构的四项核心几何结论

1. **上方直探路径被主板完全遮挡**：取下上壳后，若用 `2 × 2 mm` 直工具从上方探向 `J2` 或 `J4` 出线端，会与主板产生 `5.76–7.04 mm³` 实体干涉，证明必须从底壳下方开口操作。
2. **电源桥从上方跨过 USB 线消除提板挂线**：在 `X ≈ 193 mm` 交叉处让 `J5 ↔ J1` 电源桥走于 USB 线束**上方**，可避免随主板抬升的电源线兜挂底壳上的 `USB D+`（在 `0–25 mm` 连续抬升全行程内，14 对动静导线组合经区间数学证明均保持 `≥ 0.15 mm` 净距）。
3. **受控拔出顺序（先 `J2` 后 `J4`）＋下沉 `0.45 mm` 停放**：
   - 将 `J2` 沿 `+Y` 平退 **`4.50 mm`**、`J4` 沿 `−X` 平退 **`4.00 mm`** 后各向底面下移 **`0.45 mm`** 固定在[停放支架](../installation/parking-support.zh-CN.md)上，可与上提内胆保持 **`> 0.50 mm`** 净距。
   - 拔插过程中，电池三线在 `BAT-R1`／`BAT-R2`（`X = 162.6 → 186/189 mm`）前形成弹性弓形，前部 USB 线环产生最多 `2 mm` 挠度。在全部 **7 个关键姿态**（`seated`、`J2-halfway`、`J2-axial-end`、`J2-parked`、`J4-halfway`、`J4-axial-end`、`both-parked`）下，自由线长变化 `< 0.06 mm`、USB 差分线几何偏斜 `< 0.005 mm`、静态弯曲半径 `≥ 4.0 mm`，配合 M05 让位底壳前延沉槽后最小残余空气间隙 **`≥ 0.150 mm`**。
4. **定位板与内胆 25 mm 垂直脱出包络**：
   - 计入公差外扩的不锈钢定位板外轮廓在 `25 mm` 垂直抬升全程距底壳内壁最小净距 **`0.188 mm`**（`service-reference.json`）。
   - 122 个随板运动刚体包络与 58 对随动电源线相对于 22 个底壳固定刚体及 7 根静止导线全程净距 **`≥ 0.150 mm`**（最紧刚体净距位于 `1.76 mm` 极限厚板处，为 `0.174 mm`）。

---

## 2. 仍需样机实物验证的边界

CAD 连续区间证明限定于刚体公差包络与理想导线中心管模型；SH 端子实测拔插力、导线穿过聚酰亚胺胶膜槽时的真实滑动摩擦、夹爪防滑夹持力及多次拆装寿命仍须在首件样机上按[首件逐项验收表](first-article-checklist.zh-CN.md)实测确认。
