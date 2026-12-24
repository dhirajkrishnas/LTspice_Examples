# 8 MHz crystal oscillator

**Shows:** `xtal`, oscillator start-up

The clock circuit of many microcontrollers: one inverter, one crystal, two capacitors. `R1` biases the inverter in the middle, where it is an amplifier.

![Schematic](img/crystal-oscillator.svg)

![Result](img/start-up.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Frequency | 8 MHz | **8 MHz** | ±0.1% of hand value | ✅ |
| Distance above 8 MHz | 3.75 kHz | **3.34 kHz** | ±15% of hand value | ✅ |
| Time to start | – | **1.28 ms** | at most 2.5 ms | ✅ |
<!-- /results -->

A crystal stores energy for thousands of cycles, so the oscillation needs a long time to build up. It runs a little above $f_s$ = 8.000 MHz, the series resonance of the crystal: $f = f_s\left(1 + \frac{C_s}{2(C_p + C_L)}\right)$. Here $C_s$ = 15 fF and $C_p$ = 5 pF belong to the crystal, and $C_L$ = 11 pF is `C1` and `C2` in series. That is 3.75 kHz higher, or 469 ppm. (Real crystals are cut so that they reach the printed frequency with the $C_L$ from their datasheet.)

The time step matters here. The trapezoidal method, which LTspice uses by default, runs slow on a sine wave by about $(2\pi f \cdot \Delta t)^2/12$. With the 0.5 ns used here that is 53 ppm or 0.4 kHz, which is why the table shows 3.34 kHz and not 3.75 kHz. With 1.5 ns the error is as large as the offset itself, and LTspice reports exactly 8.000 MHz. With 5 ns, still 25 points per cycle, it reports 7.97 MHz. Never trust a simulated frequency to more digits than the time step allows.

**Try it:** double `C1` and `C2`, and change `.tran` to `0 6m 0 2n`. The frequency drops slightly and the start takes longer. How long? At which value does it no longer start?

<details><summary>Answers</summary>

44 pF: the start takes 4.4 ms instead of 1.3 ms. By the formula the frequency is 1.5 kHz lower. LTspice shows a larger drop, because the 2 ns step adds its own error. The limit is about 105 pF each: at 100 pF the oscillation still grows, but extremely slowly, and at 120 pF it dies out. Larger capacitors need more gain from the inverter.

</details>

[Back to the gallery](../README.md)
