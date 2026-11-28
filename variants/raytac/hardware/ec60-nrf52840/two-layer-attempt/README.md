English | [Chinese](README.zh-CN.md)

# Raytac two-layer attempt

**Status: failed feasibility experiment. Do not fabricate or treat this board as a replacement for the four-layer design.**

The candidate [EC60-nRF52840-2L-attempt.kicad_pcb](EC60-nRF52840-2L-attempt.kicad_pcb) uses only `F.Cu` and `B.Cu`. It was produced from the current four-layer Raytac board by:

1. moving non-conflicting `In1.Cu` and `In2.Cu` tracks to the outer layers;
2. removing migrated tracks that crossed or shorted existing outer-layer tracks;
3. removing orphaned tracks and vias;
4. changing the stack to two copper layers and adding a two-sided GND zone.

The resulting experiment is not routable with the current placement:

| Check | Result |
|---|---|
| Source four-layer routing | 1,066 `F.Cu`, 1,693 `B.Cu`, 1,011 `In1.Cu` and 669 `In2.Cu` segments |
| Direct inner-layer migration | Large numbers of clearance, short and crossing errors |
| Cleaned candidate | About 142 unconnected items, 18 dangling tracks and 2 solder-mask bridges remain |
| Production status | Failed; no fabrication package generated |

## Electrical problem

The four-layer stack places `In1.Cu` only **0.2104 mm** below the sensing surface. The current capacitance and calibration depend on that distance. A standard 1.6 mm two-layer board places the opposite copper about **1.53 mm** away, changing the sensing geometry by roughly seven times before considering copper coverage.

Making a very thin two-layer board could reduce the electrical change, but it would create a new mechanical and durability design that is not compatible with the current 1.6 mm assembly.

## Conclusion

Two layers are not a drop-in manufacturing option for the Raytac board. A real conversion requires a new placement and routing pass, a new sensing-stack design, and complete EC calibration, DRC, RF, USB and mechanical acceptance. Keep the four-layer board as the working design.
