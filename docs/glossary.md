# Glossary

Words from the course that are easy to forget, one line each. The link goes to the page that explains it.

| Term | Meaning | Explained in |
|---|---|---|
| Aliasing | An ADC mistakes a signal above half its sampling rate for a slower one | [09](../1-core/09-filters-and-adc-driving) |
| Averaged model | A smooth circuit that replaces a switching one, so that `.ac` works | [15](../2-power/15-control-loop) |
| Bandgap reference | A circuit that makes about 1.2 V and hardly changes with temperature | [21](../3-chip/21-bandgap-reference) |
| Bias | The steady current or voltage a transistor needs before it can amplify | [04](../1-core/04-transistors) |
| Bootstrap | A capacitor that rides up with the switch node and powers the upper gate | [14](../2-power/14-half-bridge) |
| Buck, boost | Converters that step a DC voltage down, or up | [10](../2-power/10-dc-dc-converters) |
| Bulk | The fourth terminal of a transistor on a chip | [17](../3-chip/17-sky130-transistors) |
| Burden | The resistor that turns the current of a current transformer into a voltage | [11](../2-power/11-sensing) |
| Cascode | A second transistor on top of the first, which holds its voltage still | [18](../3-chip/18-current-mirrors) |
| Corner (of a chip process) | An extreme but allowed result of production, such as "all transistors slow" | [22](../3-chip/22-corners-and-mismatch) |
| Corner frequency | Where a filter lets through only 70.7% (−3 dB) | [00](../1-core/00-first-circuit) |
| Critical damping | Just enough resistance to stop the overshoot | [02](../1-core/02-rlc-and-damping) |
| Crossover frequency | Where the loop gain is 1 (0 dB) | [07](../1-core/07-loop-gain-and-stability) |
| Current mirror | Two equal transistors with the same gate voltage: one copies the current of the other | [18](../3-chip/18-current-mirrors) |
| Dead time | A short pause in which both switches of a leg are off | [13](../2-power/13-pwm-and-dead-time) |
| Discontinuous mode | At light load, the inductor current stops before the cycle ends | [10](../2-power/10-dc-dc-converters) |
| Distortion (THD) | How far a wave is from a pure sine, in percent | [06](../1-core/06-when-the-simulator-lies) |
| Duty cycle | The part of each cycle in which the switch is on, from 0 to 1 | [10](../2-power/10-dc-dc-converters) |
| ESR | Equivalent series resistance: the small resistance inside a real capacitor | [16](../2-power/16-emi-and-heat) |
| Gain-bandwidth (GBW) | Gain times bandwidth, which is constant for most op-amps | [05](../1-core/05-real-op-amps) |
| gm, gm/Id | Transconductance: change of output current per volt of input. Per ampere of current, it tells you how to size a transistor | [17](../3-chip/17-sky130-transistors) |
| LDO | Low-dropout regulator: works with an input only a little above its output | [Regulator](../4-projects/ldo) |
| Loop gain | The gain once round a feedback loop | [07](../1-core/07-loop-gain-and-stability) |
| Miller capacitor | A capacitor from the output of a stage back to its input. It keeps a two-stage amplifier stable | [20](../3-chip/20-two-stage-op-amp) |
| Mismatch | The small random difference between two parts that should be identical | [22](../3-chip/22-corners-and-mismatch) |
| Monte Carlo | Many runs with random part values | [08](../1-core/08-noise-and-tolerance) |
| Offset | A small error voltage at the input of an op-amp | [05](../1-core/05-real-op-amps) |
| Operating point | All voltages and currents at rest, without a signal | [06](../1-core/06-when-the-simulator-lies) |
| Phase margin | How many degrees are left at the crossover before the loop oscillates | [07](../1-core/07-loop-gain-and-stability) |
| PWM | Pulse-width modulation: the average of the pulses carries the signal | [13](../2-power/13-pwm-and-dead-time) |
| Q | How strongly a circuit peaks at its resonance. A high Q rings for a long time | [02](../1-core/02-rlc-and-damping), [09](../1-core/09-filters-and-adc-driving) |
| Reverse recovery | A conducting diode needs a moment before it can block | [14](../2-power/14-half-bridge) |
| Ripple | What is left of the pulses after the filter | [03](../1-core/03-diodes-and-rectifiers) |
| Saturation (of a core) | The core cannot hold more magnetic field, and the inductor becomes a piece of wire | [10](../2-power/10-dc-dc-converters) |
| Shoot-through | Both switches of a leg are on, and short the supply | [13](../2-power/13-pwm-and-dead-time) |
| Slew rate | The fastest the output of an op-amp can move | [05](../1-core/05-real-op-amps) |
| Snubber | A small resistor and capacitor that soak up ringing | [14](../2-power/14-half-bridge) |
| Stray inductance | The inductance of the wires themselves | [14](../2-power/14-half-bridge) |
| Thermal resistance | How many degrees hotter a part gets for each watt | [16](../2-power/16-emi-and-heat) |
| Thevenin | Any mix of sources and resistors behaves like one voltage behind one resistance | [01](../1-core/01-circuit-basics) |
| Time constant | $RC$: the time in which a capacitor covers 63% of the way | [00](../1-core/00-first-circuit) |

Back to [the lessons](../README.md#the-lessons).
