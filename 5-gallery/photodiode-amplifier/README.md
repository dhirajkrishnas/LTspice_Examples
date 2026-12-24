# Photodiode amplifier

**Shows:** transimpedance amplifier, choosing one capacitor

Light becomes a tiny current. `U1` and `R1` turn it into a voltage: 1 µA becomes 1 V. The photodiode is modelled as a current source with 50 pF.

![Schematic](img/photodiode-amplifier.svg)

![Result](img/pulse.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Overshoot with 0.4 pF | – | **29.1%** | at least 15% | ✅ |
| Overshoot with 0.8 pF | – | **5.96e-05%** | at most 12% | ✅ |
| Output for 1 µA | 1 V | **1 V** | ±2% of hand value | ✅ |
<!-- /results -->

The photodiode capacitance delays the feedback, and without `C2` the amplifier rings or oscillates. The usual starting value is $C_2 = \sqrt{\frac{C_1}{2\pi R_1 \cdot GBW}} \approx 0.4\ pF$. It still leaves some overshoot; twice that value gives a clean pulse. These are tiny values: the stray capacitance of a careless layout is already larger.

**Try it:** replace `U1` with a slower op-amp. Which way must `C2` move?

[Back to the gallery](../README.md)
