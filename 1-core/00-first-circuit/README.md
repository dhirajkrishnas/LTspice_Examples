# 00 · First circuit: an RC low-pass filter

**You will learn** to draw a circuit, run it, and read the answer three ways: at rest, over time, and over frequency.

**Before this:** install LTspice with [the setup guide](../../docs/setup.md).

![Schematic](img/rc-sweep.svg)

## The idea

A capacitor takes time to charge. `R1` limits how fast charge can reach `C1`, so the output follows slow
signals and ignores fast ones. That is a **low-pass filter**. `R2` stands for whatever you connect to the output.

One number describes it all, the **time constant** $\tau = R_1 C_1$.

## Predict

Work these out before you run anything.

1. **At rest** the capacitor carries no current, so the output is a divider: $V_{out} = \frac{R_2}{R_1+R_2} = 0.999$ of the input.
2. **Over time** the output reaches 63.2% of a step after $\tau = 1\,\text{k}\Omega \times 100\,\text{nF} = 0.1$ ms.
3. **Over frequency** the output falls to 70.7% (−3 dB) at $f_c = \frac{1}{2\pi (R_1 \parallel R_2) C_1} = 1593$ Hz, where the phase is −45°.

## Simulate

Open `rc-step.asc` and press **Run** (Alt+R). Click the `in` and `out` wires to plot them.

![Step response](img/step.png)

`rc-sweep.asc` is the same circuit with a different command. Apart from the `.meas` and `.options` lines, only two things changed:

| | Over time | Over frequency |
|---|---|---|
| Command | `.tran 1.5m` | `.ac dec 100 10 1Meg` |
| Source | `PULSE(0 1 0 1u 1u 2m)`, a step | `AC 1`, a sine wave of size 1 at every frequency |

![Frequency response](img/sweep.png)

`.meas` lines read numbers off the curves for you. Press **Ctrl+L** after a run to see them.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Time to reach 63.2% | 100 µs | **101 µs** | ±2% of hand value | ✅ |
| Final output | 999 mV | **999 mV** | ±0.2% of hand value | ✅ |
| Gain at 10 Hz | 0.999 V/V | **0.999 V/V** | ±0.2% of hand value | ✅ |
| -3 dB frequency | 1.59 kHz | **1.59 kHz** | ±1% of hand value | ✅ |
| Phase at that frequency | -45° | **-44.9°** | ±1% of hand value | ✅ |
<!-- /results -->

## Draw it yourself

Now build `rc-step.asc` from an empty page. `Esc` ends each step, and `Ctrl+Z` undoes a mistake.

![The circuit to draw](img/rc-step.svg)

1. **File** → **New Schematic** (`Ctrl+N`). Save it with `Ctrl+S` in a folder of your own.
2. Press `V` and click to place the source on the left.
3. Press `R`, then `Ctrl+R` to turn the resistor on its side, and place `R1`. Place `R2` upright on the right.
4. Press `C` and place `C1` between them.
5. Press `G` and put a ground under `V1`, `C1` and `R2`. LTspice needs one node called ground to measure voltages from.
6. Press `W` and draw the wires. Click where a wire starts, at each corner, and where it ends.
7. Press `N`, type `in`, and click the wire between `V1` and `R1`. Do the same with `out` on the wire after `R1`.
8. Set the values. Right-click the text `R`, `C` or `V` next to each part and type over it:

   | Part | Value |
   |---|---|
   | `R1` | `1k` |
   | `R2` | `1Meg` |
   | `C1` | `100n` |
   | `V1` | `PULSE(0 1 0 1u 1u 2m)`: from 0 V to 1 V, no delay, 1 µs to rise, 1 µs to fall, 2 ms high |

9. Press `.`, type `.tran 1.5m`, and click an empty spot to place it. Add `.meas tran tau WHEN V(out)=0.632` the same way.
10. Press `Alt+R` to run, then click the `out` wire. You should see the curve above, and `Ctrl+L` should show `tau` at 101 µs.

If it does not run, press `Ctrl+U`. LTspice then marks every pin that is not connected.

## Find the bug

`bug.asc` looks identical, but almost nothing comes out. Open it, run it, and find the one wrong value
before you look below.

<details><summary>Answer</summary>

`R2` says `1M`. LTspice ignores upper and lower case, and `M` means **milli**, so the load is 0.001 Ω: a short
circuit. One megohm is written `1Meg`. This catches nearly everyone once.

| You write | You get |
|---|---|
| `1m` or `1M` | 0.001 |
| `1Meg` | 1 000 000 |
| `1u` | 0.000 001 |
| `1F` on a capacitor | 1 **femto**farad, not 1 farad |

</details>

## Try it

1. Make `C1` ten times bigger in both files. Predict $\tau$ and $f_c$ first. In `rc-step.asc`, also change `2m` to `20m` in the source and use `.tran 15m`.
2. Swap `R1` and `C1`. What kind of filter is it now?
3. Set `R2` to `1k` in `rc-sweep.asc`. Why do the gain **and** the corner frequency change? The `fc` line looks for 0.707, which the output never reaches now, so change `1/sqrt(2)` to `gain/sqrt(2)` in it.

<details><summary>Answers</summary>

1. $\tau$ is 1 ms and $f_c$ is 159 Hz. Ten times the charge has to pass through the same `R1`, so everything is ten times slower.
2. A **high-pass** filter. The capacitor now blocks slow signals, so the gain is 0.0063 at 10 Hz and almost 1 at 100 kHz. The corner stays at 1593 Hz, but the phase there is +45°.
3. The gain at 10 Hz is 0.5, because two equal resistors halve the input. The corner moves up to 3183 Hz: the capacitor sees $R_1 \parallel R_2 = 500$ Ω, half of what it saw before.

</details>

**Next:** [01 · Circuit basics](../01-circuit-basics)
