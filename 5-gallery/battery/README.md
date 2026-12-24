# How long does the battery last?

**Shows:** behavioural model, `table()`

A lithium cell as four simple parts. A capacitor holds the charge: 0 to 1 V means empty to full. `B1` looks up the cell voltage for that charge in a table. `R1`, `R2` and `C2` give the slow sag under load. The load sleeps most of the time and wakes up to send data.

![Schematic](img/battery.svg)

![Result](img/discharge.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Running time | 22.5 h | **21.3 h** | ±10% of hand value | ✅ |
<!-- /results -->

Average current: $10\% \times 400\ mA + 90\% \times 5\ mA = 44.5\ mA$. A 1000 mAh cell should last 22.5 hours. It stops a little earlier, because the voltage dips below 3.3 V during a pulse while there is still charge left.

**Try it:** raise `R1` to 0.5 Ω, like an old cell or a cold day. How much of the capacity becomes useless?

[Back to the gallery](../README.md)
