# A temperature sensor for 10 cents

**Shows:** `.step temp`, `.tf`, a resistor with a formula

A thermistor is a resistor whose resistance falls as it warms up. `R1` has the formula from its datasheet as its value, and `.step temp` runs the circuit from -20 to 100 °C in steps of 5 °C.

![Schematic](img/temperature-sensor.svg)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Output at 25 °C | 1.65 V | **1.65 V** | ±1% of hand value | ✅ |
| Output at 0 °C | 2.54 V | **2.54 V** | ±1% of hand value | ✅ |
| Output resistance at 25 °C | 5 kΩ | **5 kΩ** | ±1% of hand value | ✅ |
| Output resistance at 0 °C | 7.71 kΩ | **7.71 kΩ** | ±1% of hand value | ✅ |
<!-- /results -->

`.tf` is a quick analysis for DC. In one step it gives the small-signal gain, the input resistance and the output resistance. Here the output resistance is $R_1 \parallel R_2$. It tells you what you may connect: an ADC input that wants a source below 8 kΩ is happy at 25 °C, but not at -20 °C, where this is 9.1 kΩ.

![Against temperature](img/temperature.png)

**Try it:** lower `R2` to 1k. The sensor now works best (most volts per degree) at a different temperature. Which one?

<details><summary>Answers</summary>

At about 76 °C, where the output falls by 26 mV per degree. With 10k the best point is about 18 °C, with 37 mV per degree. The best point is a little below the temperature where `R1` and `R2` are equal (88 °C and 25 °C).

</details>

[Back to the gallery](../README.md)
