# 09 · Filters and driving an ADC

**You will learn** how to design an active filter, and how to connect a signal to an ADC without corrupting it.

**Before this:** [08 · Noise and tolerance](../08-noise-and-tolerance)

An ADC sampling at $f_s$ cannot tell a signal at $f$ from one at $f_s - f$. This is **aliasing**, and no software can undo it.
Anything above $f_s/2$ must be removed **before** the ADC.

## Part 1: the filter

![Low-pass](img/low-pass.svg)

One RC falls by 10 for each ten times in frequency. This **Sallen-Key** filter uses two, plus an op-amp, and falls by 100.
With equal resistors:

$$f_0 = \frac{1}{2\pi R\sqrt{C_1 C_2}} \qquad Q = \frac{1}{2}\sqrt{\frac{C_1}{C_2}}$$

$Q = 0.707$ gives the flattest possible response (**Butterworth**), so $C_1 = 2C_2$. With 1 nF, 2 nF and 11.3 kΩ, $f_0 = 9.96$ kHz.

![Filter response](img/filter.png)

## Part 2: the ADC input

![ADC input](img/adc-input.svg)

Inside most ADCs is a switch and a small capacitor (`S1`, `C2`). When the switch closes, the empty 30 pF capacitor grabs charge from
your 1 nF one, and the voltage dips:

$$\Delta V = 4 \times \frac{30}{1030} = 117\text{ mV}$$

It then recovers through $R$ with $\tau = R \times 1.03$ nF. For a 12-bit, 5 V ADC, half a step is 0.6 mV, so the
circuit needs $\ln(117/0.6) = 5.3$ time constants inside the 1 µs sampling time. That limits $R$ to about **180 Ω**.

With 300 Ω, $\tau = 309$ ns, and the error left is $117 \times e^{-1000/309} = 4.6$ mV: eight steps wrong.

![Kickback](img/kickback.png)

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Corner frequency | 9.96 kHz | **9.92 kHz** | ±2% of hand value | ✅ |
| Gain at 100 kHz | 0.0099 V/V | **0.00989 V/V** | ±5% of hand value | ✅ |
| Dip when the ADC samples, R = 300 Ω | 116 mV | **111 mV** | ±6% of hand value | ✅ |
| Error after 1 µs, R = 300 Ω | 4.6 mV | **4.79 mV** | ±12% of hand value | ✅ |
| Error after 1 µs, R = 100 Ω | – | **8.58 µV** | at most 600 µV | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` uses the right four values, but the corner is at 4 kHz and the response droops early.

<details><summary>Answer</summary>

`C1` and `C2` are swapped. $f_0$ depends on their product, so it does not change. $Q$ depends on their **ratio**, so it falls from 0.71 to 0.35.
The larger capacitor always goes in the feedback position.

</details>

## Try it

1. Make a 4th-order filter from two of these, with $Q$ = 0.54 and 1.31. What do you gain at 100 kHz?
2. In `adc-input.asc`, use 180 Ω. Is the error below 0.6 mV?
3. A bigger `C1` means a smaller dip. Why can it still be worse? (Think about lesson 07 and the op-amp that drives it.)

You now know the core. **Choose a path:**
[Power electronics →](../../2-power/10-dc-dc-converters) or [Chip design →](../../3-chip/17-sky130-transistors)
