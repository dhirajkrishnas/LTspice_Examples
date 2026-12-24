# 10 · DC-DC converters and magnetics

**You will learn** how switching converters change voltage without wasting it, and how to size an inductor that does not saturate.

**Before this:** the [core lessons](../../1-core), above all 02, 04 and 06.

## The idea

A linear regulator turning 48 V into 12 V burns three quarters of its input as heat. A **buck converter** instead switches
the input fully on and fully off, very fast. An ideal switch loses no power in either state. An inductor and a capacitor then smooth the pulses to their average.

![Buck](img/buck.svg)

One fact explains every switching converter: **in steady state, the average voltage across an inductor is zero**. (Otherwise its current would keep growing.)

| Converter | Output, with duty cycle $D$ |
|---|---|
| Buck (down) | $D \times V_{in}$ |
| Boost (up) | $V_{in} / (1-D)$ |

## Predict

The buck runs at 100 kHz with $D = 0.25$. The diode drops about 0.5 V while it conducts.

- **Output:** $0.25 \times 48 - 0.75 \times 0.5 = 11.6$ V
- **Inductor ripple:** while the switch is off, the inductor sees the output plus the diode drop, 12.1 V. So $\Delta I = \frac{12.1 \times (1-D)T}{L} = \frac{12.1 \times 0.75 \times 10\,µ}{68\,µ} = 1.34$ A
- **Output ripple:** $\frac{\Delta I}{8 f C} = \frac{1.34}{8 \times 100k \times 47\,µ} = 35.6$ mV

**At light load** the inductor current falls to zero before the cycle ends, and the diode stops it from reversing. This is
**discontinuous mode**, where $V_{out} = \frac{2V_{in}}{1+\sqrt{1+8L/(R\,T\,D^2)}}$. For 100 Ω that gives **23.3 V**, twice the full-load value. This is why real converters need feedback ([lesson 15](../15-control-loop)).

LTspice gives 22.3 V. Once the current has stopped, the inductor rings with the capacitance of the switches (the small waves in the plot), and the next pulse starts slightly below zero. The formula ignores this.

![Buck current](img/buck.png)

## The boost

![Boost](img/boost.svg)

The same three parts, rearranged. With $D = 0.5$, 12 V in gives 24 V minus the diode drop. That is 23.5 V, and 1.96 A in the 12 Ω load. The inductor feeds the output for only half of the time, so the input current is twice as large: 3.92 A.

## The inductor

$$L = \frac{\mu_0 N^2 A}{l_g} \qquad I_{sat} = \frac{B_s\, l_g}{\mu_0 N}$$

20 turns on a 120 mm² ferrite core with a 0.5 mm air gap gives **121 µH**. (LTspice finds 111 µH, because the formula counts only the gap and not the core.) Ferrite cannot carry much more than a flux density of $B_s = 0.4$ T. The formula puts that limit at **8 A**. Beyond that, the
inductor becomes little more than a piece of wire.

The test puts 48 V across the inductor. After 24 µs an ideal 121 µH would carry $48 \times 24 / 121 = 9.5$ A. The real core has run away to 320 A.

**The limit is not sharp.** In this model the inductance is already down by a quarter at 6 A, and by half at 8 A. So keep the peak current well below $I_{sat}$.

![Core](img/saturation.svg)
![Saturation](img/saturation.png)

LTspice models real cores: give an inductor `Hc`, `Br`, `Bs`, area, lengths and turns instead of a value.
**An ordinary `L` never saturates**, so always check its peak current against the datasheet yourself.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Output, 2.4 Ω load | 11.6 V | **11.6 V** | ±2% of hand value | ✅ |
| Inductor ripple, peak to peak | 1.34 A | **1.35 A** | ±5% of hand value | ✅ |
| Output ripple, peak to peak | 35.6 mV | **38.1 mV** | ±20% of hand value | ✅ |
| Efficiency | – | **95.7%** | at least 93% | ✅ |
| Output, 100 Ω load | 23.3 V | **22.3 V** | ±6% of hand value | ✅ |
| Boost output | 23.5 V | **23.4 V** | ±3% of hand value | ✅ |
| Boost input current | 3.92 A | **3.95 A** | ±4% of hand value | ✅ |
| Inductance at low current | 121 µH | **111 µH** | ±10% of hand value | ✅ |
| Ideal inductor after 24 µs | 9.5 A | **9.47 A** | ±2% of hand value | ✅ |
| Real core after 24 µs | – | **320 A** | at least 15 A | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` has the same parts and the same gate pulses. It delivers 2 V into 2.4 Ω, at 17% efficiency. Look at what the gate source is connected to.

<details><summary>Answer</summary>

The gate source is tied to **ground** instead of the switch node. A MOSFET responds to the voltage between gate and **source**, and the source
rises when the switch turns on. A 12 V gate can lift the source only to about 9.5 V. The MOSFET is never
fully on, and burns the difference as heat. Every "high-side" switch needs a drive that floats with its source. [Lesson 14](../14-half-bridge) shows the usual solution.

</details>

## Try it

1. Replace `D1` with a second MOSFET: drain to `sw`, source to ground. Drive its gate with `PULSE(0 12 2.6u 10n 10n 7.3u 10u)`, so that it is on when the first is off, with a small gap between them. How much efficiency do you gain at 2.4 Ω?
2. What is the lightest load that keeps the buck in continuous mode? (Set the load current to $\Delta I/2$.)
3. Change `Lg` to 1 mm. What happens to the inductance and to the saturation current?
4. Open `examples/Applications` in your LTspice folder and find a real buck regulator, such as the LT8609. Which parts do you recognise? Where are the diode and the MOSFET?

<details><summary>Answers</summary>

1. It rises from 95.7% to 97.9%. The diode burned about 0.5 V × 4.8 A × 0.75 = 1.8 W. The resistance of the new MOSFET burns only about 0.1 W, and most of the loss that is left comes from switching. This is a **synchronous** buck.
2. About 0.67 A, which is 17 Ω. In simulation the current just touches zero at 17.4 Ω. At 25 Ω the output has already risen to 13.8 V.
3. The inductance halves to 60 µH, and the saturation current doubles to 16 A. The core can now store twice the energy, because the energy sits in the gap.
4. L1 is the inductor, C4 the output capacitor, and R2 with R3 the divider that feeds the output back. The LT8609 is a synchronous regulator: both switches are inside the chip, so there is no diode to find. C3 powers the gate of the upper switch, as in [lesson 14](../14-half-bridge).

</details>

**Next:** [11 · Sensing](../11-sensing)
