# 22 · Corners, mismatch and layout

**You will learn** to answer the question every chip review asks: does it still work on a bad day?

**Before this:** [20 · Two-stage op-amp](../20-two-stage-op-amp), [08 · Noise and tolerance](../../1-core/08-noise-and-tolerance)

You cannot fix a chip after production, and you never get exactly the transistors you simulated. Three different things go wrong:

| | What varies | How to simulate it |
|---|---|---|
| **Corners** | the whole chip: all transistors fast, or all slow | `.step param corner 1 5 1` |
| **Mismatch** | two neighbours that should be identical | `.param mismatch=1` and many random runs |
| **Layout** | the wires you did not draw in the schematic | add their resistance and capacitance |

## Part 1: corners

![Op-amp](img/corners.svg)

`corner` selects the process: 1 typical, 2 slow, 3 fast, 4 fast NMOS with slow PMOS, 5 slow NMOS with fast PMOS.
Three `.step` lines give every combination: 5 corners × 2 temperatures × 2 supplies (±10%) = **20 cases**.

![20 cases](img/corners.png)

**Left: the op-amp of lesson 20 fails.** At 1.8 V it was fine in every corner. At 1.62 V its gain drops as low as 27 dB. The log says which case is worst: corner 4, cold. That is the clue:

- A slow, cold PMOS needs more gate voltage, about 1.3 V. Only 0.3 V is left below the mirror `X3`.
- The input transistor `X1` has no voltage left across it, and stops amplifying.

**Right: the fix.** Two changes, no extra current:

1. A mirror with a higher gm/Id needs less voltage: `X3` and `X4` go from `w=8 l=1` to `w=13 l=0.5`, and `X7` with them.
2. The input level moves from 1.1 V to 1.0 V, to give `X1` more room.

The worst case is now 67 dB. **This is what corner simulation is for:** the typical simulation of lesson 20 was correct, and the chip would still have failed.

Also notice how little the bandwidth moves. The amplifier is biased with a fixed *current* at a chosen gm/Id, so gm hardly depends on the process.

## Part 2: mismatch

Corners cannot show offset, because there both input transistors change together. For that, each transistor needs its own random error. It shrinks with area:

$$\sigma(V_{th}) = \frac{A_{VT}}{\sqrt{W \cdot L}} \qquad A_{VT} = 4.5\ mV·µm\ \text{(NMOS)},\ 6.5\ mV·µm\ \text{(PMOS)}$$

**Predict** the offset of the op-amp:

- input pair, 2 µm² each: $4.5/\sqrt{2} \times \sqrt{2} = 4.5\ mV$
- mirror, 8 µm² each: $6.5/\sqrt{8} \times \sqrt{2} = 3.3\ mV$, seen from the input as $3.3 \times g_{m3}/g_{m1} = 2.2\ mV$
- together: $\sqrt{4.5^2 + 2.2^2} = 5\ mV$

![Offset](img/offset.png)

To halve the offset, make the transistors **four times** larger.

## Part 3: layout

![Mirror with wire](img/layout.svg)

A 10 µA reference is copied into 1 mA, on the other side of the chip. The ground wire between them is 100 µm long. Wires are measured in squares: length divided by width, times the sheet resistance.

| Wire | Squares | Resistance | Voltage lost at 1 mA |
|---|---:|---:|---:|
| Metal 5, 2 µm wide, 0.0285 Ω per square | 50 | 1.4 Ω | 1.4 mV |
| Metal 1, 0.5 µm wide, 0.125 Ω per square | 200 | 25 Ω | 25 mV |

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Lowest gain of 20 cases | – | **67.4 dB** | at least 60 dB | ✅ |
| Lowest gain-bandwidth of 20 cases | – | **7.81 MHz** | at least 7 MHz | ✅ |
| Lowest phase margin of 20 cases | – | **77.5°** | at least 60° | ✅ |
| Input offset, one sigma of 40 chips | 5 mV | **4.78 mV** | ±30% of hand value | ✅ |
| Copied current with a wide ground wire | 1 mA | **996 µA** | ±2% of hand value | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` is the mirror again. It delivers 18% less than it should. The schematic is correct, and so is every transistor.

<details><summary>Answer</summary>

The ground wire is drawn in thin metal 1. The 25 mV it loses is subtracted from the gate-source voltage of `X2`, and with gm/Id near 9 that costs $9 \times 25\ mV \approx 20\%$ of the current.
The fix in a real layout: keep mirrors together, and send the *current* across the chip, not the gate voltage.

</details>

## Try it

1. In `before.asc` try each half of the fix alone. Which one helps more?
2. In `mismatch.asc` make the input pair `w=16 l=2`. Predict the new offset first.
3. Put 50 fF from the gate of `X7` to ground, as a long wire would. How much phase margin does it cost?

**You have finished the chip path.** Next: the project, a [voltage regulator you could put on a real chip](../../4-projects/ldo).
