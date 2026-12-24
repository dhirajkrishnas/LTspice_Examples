# When a magnetic core gives up

**Shows:** non-linear inductor (`Hc`, `Bs`, `Br`)

The same coil, driven by a 24 V pulse for 20 µs and then for 40 µs. The core is a real ferrite: it can carry only so much magnetic flux.

![Schematic](img/transformer-saturation.svg)

![Result](img/saturation.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Peak current, 20 µs | – | **558 mA** | at most 1 A | ✅ |
| Peak current, 40 µs | – | **48 A** | at least 10 A | ✅ |
<!-- /results -->

Flux grows with volts × seconds: $B = \frac{V \cdot t}{N \cdot A}$. After 20 µs it is 0.24 T, below the limit of 0.35 T. After 40 µs it would be 0.48 T. The core **saturates**, the coil becomes a piece of wire, and the current shoots up. This is why switching supplies have a maximum on-time.

**Try it:** add an air gap: `Lg=0.2m`. The coil then needs more current from the start, but how much more can it take before it saturates?

[Back to the gallery](../README.md)
