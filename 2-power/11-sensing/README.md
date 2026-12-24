# 11 · Sensing voltage and current

**You will learn** how a control circuit measures voltages and currents that are not referred to ground.

**Before this:** [10 · DC-DC converters](../10-dc-dc-converters)

A power circuit's control board runs from ±5 V. It needs to know a 34 V output that floats, and currents of many amps. These are the three circuits the [inverter](../../4-projects/inverter) uses.

## 1. Difference amplifier: a voltage between two moving points

![Difference amplifier](img/difference-amp.svg)

$$V_{out} = -\frac{10k}{169k} \times V_{diff} = -0.0592\, V_{diff}$$

It should ignore the voltage **common** to both inputs. That works only if the resistor ratios match. With one resistor 1% off, 24 V of common voltage leaks through as

$$24 \times 0.01 \times \frac{0.0592}{1.0592} = 13.4\text{ mV}$$

which looks like a 0.23 V error on the output. **Use 0.1% resistors here.** The op-amp hardly matters.

## 2. Current transformer: fast current, isolated

![Current transformer](img/current-transformer.svg)

The wire passes once through a ring wound with 100 turns. The winding carries 1/100 of the current, and a **burden** resistor turns
it into a voltage: $5\,\text{A}/100 \times 10\,Ω = 0.5$ V.

A transformer cannot pass DC. Below $f = \frac{R}{2\pi L} = \frac{10}{2\pi \times 10\,m} = 159$ Hz the signal fades.

![Sweep](img/transformer.png)

## 3. Shunt: simple, and works at DC

![Shunt](img/shunt.svg)

10 mΩ in the ground wire gives 10 mV per amp, and the amplifier makes it 0.1 V per amp. The cost is heat: $16^2 \times 0.01 = 2.6$ W at the trip level.
`R2` and `C1` remove switching spikes and add 0.1 µs of delay.

| | DC? | Isolated? | Loses power? | Used for |
|---|---|---|---|---|
| Difference amp | yes | no | hardly | output voltage |
| Current transformer | no | yes | hardly | capacitor current |
| Shunt | yes | no | yes | overcurrent trip |

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| 34 V across the input | -2.01 V | **-2.01 V** | ±1% of hand value | ✅ |
| 24 V on both inputs, matched resistors | – | **-2.05 nV** | -2 mV to 2 mV | ✅ |
| 24 V on both inputs, one resistor 1% off | 13.4 mV | **13.4 mV** | ±8% of hand value | ✅ |
| Current transformer, 5 A | 500 mV | **497 mV** | ±2% of hand value | ✅ |
| Lowest usable frequency | 159 Hz | **159 Hz** | ±2% of hand value | ✅ |
| Shunt amplifier | 101 mV/A | **101 mV/A** | ±1% of hand value | ✅ |
| Power burned in the shunt at 16 A | 2.56 W | **2.56 W** | ±1% of hand value | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` gives a square wave of 100 V, where the good circuit gives a triangle of 0.5 V. A real one can be dangerous. Why?

<details><summary>Answer</summary>

The burden resistor is 100 kΩ, which is almost an open circuit. The secondary current can no longer cancel the field of the wire, so all of the
wire's current magnetises the core. The voltage is then the mutual inductance times the slope of the current: 100 µH × 1 A/µs = 100 V. The faster the current changes, the higher the voltage. In a real one, only saturation of the core sets a limit. **Never run a current transformer with its secondary open.**
A large one can produce thousands of volts.

</details>

## Try it

1. What burden gives 0.2 V per amp? What happens to the lowest usable frequency?
2. In `difference-amp.asc`, set the error to 0.1%. How small is the leak now?
3. Raise `C1` in the shunt circuit to 10 nF. How long does it now take to notice a short circuit? Is that safe if the current rises at 0.5 A/µs? (Set `I1` to `PWL(0 0 100u 50)` and replace the `.dc` line with `.tran 70u`. The trip level of 16 A is 1.61 V at the output.)

<details><summary>Answers</summary>

1. 20 Ω. The lowest usable frequency doubles too, to 318 Hz. A larger signal costs bandwidth at the low end.
2. 1.34 mV, which looks like 0.023 V on the output. All four resistors can be off by 0.1%. In the worst case the errors add up to four times that.
3. About 10 µs late instead of 0.1 µs. The trip comes at 21 A instead of 16 A. That is safe only if every part survives 21 A, and if the inductor does not saturate first ([lesson 10](../10-dc-dc-converters)). If both switches of a leg are on, the current rises thousands of times faster, and 10 µs is far too late.

</details>

**Next:** [12 · Sine and triangle](../12-sine-and-triangle)
