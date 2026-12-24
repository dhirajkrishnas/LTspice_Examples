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
- **Ripple:** the load takes about $15/47 = 0.32$ A. Between peaks (10 ms) the capacitor loses
  $\Delta V \approx \frac{I}{2 f C} = \frac{0.32}{2 \times 50 \times 2200\,µ} = 1.45$ V.
  This assumes the capacitor discharges for the full 10 ms, so the real ripple is smaller.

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
| Ripple | 1.45 V | **1.08 V** | ±30% of hand value | ✅ |
| Peak diode current, running | – | **2.03 A** | 1 A to 5 A | ✅ |
| Peak capacitor current at switch-on | – | **8.73 A** | 5 A to 60 A | ✅ |
<!-- /results -->

The ripple is a quarter smaller than the estimate, so its limit is wide. In the simulation the diodes conduct for about 2.4 ms of every 10 ms. The capacitor
only discharges for the other 7.6 ms, which gives $0.32 \times 7.6\,\text{ms} / 2200\,\text{µF} = 1.1$ V. An estimate that is too high is safe here: a quick formula tells you the capacitor is the right size, and the simulation gives the number.

## Find the bug

`bug.asc` has one part fitted the wrong way round. The output almost disappears, and two diodes carry far too much current. Which part is it?

<details><summary>Answer</summary>

`D4` is reversed. For half of every cycle, `D4` and another diode (`D3`) connect the source straight across itself.
In LTspice little more than the source's 0.3 Ω limits the current, which reaches 40 A. The output never gets above 1.8 V, because `D4` holds that
end of the source within about 2.5 V of ground, and the other half-cycle has no way back to the source. On a bench, this is the moment something smokes. If a
rectifier runs hot with no load, check diode directions first.

</details>

## Try it

1. Double `C1`. The ripple halves. What happens to the diode pulses while running, and to the first one at switch-on?
2. Replace the diodes with `1N5819` Schottky types. How much voltage do you gain?
3. Raise the frequency to 50 kHz: use `SINE(0 17 50k)`, `C1` = `47u` and `.tran 0 1m 0 20n`. Plot `I(D1)`. What is wrong with it, and which parameter of the `1N4007` model is the cause?

<details><summary>Answers</summary>

1. While running, almost nothing: 2.03 A becomes 2.06 A, because the load still needs the same charge in every cycle. At switch-on, the peak current into `C1` rises from 8.7 A to 13.9 A. A bigger capacitor is harder on the diodes and the fuse every time you switch on.
2. About 0.9 V: the peak rises from 14.8 V to 15.7 V. The current passes two diodes, and each drops about 0.45 V less.
3. The current runs **backwards**, down to about -8 A, after each forward pulse. `TT=5u` is the transit time: the diode needs microseconds to stop conducting, and half a cycle is only 10 µs. The `1N5819` model has no `TT`, and with it the reverse current almost disappears.

</details>

**Next:** [04 · Transistors](../04-transistors)
