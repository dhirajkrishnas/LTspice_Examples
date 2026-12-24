# When a magnetic core gives up

**Shows:** non-linear inductor (`Hc`, `Bs`, `Br`)

The same coil, driven by a 24 V pulse for 20 µs and then for 40 µs. The core model has the values of a typical ferrite: it can carry only so much magnetic flux.

![Schematic](img/transformer-saturation.svg)

![Result](img/saturation.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Peak current, 20 µs | – | **558 mA** | at most 1 A | ✅ |
| Peak current, 40 µs | – | **48 A** | at least 10 A | ✅ |
<!-- /results -->

Flux grows with volts × seconds: $B = \frac{V \cdot t}{N \cdot A}$, with $N$ = 20 turns and $A$ = 1 cm². After 20 µs it is 0.24 T, below the limit of 0.35 T. After 40 µs it would be 0.48 T. The core **saturates**, the coil becomes a piece of wire, and the current shoots up until only `R1` limits it: 24 V / 0.5 Ω = 48 A. This is one reason why switching supplies have a maximum on-time.

**Try it:** add an air gap: `Lg=0.2m`. The coil then needs more current from the start, but how much current can it take before it saturates? Does it survive the 40 µs pulse?

<details><summary>Answers</summary>

The coil takes 2.4 A after 20 µs instead of 0.55 A. Its current now bends upwards at about 3.5 A instead of 0.4 A, so it can carry about eight times more. It does not survive 40 µs: the flux limit is the same, volts × seconds have hardly changed, and the current still reaches 48 A.

</details>

[Back to the gallery](../README.md)
