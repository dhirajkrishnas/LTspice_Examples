# A temperature sensor for 10 cents

**Shows:** `.step temp`, `.tf`, a resistor with a formula

A thermistor is a resistor that falls as it warms up. `R1` has the formula from its datasheet as its value, and `.step temp` runs the circuit at every temperature from -20 to 100 °C.

![Schematic](img/temperature-sensor.svg)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Output at 25 °C | 1.65 V | **1.65 V** | ±1% of hand value | ✅ |
| Output at 0 °C | 2.54 V | **2.54 V** | ±1% of hand value | ✅ |
| Output resistance at 25 °C | 5 kΩ | **5 kΩ** | ±1% of hand value | ✅ |
| Output resistance at 0 °C | 7.71 kΩ | **7.71 kΩ** | ±1% of hand value | ✅ |
<!-- /results -->

`.tf` is the quickest analysis there is. In one step it gives the small-signal gain, the input resistance and the output resistance. Here the output resistance is $R_1 \parallel R_2$. It tells you what you may connect: an ADC input that needs less than 10 kΩ is safe at 25 °C, but not at -20 °C.

![Against temperature](img/temperature.png)

**Try it:** lower `R2` to 1k. The sensor now works best at a different temperature. Which one?

[Back to the gallery](../README.md)
