# 20 · Two-stage op-amp

**You will learn** how to get high gain at 1.8 V, and how to keep two gain stages stable.

**Before this:** [19 · Differential amplifier](../19-differential-amplifier), [07 · Loop gain](../../1-core/07-loop-gain-and-stability)

One stage gives 40 dB. Two stages in a row give more than 70 dB. This is the textbook CMOS op-amp, drawn with real on-chip parts, including the compensation resistor and capacitor.

![Op-amp](img/open-loop.svg)

## The idea

- **Stage 1** is the amplifier of lesson 19. **Stage 2** is `X7`, a PMOS with a current sink, `X8`.
- Two stages mean two slow nodes, so two phase shifts. Alone, that oscillates.
- `X10` connects the output back to the gate of `X7`. This **Miller capacitor** makes the first pole much slower and the second much faster.
- `X9` in series cancels a delay that the capacitor adds at high frequency.

## Design it

Wanted: 10 MHz, 60° of phase margin, 5 pF load.

| Step | Calculation |
|---|---|
| 1. Miller capacitor | $C_c = g_{m1}/(2\pi \cdot GBW) = 150µ/(2\pi \times 10M) = 2.4\ pF$ → 34.5 × 34.5 µm at 2 fF/µm² |
| 2. Second stage | its pole, $g_{m7}/(2\pi C_L)$, must sit above 2.2 × GBW = 22 MHz: at least 0.7 mA/V. Take 1 mA/V (32 MHz), because the gate capacitance of `X7` lowers it → 100 µA at gm/Id = 10 |
| 3. Size of `X7` | the same gate voltage as `X4` but 10 times the current → **exactly 10 copies** of `X4` |
| 4. Resistor | a little above $1/g_{m7}$: 1.5 kΩ |
| 5. Gain | stage 1: 34 dB (simulated). Stage 2: $r_o$ of `X8` (160 kΩ) and `X7` (330 kΩ) in parallel, times 1 mA/V: about 100, or 40 dB. Together **74 dB** |
| 6. Slew rate | $20µ/2.4p = 8.3\ V/µs$ |

Why is stage 1 not 40 dB, as in lesson 19? Its output now sits at 0.61 V, where `X7` needs it. That leaves only 0.28 V across `X2`, and its $r_o$ halves.

Step 3 is a classic trick: if `X7` is built from copies of `X4`, both stages agree on the bias point and there is no built-in offset.

## Simulate

![Bode plot](img/open-loop.png)
![Step](img/step.png)
![Noise](img/noise.png)

| File | Question |
|---|---|
| `open-loop.asc` | Gain and stability |
| `step.asc`, `large-step.asc` | Small step (stability) and large step (slew rate) |
| `noise.asc` | How small a signal can it handle? |
| `supply.asc` | How much supply ripple reaches the output? |

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Voltage gain | 74 dB (stage 1 simulated) | **73.8 dB** | ±5% of hand value | ✅ |
| Gain-bandwidth | 10 MHz | **9.27 MHz** | ±12% of hand value | ✅ |
| Phase margin with 5 pF | – | **71.7°** | at least 60° | ✅ |
| Overshoot of a 50 mV step | – | **0.167%** | at most 10% | ✅ |
| Supply current | 130 µA | **133 µA** | ±8% of hand value | ✅ |
| Slew rate | 8.3 V/µs | **7.85 V/µs** | ±12% of hand value | ✅ |
| Input noise density at 1 kHz | – | **840 nV/√Hz** | at most 1 µV/√Hz | ✅ |
| Input noise density at 1 MHz | – | **51.5 nV/√Hz** | at most 70 nV/√Hz | ✅ |
| Total output noise as a buffer | – | **216 µV** | at most 300 µV | ✅ |
| Supply rejection at 1 kHz | – | **61.7 dB** | at least 55 dB | ✅ |
| Supply rejection at 1 MHz | – | **19.9 dB** | at least 15 dB | ✅ |
<!-- /results -->

Two honest weaknesses: the **noise** at low frequency is high, because each input transistor is only 2 µm² in area. And the **supply rejection** is only 20 dB at 1 MHz: a tenth of the ripple reaches the output.
The Miller capacitor ties the gate of `X7` to its drain at high frequency, so `X7` acts like a diode between the supply and the output. Only the loop gain fights this, and it falls with frequency.

## Find the bug

`bug.asc` was built by taking lesson 19 and adding a stage. The output sits at a rail and the gain is zero.

<details><summary>Answer</summary>

The second stage inverts, so the two inputs must **swap names**. In `bug.asc` they did not, and the DC feedback became positive: the amplifier latches at one rail.
Count the inversions around the loop every time you add a stage.

</details>

## Try it

1. Make the input pair four times larger in area with the same W/L (`w=8 l=1`). What happens to the noise at 1 kHz? And to the gain?
2. Raise the load `C1` to 20 pF. How much phase margin is left?
3. Delete `X9` and draw a wire in its place. How many degrees did it give you?

<details><summary>Answers</summary>

1. The noise at 1 kHz halves, from 840 to 444 nV/√Hz: low-frequency noise falls with the square root of the area. The gain rises by 2 dB to 75.9 dB, because the transistors are longer.
2. 46° instead of 72°. The second pole falls with the load, and the bandwidth drops to 6.9 MHz. The 50 mV step now overshoots by 20%.
3. 11.5°: 60.1° are left. Without the resistor the capacitor also passes the signal forward, straight to the output and without inversion (a right-half-plane zero at $g_{m7}/(2\pi C_c)$ = 66 MHz). At 1.5 kΩ, a little more than $1/g_{m7}$, that delay turns into a small lead.

</details>

**Next:** [21 · Bandgap reference](../21-bandgap-reference)
