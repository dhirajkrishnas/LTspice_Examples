# Cleaning up a heartbeat

**Shows:** a signal from a text file (`PWL file=`), `Laplace` sources

An ECG amplifier picks up as much mains hum as heartbeat: here about 1 V of each. `V1` reads the heartbeat from the text file `heartbeat.txt` (an artificial one), and `V2` adds the hum. The op-amp circuit is a **twin-T notch**: it removes 50 Hz and keeps the rest.

![Schematic](img/heartbeat.svg)

![Result](img/heartbeat.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Hum before the filter, between two beats | 1 V | **1 V** | ±8% of hand value | ✅ |
| Hum after the filter | – | **1.26 mV** | at most 30 mV | ✅ |
| Largest difference between circuit and formula | – | **727 µV** | at most 50 mV | ✅ |
<!-- /results -->

The lower circuit does the same with one line of mathematics. `E1` has a transfer function as its value, $\frac{s\,\omega_0/Q}{s^2 + s\,\omega_0/Q + \omega_0^2}$, a band-pass that finds the hum. `B1` subtracts it. **Start with the formula to learn whether an idea works, and draw the real circuit afterwards.**

The divider `R4`, `R5` sets the width: $Q = \frac{1}{4(1-0.9)} = 2.5$. A narrower notch disturbs the heartbeat less, but takes longer to settle and needs more exact parts.

**Try it:** make `C1` 5% larger, like a real capacitor. How much hum comes back in `V(out)`?

<details><summary>Answers</summary>

96 mV, about 10% of the hum, instead of 1.3 mV. The notch is only deep when all six parts match.

</details>

[Back to the gallery](../README.md)
