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

By hand: 0 V gives 0.9 MHz and 1 V gives 1.1 MHz, so 1.03 MHz needs 0.65 V. After the jump the average of the control voltage settles there, which means both oscillators have the same frequency again. This is how radios tune, how processors multiply their clock, and how FM is received: the control voltage **is** the demodulated signal. The thick band in the plot is ripple at twice the frequency, which `B1` also produces and the filter does not remove completely.

**Try it:** make the jump larger, to 1.08 MHz: change the 0.65 of `V1` to 0.9. The loop can no longer follow. What does the control voltage look like then?

<details><summary>Answers</summary>

It never settles: it swings up and down by 0.3 V around 0.59 V, far from the 0.9 V it needs. The largest jump that works is to about 1.06 MHz. If the frequency moves slowly instead (a rise time of 2 ms on `V1`), the loop follows all the way to 1.08 MHz.

</details>

[Back to the gallery](../README.md)
