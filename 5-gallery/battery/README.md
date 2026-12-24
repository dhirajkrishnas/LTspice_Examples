# How long does the battery last?

**Shows:** behavioural model, `table()`

A lithium cell as four simple parts. A capacitor holds the charge: 0 to 1 V means empty to full. `B1` looks up the cell voltage for that charge in a table. `R1` gives the instant sag under load, and `R2` with `C2` the slow part. The load sleeps most of the time and wakes up to send data.

![Schematic](img/battery.svg)

![Result](img/discharge.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Running time | 22.5 h | **21.3 h** | ±10% of hand value | ✅ |
<!-- /results -->

Average current: $10\% \times 400\ mA + 90\% \times 5\ mA = 44.5\ mA$. A 1000 mAh cell should last 22.5 hours. It stops a little earlier, because the voltage dips below 3.3 V during a pulse while 5% of the charge is still left.

**Try it:** raise `R1` to 0.5 Ω, like an old cell or a cold day. How much of the capacity becomes useless?

<details><summary>Answers</summary>

About 11% instead of 5%, and the running time falls from 21.3 to 20.0 hours. Each 400 mA pulse now loses 0.2 V in `R1`, so the cell reaches 3.3 V while it still holds more charge.

</details>

[Back to the gallery](../README.md)
