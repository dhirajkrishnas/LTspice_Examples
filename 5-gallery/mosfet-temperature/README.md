# How hot does the MOSFET get?

**Shows:** `SOAtherm-NMOS`, thermal simulation

Plugging a board into a live 48 V supply must not draw a huge current into its empty capacitors. A MOSFET turns on slowly instead. But while it does, it carries current **and** voltage, and it heats up in milliseconds. `U1` is a thermal model that comes with LTspice. Its pin `Tj` is the temperature of the silicon, 1 V per °C.

![Schematic](img/mosfet-temperature.svg)

![Result](img/temperature.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Hottest silicon temperature | – | **54.1 °C** | at most 150 °C | ✅ |
| Heat in the MOSFET | 253 mJ | **253 mJ** | ±5% of hand value | ✅ |
| Peak inrush current | 2.64 A | **2.64 A** | ±5% of hand value | ✅ |
<!-- /results -->

The output follows the gate at 60 V / 5 ms = 12 V/ms, so the current is $C \cdot dV/dt = 2.64$ A. The capacitor holds $\frac{1}{2}CV^2 = 253$ mJ when it is full, and the MOSFET turns the same amount of energy into heat, however slowly you charge it. Slower is still better: the heat has time to spread.

**Try it:** make `C1` ten times larger. Is the MOSFET still below 175 °C, the limit in its datasheet? Then slow the ramp of `V2` (the `5m`) and make `.tran` longer to match. Which ramp keeps it below 150 °C?

<details><summary>Answers</summary>

No: the current is ten times larger and the silicon reaches 204 °C. A ramp of 20 ms brings it down to 125 °C, and 50 ms to 88 °C. The energy is the same 2.5 J each time, but the heat has more time to spread.

</details>

[Back to the gallery](../README.md)
