[English](service-tool.md) | 简体中文

# M05 平行夹爪拔插工具制作指南

平行夹爪工具经 M05 底壳检修开口伸入，从两侧平行夹持 `SHR-03V-S`（`J2`）与 `SHR-04V-S`（`J4`）胶壳靠近出线端的外壁，避免直接拉拽细导线（[JST SH 图纸](https://www.jst.com/wp-content/uploads/2025/06/eSH.pdf) · [JST 拔插注意事项](https://www.jst-mfg.com/product/pdf/eng/handling_e.pdf)）。每把键盘拆装时需同时稳固两个插头，请制作 **2 把完整工具**配合[停放支架](parking-support.zh-CN.md)使用。

![J2 工位处的夹片轮廓与对向夹柄示意图](../../hardware/e73-hhkb-corner/audit/m05-tool-drawing.zh-CN.png)

---

## 1. 单把工具用料清单（整机需备 2 把，请乘 2）

| 零件名称 | 单把用量 | 加工文件与规格要求 |
|---|---:|---|
| **打印夹柄** | 2 件 | [`parallel-grip.stl`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/tool/parallel-grip.stl) ／ [`parallel-grip.step`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/tool/parallel-grip.step) —— 韧性绝缘 SLA 树脂，`100%` 比例（`mm`） |
| **不锈钢夹片** | 2 片 | [`blade-06mm-profile.dxf`](../../hardware/e73-hhkb-corner/mechanical/service-case-m05/tool/blade-06mm-profile.dxf) —— `0.60 mm` 弹性不锈钢薄板，全周倒钝去毛刺 |
| **夹片绝缘层** | 适量 | 所有伸入壳内的金属段须牢固包覆薄绝缘膜；**包覆后夹片总厚度 `≤ 0.80 mm`** |
| **平行导向销** | 2 根 | `Ø2 × 25 mm` 圆柱直销（一端固持于固定夹柄，另一端与活动夹柄顺滑配合） |
| **夹片固定螺钉** | 4 套 | 低头 `M2 × 8 mm` 螺钉与螺母（螺头藏于两夹柄间隙内且夹紧时不互碰） |
| **手拧锁紧螺钉** | 1 套 | `M3 × 25 mm` 螺钉、螺母与垫圈，装于下方中央通孔用于微调夹紧力 |

---

## 2. 组装与无电试配检查

1. 将第二件相同打印夹柄绕竖直轴旋转 `180°` 使刀槽相对，等高锁紧两片包好绝缘的不锈钢夹片，穿入两侧 `Ø2 × 25 mm` 导向销与中央 `M3 × 25 mm` 调节螺钉，确认开合顺滑无偏摆。
2. 先在壳外用备用 `SHR-03V-S`／`SHR-04V-S` 插接件测试夹持摩擦力，确认能平稳拔出胶壳且不打滑、不啃伤胶壳或刮伤导线绝缘皮。
3. 在装有惰性电池量规与无电线束的 M05 底壳上，实测 `J2` 沿 `+Y` 直退 `4.50 mm`、`J4` 沿 `−X` 直退 `4.00 mm` 及下沉 `0.45 mm` 全程与壳体无干涉（[CAD 行程核验数据](../../hardware/e73-hhkb-corner/audit/m05-tool.json)）。
