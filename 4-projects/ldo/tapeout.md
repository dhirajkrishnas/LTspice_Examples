# From this schematic to a real chip

Nobody has manufactured this regulator yet. This page lists what is missing, so that you, or a team, could do it.

## Why it could be done

[Tiny Tapeout](https://tinytapeout.com) puts hundreds of small designs from different people on one chip, and accepts analog designs in SKY130. The regulator was specified around its [analog rules](https://tinytapeout.com/specs/analog/):

| Rule (checked December 2026) | This design |
|---|---|
| Up to 4 mA per analog pin | 4 mA maximum load |
| Pin path below 500 Ω and about 5 pF | stable without an output capacitor, up to 20 pF |
| 3.3 V supply available, with its own template | built from 3.3 V transistors |
| Smallest analog area: 2 tiles, about 160 × 225 µm, slightly narrower with 3.3 V | estimated below: a bit more than a third of that |
| Top metal is reserved | capacitors and wiring use metal 4 and below |

**The pin path limits the load test.** A path of 500 Ω loses 2 V at 4 mA. Even a short circuit at the pin then draws only 3.6 mA. So the full load belongs on the chip: a load resistor with an NMOS switch, driven by a digital input.

Prices, dates and rules change with every run. Check the site before you plan anything.

## Area estimate

| Item | Area |
|---|---:|
| Transistor gates, all together | about 1500 µm² |
| With spacing, wells and wiring (× 4) | about 6000 µm² |
| Capacitors `X19` and `X30` | 4600 µm² |
| Resistors, with spacing | about 1500 µm² |
| Ten PNPs, with spacing | about 1000 µm² |
| **Total** | **about 13 000 µm²** of 36 000 µm² |

This is a rule-of-thumb estimate, not a layout.

## What is left to do

1. **Redraw the schematic** in [Xschem](https://xschem.sourceforge.io) with the SKY130 symbols. The sizes are the same numbers in µm. Width and length are written `W` and `L` there, and `mult` has the same name.
2. **Simulate again in [ngspice](https://ngspice.sourceforge.io)** with the official models. Four circuits of this repo were already compared this way: [results](../../models/sky130/README.md#checked-against-ngspice).
3. **Layout** in [Magic](http://opencircuitdesign.com/magic/) or [KLayout](https://www.klayout.de). In order of importance:
   - `X7`/`X8` and `X5`/`X6`: common centroid, with dummy devices. They set the accuracy.
   - `X15`: eight PNPs around `X14`, as a 3 × 3 block, with `X16` next to it.
   - `X17`/`X18` and `X31`/`X32`: equal unit resistors, side by side.
   - `X28`: wide metal for 4 mA, about 1 mA per µm of width as a first limit.
   - Connect the divider directly at the output pin.
4. **DRC and LVS** (design rules, and layout equals schematic).
5. **Extract** the wiring capacitance and run every simulation in this folder again.
6. **Add test access**: bring `vref` to a second pin. Without it you cannot tell a bad reference from a bad amplifier. Add the load switch from above, so that the output pin only measures and carries no current.

## Measuring it

| Test | Instrument | Compare with |
|---|---|---|
| Output against supply, up to 3.6 V | bench supply, multimeter. First check which range the board and the other circuits on that supply allow | `supply.asc` |
| Output against load, 0 and 4 mA | load switch on the chip, multimeter | `ldo.asc` |
| Load step | the same switch, oscilloscope with a 10× probe | `ldo.asc`, with the pin path and the probe's capacitance added |
| Current limit | not through a pin: 10 mA is above the 4 mA limit | `short-circuit.asc` |
| Temperature | hair dryer and freezer spray, thermocouple | `accuracy-corners.asc` |
