# Traffic light

**Shows:** `.machine`: a state machine in SPICE

Digital logic without any logic parts. The `.machine` block lists the states and the rules for changing between them. A pedestrian presses the button (`V1`), and the light goes from green to yellow to red and back.

![Schematic](img/state-machine.svg)

![Result](img/states.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Green to yellow after the button | – | **500 µs** | at most 200 ms | ✅ |
| Length of the yellow phase | 3 s | **3 s** | ±3% of hand value | ✅ |
| Length of the red phase | 10 s | **10 s** | ±3% of hand value | ✅ |
<!-- /results -->

`V(timer)` is a capacitor charged by 1 A/F, so it counts seconds. Each state change resets it. Use `.machine` to model the digital part of a mixed circuit: a charger, a sequencer, a digital control loop.

**Try it:** add a state `redyellow` between red and green, as used in much of Europe.

[Back to the gallery](../README.md)
