# A DC motor from a model file

**Shows:** `.lib`, `.subckt`, your own symbol: how to use a downloaded model

Manufacturers publish SPICE models as text files. This is how you use one. `motor.lib` describes a 12 V motor, `motor.asy` is its symbol, and the line `.lib motor.lib` brings it into the schematic. The third pin is not a wire of the motor. It shows the speed, 1 V per rad/s.

![Schematic](img/dc-motor.svg)

![Result](img/start.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Starting current | – | **11.3 A** | 10 A to 12 A | ✅ |
| Running current | 1 A | **1.03 A** | ±3% of hand value | ✅ |
| Speed | 550 rad/s | **548 rad/s** | ±2% of hand value | ✅ |
<!-- /results -->

At standstill the motor is only its 1 Ω winding, so almost 12 A flow. As it speeds up it produces a voltage of its own, and the current falls to what the load needs: $20\ mNm / 20\ mNm/A = 1\ A$. The speed settles at $(12\ V - 1\ A \cdot 1\ Ω) / 0.02 = 550\ rad/s$, or 5250 turns per minute. The current comes out 3% higher because `motor.lib` also has a little friction, which the hand calculation leaves out.

Open `motor.lib` in any text editor: a mass is a capacitor, friction is a resistor, torque is a current. **To use a model you downloaded:** save it next to your schematic, add `.lib filename`, and check that the pin order of the symbol matches the `.subckt` line. If it does not, the part is wired wrongly and LTspice cannot notice.

**Try it:** replace the pulse of `V2` with 20 kHz PWM, `PULSE(0 10 0 100n 100n 25u 50u)`, and measure the speed at 50% on-time. What does `D1` do now?

<details><summary>Answers</summary>

The speed is about 242 rad/s, a little less than half. The motor sees half of the 12 V on average, minus the drop of `D1`. `D1` now works in every cycle: while `M1` is off, the motor current keeps flowing through it, 0.5 A on average. Before, it conducted only once, at the switch-off.

</details>

[Back to the gallery](../README.md)
