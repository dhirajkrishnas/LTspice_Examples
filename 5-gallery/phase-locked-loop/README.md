# Phase-locked loop

**Shows:** `modulate`, `B` sources, feedback in frequency

A PLL makes one oscillator follow another. `A1` is the incoming signal, whose frequency jumps from 1.00 to 1.03 MHz. `A2` is the local oscillator. `B1` multiplies them. The average of the product depends on their phase difference, and it steers `A2` up or down from its middle setting, 0.5 V.

![Schematic](img/phase-locked-loop.svg)

![Result](img/lock.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Control voltage at 1.00 MHz | 500 mV | **500 mV** | ±2% of hand value | ✅ |
| Control voltage at 1.03 MHz | 650 mV | **650 mV** | ±2% of hand value | ✅ |
<!-- /results -->

After the jump the control voltage settles at a new value, which means both oscillators have the same frequency again. This is how radios tune, how processors multiply their clock, and how FM is received: the control voltage **is** the demodulated signal.

**Try it:** make the jump larger, to 1.08 MHz. At some point the loop can no longer follow. What does the control voltage look like then?

[Back to the gallery](../README.md)
