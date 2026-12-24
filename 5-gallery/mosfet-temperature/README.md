# How hot does the MOSFET get?

**Shows:** `SOAtherm-NMOS`, thermal simulation

Plugging a board into a live 48 V supply must not draw a huge current into its empty capacitors. A MOSFET turns on slowly instead. But while it does, it carries current **and** voltage, and it heats up in milliseconds. `U1` is a thermal model that comes with LTspice. Its pin `Tj` is the temperature of the silicon, 1 V per °C.

![Schematic](img/mosfet-temperature.svg)

![Result](img/temperature.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Hottest silicon temperature | – | **54.1 °C** | at most 150 °C | ✅ |
| Heat in the MOSFET | 250 mJ | **253 mJ** | ±15% of hand value | ✅ |
| Peak inrush current | 2.6 A | **2.64 A** | ±20% of hand value | ✅ |
<!-- /results -->

The output follows the gate at 12 V/ms, so the current is $C \cdot dV/dt = 2.6$ A. The capacitor holds $\frac{1}{2}CV^2 = 0.25$ J when it is full, and the MOSFET turns the same amount of energy into heat, however slowly you charge it. Slower is still better: the heat has time to spread.

**Try it:** make `C1` ten times larger. Is the MOSFET still below its limit of 150 °C? Then slow the ramp of `V2`.

[Back to the gallery](../README.md)
