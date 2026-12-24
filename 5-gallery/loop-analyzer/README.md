# Measuring a loop like in the lab

**Shows:** frequency response analyzer: `fra` part and `.fra` command

A lab instrument measures loop gain by injecting a small sine and comparing both sides of the injection point. LTspice has the same instrument as a part. It works in the time domain, so it also works on circuits that **switch**, where `.ac` cannot. This circuit is simple on purpose, so that you can check the result by hand.

![Schematic](img/loop-analyzer.svg)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Crossover measured by the analyzer | 8.2 kHz | **8.21 kHz** | ±5% of hand value | ✅ |
| Phase margin measured by the analyzer | 51° | **51.1°** | ±6% of hand value | ✅ |
<!-- /results -->

The loop: an integrator (`R1`, `C1`) followed by a lag (`R3`, `C3`). Alone, the integrator crosses 1 at $1/(2\pi R_1 C_1) = 10.6$ kHz, and the lag starts at 10 kHz. Together: crossover at **8.2 kHz**, phase margin $90° - \arctan(8.2/10) = 51°$. Open the log (Ctrl+L) to read the measurement.

**Try it:** open `examples/Educational/FRA` in your LTspice folder for complete switching regulators measured in this way.

[Back to the gallery](../README.md)
