# SKY130 models for LTspice

Transistor models of the open **SkyWater SKY130** 130 nm chip process, converted so that LTspice can read them.

```
.lib ../../models/sky130/sky130_1v8.lib      1.8 V transistors and the other parts
.lib ../../models/sky130/sky130_3v3.lib      3.3 V transistors and the other parts
.param corner=1 mismatch=0
```

| Symbol | Part | Sizes |
|---|---|---|
| `nfet`, `pfet` | 1.8 V transistors | `w`, `l` in µm (at least 0.42 and 0.15) |
| `nfet5`, `pfet5` | 3.3 V transistors, up to 5 V | `w`, `l` in µm (at least 0.42 and 0.5) |
| `pnpv` | PNP, emitter 3.4 × 3.4 µm | |
| `rpoly` | poly resistor, 2000 Ω per square | `w`, `l` in µm |
| `cmim` | metal capacitor, 2 fF/µm² | `w`, `l` in µm |

All take `mult` for several in parallel. To place a symbol in your own schematic, copy the ones you need next to it.

| Parameter | Values |
|---|---|
| `corner` | 1 typical, 2 slow, 3 fast, 4 fast NMOS + slow PMOS, 5 slow NMOS + fast PMOS |
| `mismatch` | 1 gives every transistor, resistor and capacitor its own random error, drawn again for each `.step`. The PNP has none |
| `rcorner` | scales every resistor on the chip. `corner` does not change the resistors |

The library already sets `rcorner` to 1, and a second `.param` for it gives an error. Change it with a step instead: `.step param rcorner list 0.85 1 1.15`.

Corners 4 and 5 are called `sf` and `fs` in SKY130, the other way round from most processes. The descriptions above say what the models really do.

## Checked against ngspice

[scripts/check_ngspice.py](../../scripts/check_ngspice.py) builds circuits from the chip path a second time, in a different simulator (ngspice 47) with SkyWater's **original** files:

| Circuit | Quantity | LTspice, these models | ngspice, original models |
|---|---|---:|---:|
| Single NMOS, W/L = 5/0.5 | current | 106.8 µA | 106.8 µA |
| Single PMOS, W/L = 5/0.5 | current | 8.426 µA | 8.426 µA |
| Lesson 19, amplifier | gain | 39.66 dB | 39.66 dB |
| | bandwidth | 11.90 MHz | 11.90 MHz |
| Lesson 20, op-amp | gain | 73.80 dB | 73.79 dB |
| | bandwidth | 9.269 MHz | 9.266 MHz |
| | input noise at 1 kHz | 840 nV/√Hz | 840 nV/√Hz |
| Lesson 21, bandgap | output | 1.2141 V | 1.2136 V |

The PNP, resistor and capacitor are not independent in this check: both sides use the equations in `parts.lib`. LTspice does not know one parameter of the PNP, `nkf`, and ignores it. That explains the 0.5 mV in the last row: without `nkf`, ngspice gives 1.2141 V too.

## What was changed

[scripts/make_sky130.py](../../scripts/make_sky130.py) builds these files from the [original repository](https://github.com/google/skywater-pdk-libs-sky130_fd_pr) and explains each change. In short:

- sizes are converted to micrometres inside the model
- the five corner files are merged into one, with a `corner` parameter
- mismatch is one random threshold error per transistor, sized to give the same spread in current as the original equations (within about 15% in the range tested; 3.3 V transistors in strong inversion spread up to 50% more than this)
- drain and source areas default to a normal layout instead of zero
- the resistor's small voltage dependence is left out

These models are for learning and early design. **Before sending a chip to production, simulate again with the official PDK.**

## Licence

Copyright 2020 The SkyWater PDK Authors. The `.lib` files are under the [Apache License 2.0](LICENSE), like the originals.
