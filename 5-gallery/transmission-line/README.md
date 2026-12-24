# Why fast signals need a series resistor

**Shows:** `tline`, reflections

A 3.3 V clock with a 10 Ω driver travels 2 m of cable (10 ns, 50 Ω) to an input that draws no current. The top line has nothing added. The bottom line has an extra 40 Ω resistor at the source, so that driver and resistor together match the cable. In the schematic `R1` is the driver alone, and `R2` is both in one part: 10 + 40 = 50 Ω.

![Schematic](img/transmission-line.svg)

![Result](img/edges.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Peak voltage without the resistor | 5.5 V | **5.55 V** | ±4% of hand value | ✅ |
| Peak voltage with the resistor | 3.3 V | **3.3 V** | ±2% of hand value | ✅ |
<!-- /results -->

Without the resistor the edge arrives at $3.3 \times \frac{50}{60} = 2.75$ V, **doubles** at the open end to 5.5 V, and then bounces back and forth. Real 3.3 V inputs do not like that. With the resistor there is one clean step.

**Try it:** set `Td` of `T1` to 0.5 ns, about 7 cm of circuit board, and then make it shorter. When does the ringing stop mattering? (Clue: compare the way there and back with the 1 ns edge.)

<details><summary>Answers</summary>

Not yet at 0.5 ns: the peak is still 5.4 V, because there and back takes as long as the edge. At 0.2 ns it is 3.9 V, and at 0.1 ns (1.5 cm) 3.7 V. As a rule, the trip there and back should be shorter than about a fifth of the edge.

</details>

[Back to the gallery](../README.md)
