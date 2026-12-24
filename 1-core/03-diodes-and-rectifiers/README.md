# 03 · Diodes and rectifiers

**You will learn** how a diode really behaves, and how to turn AC into DC and predict the ripple.

**Before this:** [02 · RLC and damping](../02-rlc-and-damping)

## The idea

A diode conducts one way. Its current grows **exponentially** with voltage, so the voltage barely moves:

$$V_D \approx n V_T \ln(I/I_S), \qquad V_T = 25.9\text{ mV at 27 °C}$$

Ten times the current adds $n V_T \ln 10$. This 1N4148 model has $n = 1.752$, which gives 104 mV.

![Diode curve](img/curve.png)

A **bridge** of four diodes sends both halves of a sine wave the same way. The capacitor then holds the voltage up between peaks.

![Rectifier](img/rectifier.svg)

## Predict

- **Peak output:** 17 V minus two diode drops of about 0.9 V each, so 15.2 V.
- **Ripple:** the load takes about $15/47 = 0.31$ A. Between peaks (10 ms) the capacitor loses
  $\Delta V \approx \frac{I}{2 f C} = \frac{0.31}{2 \times 50 \times 2200\,µ} = 1.42$ V.
  This assumes the capacitor discharges for the full 10 ms, so the real ripple is a bit smaller.

## Simulate

![Rectifier waveforms](img/rectifier.png)

Look at the lower plot. The load takes a steady 0.3 A, but the diodes carry all of it in short pulses that are **several times larger**. The first pulse, which fills an empty capacitor, is larger again.
Diodes, fuses and transformers must be chosen for the pulses, not the average.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Forward voltage at 1 mA | – | **585 mV** | 550 mV to 650 mV | ✅ |
| Extra voltage for 10 times the current | 104 mV | **104 mV** | ±2% of hand value | ✅ |
| Peak output | 15.2 V | **14.8 V** | ±3% of hand value | ✅ |
| Ripple | 1.42 V | **1.08 V** | ±30% of hand value | ✅ |
| Peak diode current, running | – | **2.03 A** | 1 A to 5 A | ✅ |
| Peak capacitor current at switch-on | – | **8.73 A** | 5 A to 60 A | ✅ |
<!-- /results -->

The ripple estimate is deliberately pessimistic, so its limit is wide. That is normal: a quick formula tells you the capacitor is the right size, and the simulation gives the number.

## Find the bug

`bug.asc` has one part fitted the wrong way round. The output is lower, and one current is far too big. Which part?

<details><summary>Answer</summary>

`D4` is reversed. For half of every cycle, `D4` and another diode connect the source straight across itself.
In LTspice only the source's 0.3 Ω limits the current. On a bench, this is the moment something smokes. If a
rectifier runs hot with no load, check diode directions first.

</details>

## Try it

1. Double `C1`. The ripple halves. What happens to the peak diode current, and why is that a problem?
2. Replace the diodes with `1N5819` Schottky types. How much voltage do you gain?
3. Raise the frequency to 50 kHz. Which model parameter makes the `1N4007` a poor choice there? (Look for `TT`.)

**Next:** [04 · Transistors](../04-transistors)
