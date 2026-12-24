# 02 · RLC circuits: resonance and damping

**You will learn** why circuits ring, how to predict the overshoot, and how to stop it.

**Before this:** [01 · Circuit basics](../01-circuit-basics)

![Schematic](img/rlc-step.svg)

## The idea

An inductor stores energy as current, a capacitor stores it as voltage, and together they pass it back and forth.
Resistance is the only thing that takes energy out. Too little of it and the circuit **rings**.

Three numbers describe it:

| | Formula | Here |
|---|---|---|
| Resonant frequency | $f_0 = \frac{1}{2\pi\sqrt{LC}}$ | 5033 Hz |
| Characteristic impedance | $Z_0 = \sqrt{L/C}$ | 3.16 Ω |
| Damping ratio | $\zeta = \frac{R}{2Z_0}$ | 0.079, 1.0 and 2.5 |

$\zeta = 1$ is **critical damping**, the fastest response with no overshoot. It happens at $R = 2Z_0 = 6.32$ Ω.

This `L` and `C` are the output filter of the [inverter project](../../4-projects/inverter), so you will meet these numbers again.

## Predict

For $R = 0.5$ Ω:

- Overshoot: $e^{-\pi\zeta/\sqrt{1-\zeta^2}} = 78.0\%$
- Ringing period: $\frac{1}{f_0\sqrt{1-\zeta^2}} = 199$ µs
- Peak gain: $\frac{1}{2\zeta\sqrt{1-\zeta^2}} = 6.34$, close to $Q = Z_0/R$
- Far above resonance the gain is $(f_0/f)^2$, so at 80 kHz it is 0.00397

## Simulate

`.step param R list 0.5 6.32 16` runs the circuit three times. `{R}` in curly brackets makes the resistor use the parameter.

![Step response](img/step.png)
![Frequency response](img/sweep.png)

The two plots show the same thing. **A tall peak in frequency is long ringing in time.**

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Overshoot with R = 0.5 Ω | 78% | **77.9%** | ±1% of hand value | ✅ |
| Ringing period with R = 0.5 Ω | 199 µs | **199 µs** | ±1% of hand value | ✅ |
| Overshoot with R = 6.32 Ω | – | **0%** | at most 0.5% | ✅ |
| Peak gain with R = 0.5 Ω | 6.34 V/V | **6.33 V/V** | ±1% of hand value | ✅ |
| Gain at 80 kHz | 0.00397 V/V | **0.00397 V/V** | ±3% of hand value | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` has the same `R`, `L` and `C`, yet the ringing has almost gone. Is the circuit fixed?

<details><summary>Answer</summary>

No. The source now takes **0.6 ms** to rise instead of 1 µs, three ringing periods. A gentle input does not shake the circuit
hard enough to show the problem, which is still there. To test for ringing, use an edge much faster than
the ringing period.

</details>

## Try it

1. Real filters cannot waste power in a 6 Ω series resistor. Put `R = 0.5`, then add 5.6 Ω in series with 47 µF across `C1`. What happens to the peak?
2. Which change halves $f_0$: doubling `L`, or multiplying it by four?
3. Add `.meas tran tsettle` to find when the output last leaves 0.95 to 1.05 V.

**Next:** [03 · Diodes and rectifiers](../03-diodes-and-rectifiers)
