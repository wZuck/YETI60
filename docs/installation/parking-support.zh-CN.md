[English](parking-support.md) | 简体中文

# M05 插头停放支架制作与使用指南

`J2` 与 `J4` 停放支架直接借用 M05 底壳检修盖螺钉孔固定在壳底，通过可拆托架托住两把[平行夹爪工具](service-tool.zh-CN.md)外露的 `Ø2 mm` 导向销，将脱开后的 `J2`、`J4` 插头稳固停放在下移 `0.45 mm` 的避让位，从而保证定位板／主板可垂直向上无干涉抬起 `25 mm`（[`m05-parking-support.json`](../../hardware/e73-hhkb-corner/audit/m05-parking-support.json) · [`m05-lift.json`](../../hardware/e73-hhkb-corner/audit/m05-lift.json)）。

![安装在 M05 底面的 J2 与 J4 插头停放支架](../../hardware/e73-hhkb-corner/audit/m05-parking-support.png)

---

## 1. 一套支架所需零件清单

| 零件名称 | 数量 | 文件与规格要求 |
|---|---:|---|
| **`J2` 固定支座与导杆托架** | 1＋1 | 支座 [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-carrier.stl)／[STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-carrier.step) ＋ 托架 [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-rod-shelf.stl)／[STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J2-rod-shelf.step) |
| **`J4` 固定支座与导杆托架** | 1＋1 | 支座 [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-carrier.stl)／[STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-carrier.step) ＋ 托架 [STL](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-rod-shelf.stl)／[STEP](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/parking-support/J4-rod-shelf.step) |
| **托架黄铜嵌件与锁紧螺钉** | 4＋4 | 向支座盲孔（`Ø3.35 × 深 3.2 mm`）冷粘 `4` 枚滚花 `M2 × 0.4`（`OD 3.2 × 2.5 mm`）嵌件；托架配 `4 × M2 × 5 mm` 螺钉 |
| **支座安装螺钉** | 4 颗 | 直接复用拆下的 4 颗低头 `M2 × 0.4 × 4 mm` 检修盖螺钉 |
| **鞍槽调高垫片与尼龙扎带** | 4＋4 | 平滑绝缘垫片（`1.44 mm` 板厚配 `0.436 mm`，**标称 `1.6062 mm` 板厚配 `0.270 mm`**，`1.76 mm` 板厚配 `0.116 mm`）＋`4` 根细扎带（带宽 `≤ 2.2 × 0.8 mm`） |

四件树脂零件均按 `mm`、`100%` 比例打印，完全后固化后精修盲孔并冷粘好 4 枚嵌件备用。

---

## 2. 停放与复装操作要点

1. 拆下两块检修盖后，**先**将 `J2`、`J4` 支座锁到底壳检修盖嵌件上，再伸入夹爪。
2. 夹住 `J2` 沿 `+Y` 退出 `4.50 mm` 并下移 `0.45 mm`，从下方垫好对应板厚绝缘垫片托上 `J2` 导杆托架，拧入两颗 `M2 × 5 mm` 螺钉并用扎带穿过鞍槽下方锁紧导杆，防止插头回弹或侧移。
3. 同样完成 `J4`（沿 `−X` 退出 `4.00 mm` 并下移 `0.45 mm`）停放固定，确认导线在理线槽内顺滑进给后垂直抬起主板 `25 mm`（详见[第 5 步](05-service-and-disassembly.zh-CN.md)）。回装时按逆序操作（先插回 `J4`，后插回 `J2`）。
