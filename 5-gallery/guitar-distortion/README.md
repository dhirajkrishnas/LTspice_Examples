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
| 6th harmonic after the diodes | – | **7.6%** | at least 3% | ✅ |
| 6th harmonic before | – | **0.088%** | at most 0.5% | ✅ |
<!-- /results -->

The `.four` line writes the harmonics into the log (Ctrl+L). The string has only four. After the diodes there are new ones: the 5th to the 9th, at 3% to 8% of the fundamental. They are the sound of distortion.

Run it, then open `clean.wav` and `distorted.wav` next to the schematic. Your own recording works too: set a voltage source to `wavefile="my.wav"`.

**Try it:** replace one diode with two in series. The clipping becomes asymmetric. Listen for the difference. Then make `B1` a pure sine, `V=3*exp(-2*time)*sin(691*time)`, and compare the 2nd harmonic in the log for both versions.

<details><summary>Answers</summary>

One side now clips at 1.2 V instead of 0.6 V, so the sound is louder. With the pure sine, two equal diodes make only odd harmonics (3rd: 15%, 2nd: 0.02%). The asymmetric version adds even ones: the 2nd is then 9%. Many guitar players call that sound warmer.

</details>

[Back to the gallery](../README.md)
