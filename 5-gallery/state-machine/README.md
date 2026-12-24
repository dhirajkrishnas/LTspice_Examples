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

`V(timer)` is a 1 F capacitor charged with 1 A, so it counts seconds. It runs during yellow and red, and `B1` empties it in green. That is why red ends at 13: 3 s of yellow and 10 s of red. Use `.machine` to model the digital part of a mixed circuit: a charger, a sequencer, a digital control loop.

**Try it:** add a state `redyellow` of 2 s between red and green, as used in much of Europe. Which lines do you need?

<details><summary>Answers</summary>

Add `.state redyellow 3`, and replace the last rule with two: `.rule red redyellow V(timer)>13` and `.rule redyellow green V(timer)>15`. `V(light)` is then 3 from 18 s to 20 s. The table value for red becomes 12 s, because that measurement waits for green.

</details>

[Back to the gallery](../README.md)
