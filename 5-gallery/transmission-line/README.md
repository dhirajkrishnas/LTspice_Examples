# Why fast signals need a series resistor

**Shows:** `tline`, reflections

A 3.3 V clock with a 10 Ω driver travels 1.5 m of cable (10 ns, 50 Ω) to an input that draws no current. The top line has nothing added. The bottom line has a 40 Ω resistor at the source, so that driver and resistor together match the cable.

![Schematic](img/transmission-line.svg)

![Result](img/edges.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Peak voltage without the resistor | 5.5 V | **5.55 V** | ±4% of hand value | ✅ |
| Peak voltage with the resistor | 3.3 V | **3.3 V** | ±2% of hand value | ✅ |
<!-- /results -->

Without the resistor the edge arrives at $3.3 \times \frac{50}{60} = 2.75$ V, **doubles** at the open end to 5.5 V, and then bounces back and forth. Real 3.3 V inputs do not like that. With the resistor there is one clean step.

**Try it:** set `Td` to 0.5 ns, about 7 cm of circuit board. When does the ringing stop to matter? (Clue: compare with the 1 ns edge.)

[Back to the gallery](../README.md)
