# Photodiode amplifier

**Shows:** transimpedance amplifier, choosing one capacitor

Light becomes a tiny current. `U1` and `R1` turn it into a voltage: 1 µA becomes 1 V. The photodiode is modelled as a current source with 50 pF.

![Schematic](img/photodiode-amplifier.svg)

![Result](img/pulse.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Overshoot with 0.4 pF | – | **29.1%** | at least 15% | ✅ |
| Overshoot with 0.8 pF | – | **0%** | at most 12% | ✅ |
| Output for 1 µA | 1 V | **1 V** | ±2% of hand value | ✅ |
<!-- /results -->

The photodiode capacitance delays the feedback, and without `C2` the output swings between the supplies and never stops. The usual starting value is $C_2 = \sqrt{\frac{C_1}{2\pi R_1 \cdot GBW}} \approx 0.4\ pF$, where $GBW$ = 50 MHz is the gain-bandwidth product of the op-amp. It still leaves some overshoot; twice that value gives a clean pulse. These are tiny values: the stray capacitance of a careless layout can be as large.

**Try it:** replace `U1` with a slower op-amp, the `LTC6241` (18 MHz). Which way must `C2` move?

<details><summary>Answers</summary>

Up. The formula now gives 0.67 pF. With the old 0.4 pF the overshoot is 54%, and the clean pulse needs 1.33 pF instead of 0.8 pF.

</details>

[Back to the gallery](../README.md)
