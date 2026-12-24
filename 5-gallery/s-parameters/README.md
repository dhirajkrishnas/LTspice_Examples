# Matching a 433 MHz antenna

**Shows:** `.net`, S-parameters

A radio chip wants to see 50 Ω. The antenna is 200 Ω. One inductor and one capacitor make the antenna look like 50 Ω at 433 MHz.

![Schematic](img/s-parameters.svg)

![Result](img/s-parameters.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Reflection at 433 MHz | – | **-44.6 dB** | at most -20 dB | ✅ |
| Transmission at 433 MHz | – | **-0.0434 dB** | at least -0.5 dB | ✅ |
<!-- /results -->

By hand: $Q = \sqrt{200/50-1} = 1.73$, so $X_L = 86.6\ Ω$ → 31.8 nH and $X_C = 115.5\ Ω$ → 3.18 pF. `S11` is the reflected part: at -20 dB only 1% of the power comes back.

**Try it:** use the nearest parts you can buy, 33 nH and 3.3 pF. Is the match still good enough (S11 below -10 dB)?

<details><summary>Answers</summary>

Yes: S11 is -25 dB at 433 MHz, so only 0.3% of the power comes back.

</details>

[Back to the gallery](../README.md)
