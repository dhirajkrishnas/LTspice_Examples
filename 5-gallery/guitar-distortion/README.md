# Guitar distortion you can listen to

**Shows:** `.wave`: sound output, `.four`: harmonics

LTspice can write a node voltage to a sound file. `B1` plays a plucked string with four harmonics, and the two diodes clip it, as in countless guitar pedals.

![Schematic](img/guitar-distortion.svg)

![Result](img/clipping.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Highest voltage after the diodes | – | **616 mV** | 450 mV to 750 mV | ✅ |
| Highest voltage before | – | **4.96 V** | at least 2 V | ✅ |
<!-- /results -->

Run it, then open `clean.wav` and `distorted.wav` next to the schematic. Your own recording works too: set a voltage source to `wavefile="my.wav"`.

**Try it:** replace one diode with two in series. The clipping becomes asymmetric. Listen for the difference: even harmonics sound warmer.

[Back to the gallery](../README.md)
