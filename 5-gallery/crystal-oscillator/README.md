# 8 MHz crystal oscillator

**Shows:** `xtal`, oscillator start-up

The clock circuit of almost every microcontroller: one inverter, one crystal, two capacitors. `R1` biases the inverter in the middle, where it is an amplifier.

![Schematic](img/crystal-oscillator.svg)

![Result](img/start-up.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Frequency | 8 MHz | **8 MHz** | ±0.1% of hand value | ✅ |
| Time to start | – | **1.28 ms** | at most 2.5 ms | ✅ |
<!-- /results -->

A crystal stores energy for thousands of cycles, so the oscillation needs a long time to build up. It runs a little above the marked frequency: $f = f_s\left(1 + \frac{C_s}{2(C_p + C_L)}\right)$ with $C_L$ = 11 pF, the two capacitors in series. That is 8.004 MHz.

The time step matters here. With 1.5 ns the result is right to 0.05%. With 5 ns, still 25 points per cycle, LTspice reports 7.97 MHz: every numerical method runs slightly slow on a sine wave. Never trust a simulated frequency to more digits than the time step allows.

**Try it:** double `C1` and `C2`. The frequency drops slightly and the start takes longer. At which value does it no longer start?

[Back to the gallery](../README.md)
