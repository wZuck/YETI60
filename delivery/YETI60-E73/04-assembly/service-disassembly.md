English | [Chinese](service-disassembly.zh-CN.md)

# Stage 5: Case Closure, Access Covers & Safe Disassembly

Because the mainboard headers `J2` (battery) and `J4` (USB) sit on the underside of the PCB inside the lower shell, pulling the plate/PCB deck straight up while those plugs are mated would shear the connectors or catch the harness. **M05** solves this with two removable bottom access covers (`cover-J2`, `cover-J4`), parallel-jaw extraction tools, and screw-mounted parking supports.

- **Tool fabrication**: [Parallel-Jaw Service Tool Guide](../02-mechanical/service-case-m05/tool-guide.md) (build **2** tools, one for `J2` and one for `J4`)
- **Support fabrication**: [Plug Parking Supports Guide](../02-mechanical/service-case-m05/parking-guide.md) (`J2` & `J4` carriers + rod shelves)
- **Engineering clearance proofs**: [Closed-Case Service Study](../06-validation/case-service.md)

![J2 and J4 parking supports fitted to the M05 underside](../06-validation/m05-parking-support.png)

---

## 1. Safe Disassembly (Opening a Closed Keyboard)

> [!WARNING]
> **Power Note**: Turning `SW100` OFF disables the `3.3 V` regulator, **not** battery voltage at `J2`! Always unplug the external USB cable first, use insulated tool blades (`≤0.80 mm` insulated thickness), and release **`J2` (battery) before `J4` (USB)**.

1. **Unplug USB & switch `SW100` OFF** via the underside slot with an insulated pick.
2. **Remove the top shell**: Invert the keyboard onto a soft pad protecting the keycaps (or remove the four `M3 × 5 mm` closure screws + `0.30 mm` shims from below), turn right-side up, and lift the top shell straight off.
3. **Open both underside service ports & attach carriers**:
   - Support the lower shell on an elevated open frame so tools can enter from underneath while the deck remains free above.
   - Remove the four low-head `M2 × 4 mm` cover screws, lift off `cover-J2` and `cover-J4` (with its attached right-rear footpad), and fasten the `J2` and `J4` parking carriers onto those same four `M2` cover inserts.
4. **Release & park `J2` FIRST, then `J4`**:
   - **`J2` (battery)**: Approach `SHR-03V-S` from below with Tool #1, grip the housing sides (never pull on the wires!), withdraw **`4.50 mm`** straight along **`+Y`**, lower **`0.45 mm`** toward the underside, bolt on the `J2` rod shelf (`2 × M2×5`) with the board-thickness shim (`0.270 mm` nominal for `1.60 mm` PCB), and secure the guide pins with nylon ties.
   - **`J4` (USB)**: Repeat with Tool #2 at `SHR-04V-S`, withdrawing **`4.00 mm`** straight along **`−X`**, lowering **`0.45 mm`**, and securing the `J4` rod shelf and ties.
5. **Lift the plate/PCB deck straight up (`25 mm`)**:
   - Supervise the battery bow and front USB loop to ensure smooth wire feed through the guide slots, and lift the plate + PCB assembly (with its attached `J5 ↔ J1` power bridge) straight up `25 mm` clear of the parked plugs.

---

## 2. Final Closure Sequence (Putting Everything Together)

1. **Verify open-case wiring**: Seat C5, the qualified protected pack (or inert gauge during dry-fit), and case-mounted retainers in the M05 lower shell with `J2` and `J4` covers removed and both plugs held in their parked poses on the supports.
2. **Lower the calibrated plate/PCB deck**: Lower the deck (`2.0 mm` lower and `1.2 mm` upper gaskets installed) vertically onto the lower-shell ledges without pinching any wire.
3. **Mate `J4` FIRST, then `J2`**:
   - Support Tool #2, remove the `J4` ties and shelf, raise and push `SHR-04V-S` straight into `J4` until fully seated, and remove Tool #2.
   - Repeat with Tool #1 to seat `SHR-03V-S` into `J2`, then unbolt both parking carriers.
4. **Fasten covers, close top shell & run closed-case checks**:
   - Install `cover-J2` and `cover-J4` using the four low-head `M2 × 4 mm` screws and confirm the keyboard sits level without rocking on all four SKUF feet.
   - Seat the top shell and tighten the four `M3 × 5 mm` closure screws + `0.30 mm` shims evenly.
   - Toggle `SW100` ON and complete the closed-case USB charging, BLE 2–3 m range, and 60-key checks in the [First-Article Checklist](../06-validation/first-article.md).
