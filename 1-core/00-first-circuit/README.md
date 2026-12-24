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

`rc-sweep.asc` is the same circuit with a different command. Only two things changed:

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

## Find the bug

`bug.asc` looks identical, but almost nothing comes out. Open it, run it, and find the one wrong character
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

1. Make `C1` ten times bigger. Predict both $\tau$ and $f_c$ first.
2. Swap `R1` and `C1`. What kind of filter is it now?
3. Set `R2` to `1k`. Why do the gain **and** the corner frequency change?

**Next:** [01 · Circuit basics](../01-circuit-basics)
