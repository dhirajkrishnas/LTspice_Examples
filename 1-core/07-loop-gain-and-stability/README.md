# 07 · Loop gain and stability

**You will learn** why feedback circuits oscillate, how to measure phase margin, and how to fix a circuit that has too little.

**Before this:** [06 · When the simulator lies](../06-when-the-simulator-lies)

This is the most useful lesson in the course. Op-amps, power supplies, motor drives and chips all live or die by it.

![Schematic](img/loop-gain.svg)

## The idea

Feedback corrects errors, but the correction arrives **late**. If it is late by half a cycle, it adds to the error instead of removing it, and the circuit oscillates.

Go once round the loop, from the op-amp's input to its output and back. The gain you collect is the **loop gain** $T$. Two numbers matter:

- **Crossover frequency** $f_c$: where $|T| = 1$ (0 dB). Above it, feedback has little effect.
- **Phase margin**: how many degrees are left before the correction becomes a push, measured at $f_c$.

| Phase margin | Behaviour |
|---:|---|
| 0° or less | oscillates |
| 30° | rings a lot (about 42% overshoot) |
| 45° | about 23% overshoot |
| 60° | about 9%, a good target |

A capacitor on the output is the classic trouble. The op-amp's own output resistance and the capacitor add delay
**inside** the loop.

## Simulate

To measure $T$ without breaking the loop, put a small AC voltage source **in series** with the feedback wire (`V3`). DC passes
straight through, so the operating point is untouched. Then plot what comes back over what was sent:

$$T = -\frac{V(\text{drv})}{V(\text{fb})}$$

The minus sign is the op-amp's inverting input. Leave it off, and **the phase you read is the phase margin**.

This works where a low impedance drives a high one, such as an op-amp output feeding its own input. LTspice also has a tool for circuits
that switch, the `.fra` command. The [loop analyzer](../../5-gallery/loop-analyzer) in the gallery uses it.

![Loop gain](img/loop-gain.png)

**The fix:** a resistor between the op-amp and the capacitor. Above $\frac{1}{2\pi R C}$ the op-amp sees a resistor
instead of a capacitor, and the lost phase returns.

![Step response](img/step.png)
![Oscillation](img/oscillation.png)

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Phase margin, 20 pF load | – | **47.9°** | at least 40° | ✅ |
| Phase margin, 2 nF load | – | **-16.1°** | at most 0° | ✅ |
| Phase margin, 2 nF through 150 Ω | – | **57.6°** | at least 45° | ✅ |
| Overshoot, 20 pF load | – | **27.3%** | at most 35% | ✅ |
| Swing 3.5 µs after the 50 mV step, 2 nF load | – | **1.05 V** | at least 500 mV | ✅ |
| Overshoot, 2 nF through 150 Ω | – | **0%** | at most 10% | ✅ |
<!-- /results -->

The two files agree: a negative margin oscillates, and a good margin settles. With 2 nF the output never settles, so "overshoot" has no meaning there.
The check looks at the swing instead: a 50 mV step leaves a swing of about 1 V that does not die.

The overshoot table is for simple two-pole loops. For 48° it says about 20%, and this op-amp gives 27%.
The 0% in the last line needs care too. It is measured at the load, after the 150 Ω and 2 nF have smoothed the step. At the op-amp side of the resistor the overshoot is 25%.

## Find the bug

`bug.asc` has the 150 Ω resistor, but the phase margin of the third case is as bad as with no resistor. Why?

<details><summary>Answer</summary>

The feedback is taken from the **load side** of the resistor. That puts the resistor and capacitor inside the
loop, so it adds even more delay. The wire must go to the op-amp side.

The price of the correct version: the loop no longer corrects the voltage lost across the 150 Ω.

</details>

## Try it

1. Find the smallest `Riso` that gives 45° with 2 nF.
2. Raise the load to 100 nF. Does the same resistor still work? Why?
3. In `loop-gain.asc`, turn the follower into an amplifier with a gain of 10. Put 9 kΩ between `V3` and the `−` input, and 1 kΩ from the `−` input to the net `in`. Keep the label `fb` on the `V3` side of the 9 kΩ. The loop gain falls by 10. Is each of the three cases more or less stable?

<details><summary>Answers</summary>

1. About 96 Ω, so use 100 Ω, which gives 46°.
2. Yes, and the margin is even better: 68°. The frequency $\frac{1}{2\pi RC}$ falls to 11 kHz, so at crossover the op-amp sees a pure 150 Ω. The price is speed: the load now settles with $RC = 15$ µs.
3. It depends. The usual rule says "more stable", because crossover moves down, away from the slow parts of the op-amp. Here the phase curves have a dip near 500 kHz, and crossover moves towards it. With 20 pF nothing changes (49°), 2 nF alone still oscillates (−7°), and 2 nF through 150 Ω gets **worse** (30°). Measure the loop, do not trust the rule.

</details>

**Next:** [08 · Noise and tolerance](../08-noise-and-tolerance)
