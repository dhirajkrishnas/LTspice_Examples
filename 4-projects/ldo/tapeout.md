# From this schematic to a real chip

Nobody has manufactured this regulator yet. This page lists what is missing, so that you, or a team, could do it.

## Why it could be done

[Tiny Tapeout](https://tinytapeout.com) puts hundreds of small designs from different people on one chip, and accepts analog designs in SKY130. The regulator was specified around its [analog rules](https://tinytapeout.com/specs/analog/):

| Rule (checked December 2026) | This design |
|---|---|
| Up to about 4 mA per analog pin | 4 mA maximum load |
| Pin path below 500 Ω and about 5 pF | stable without an output capacitor, up to 20 pF |
| 3.3 V supply available on request | built from 3.3 V transistors |
| Smallest analog area: 2 tiles, about 160 × 225 µm | estimated below: about a third of that |
| Top metal is reserved | capacitors and wiring use metal 4 and below |

Prices, dates and rules change with every run. Check the site before you plan anything.

## Area estimate

| Item | Area |
|---|---:|
| Transistor gates, all together | about 1500 µm² |
| With spacing, wells and wiring (× 4) | about 6000 µm² |
| Capacitors `X19` and `X30` | 4600 µm² |
| Resistors, with spacing | about 1500 µm² |
| **Total** | **about 12 000 µm²** of 36 000 µm² |

This is a rule-of-thumb estimate, not a layout.

## What is left to do

1. **Redraw the schematic** in [Xschem](https://xschem.sourceforge.io) with the SKY130 symbols. Names and sizes are the same as here (`w`, `l` in µm). Only `mult`, the number of transistors in parallel, is called `m` there.
2. **Simulate again in [ngspice](https://ngspice.sourceforge.io)** with the official models. Four circuits of this repo were already compared this way: [results](../../models/sky130/README.md#checked-against-ngspice).
3. **Layout** in [Magic](http://opencircuitdesign.com/magic/) or [KLayout](https://www.klayout.de). In order of importance:
   - `X7`/`X8` and `X5`/`X6`: common centroid, with dummy devices. They set the accuracy.
   - `X15`: eight PNPs around `X14`, as a 3 × 3 block.
   - `X17`/`X18` and `X31`/`X32`: equal unit resistors, side by side.
   - `X28`: wide metal for 4 mA, about 1 mA per µm of width as a first limit.
   - Connect the divider directly at the output pin.
4. **DRC and LVS** (design rules, and layout equals schematic).
5. **Extract** the wiring capacitance and run every simulation in this folder again.
6. **Add test access**: bring `vref` to a second pin. Without it you cannot tell a bad reference from a bad amplifier.

## Measuring it

| Test | Instrument | Compare with |
|---|---|---|
| Output against supply, 0 to 3.6 V | bench supply, multimeter | `supply.asc` |
| Output against load, 0 to 4 mA | potentiometer, multimeter | `ldo.asc` |
| Load step | transistor and 470 Ω, oscilloscope with a 10× probe | `ldo.asc`, with the probe's capacitance added |
| Short circuit | multimeter | `short-circuit.asc` |
| Temperature | hair dryer and freezer spray, thermocouple | `accuracy-corners.asc` |
