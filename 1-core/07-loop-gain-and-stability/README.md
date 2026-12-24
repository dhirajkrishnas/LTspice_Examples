# 07 · Loop gain and stability

**You will learn** why feedback circuits oscillate, how to measure phase margin, and how to fix a circuit that has too little.

**Before this:** [06 · When the simulator lies](../06-when-the-simulator-lies)

This is the most useful lesson in the course. Op-amps, power supplies, motor drives and chips all live or die by it.

![Schematic](img/loop-gain.svg)

## The idea

Feedback corrects errors, but the correction arrives **late**. If it is late by half a cycle, it adds to the error instead of removing it, and the circuit oscillates.

Go once round the loop, from the op-amp's input to its output and back. The gain you collect is the **loop gain** $T$. Two numbers matter:

- **Crossover frequency** $f_c$: where $|T| = 1$ (0 dB). Above it, feedback has no effect.
- **Phase margin**: how many degrees are left before the correction becomes a push, measured at $f_c$.

| Phase margin | Behaviour |
|---:|---|
| 0° or less | oscillates |
| 30° | rings a lot (about 37% overshoot) |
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
that switch, the `.fra` command, used in [lesson 15](../../2-power/15-control-loop).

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
| Overshoot, 2 nF load | – | **1064%** | at least 100% | ✅ |
| Overshoot, 2 nF through 150 Ω | – | **-9.54e-05%** | at most 10% | ✅ |
<!-- /results -->

The two files agree: more phase margin gives less overshoot, and a negative margin oscillates. The table's rule is for simple
two-pole loops, so expect real circuits to differ by several percent.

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
3. Turn the follower into an amplifier with a gain of 10. The loop gain falls by 10. Is it more or less stable?

**Next:** [08 · Noise and tolerance](../08-noise-and-tolerance)
