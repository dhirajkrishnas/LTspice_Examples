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
- **Inductor ripple:** $\Delta I = \frac{V_{out}(1-D)T}{L} = \frac{12 \times 0.75 \times 10\,µ}{68\,µ} = 1.32$ A
- **Output ripple:** $\frac{\Delta I}{8 f C} = \frac{1.32}{8 \times 100k \times 47\,µ} = 35$ mV

**At light load** the inductor current falls to zero before the cycle ends, and the diode stops it from reversing. This is
**discontinuous mode**, where $V_{out} = \frac{2V_{in}}{1+\sqrt{1+8L/(R\,T\,D^2)}}$. For 100 Ω that gives **23.3 V**, twice the full-load value. This is why real converters need feedback ([lesson 15](../15-control-loop)).

![Buck current](img/buck.png)

## The boost

![Boost](img/boost.svg)

The same three parts, rearranged. With $D = 0.5$, 12 V in gives 24 V minus the diode drop. Power is conserved, so the input current is about twice the output current.

## The inductor

$$L = \frac{\mu_0 N^2 A}{l_g} \qquad I_{sat} = \frac{B_s\, l_g}{\mu_0 N}$$

20 turns on a 120 mm² ferrite core with a 0.5 mm air gap gives **121 µH**, and saturates at **8 A**. Beyond that, the core cannot hold more magnetic field and the
inductor becomes little more than a piece of wire.

![Core](img/saturation.svg)
![Saturation](img/saturation.png)

LTspice models real cores: give an inductor `Hc`, `Br`, `Bs`, area, lengths and turns instead of a value.
**An ordinary `L` never saturates**, so always check its peak current against the datasheet yourself.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Output, 2.4 Ω load | 11.6 V | **11.6 V** | ±2% of hand value | ✅ |
| Inductor ripple, peak to peak | 1.32 A | **1.35 A** | ±5% of hand value | ✅ |
| Output ripple, peak to peak | 35 mV | **38.1 mV** | ±20% of hand value | ✅ |
| Efficiency | – | **95.7%** | at least 93% | ✅ |
| Output, 100 Ω load | 23.3 V | **22.3 V** | ±6% of hand value | ✅ |
| Boost output | 23.5 V | **23.4 V** | ±3% of hand value | ✅ |
| Boost input current | 3.92 A | **3.95 A** | ±4% of hand value | ✅ |
| Inductance at low current | 121 µH | **111 µH** | ±10% of hand value | ✅ |
| Ideal inductor after 24 µs | 9.5 A | **9.47 A** | ±2% of hand value | ✅ |
| Real core after 24 µs | – | **320 A** | at least 15 A | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` has the same parts and the same gate pulses. It delivers 2 V at 17% efficiency. Look at what the gate source is connected to.

<details><summary>Answer</summary>

The gate source is tied to **ground** instead of the switch node. A MOSFET responds to the voltage between gate and **source**, and the source
rises when the switch turns on. A 12 V gate can lift the source only to about 9 V. The MOSFET is never
fully on, and burns the difference as heat. Every "high-side" switch needs a drive that floats with its source. [Lesson 14](../14-half-bridge) shows the usual solution.

</details>

## Try it

1. Replace the diode with a second MOSFET, driven when the first is off. How much efficiency do you gain?
2. What is the lightest load that keeps the buck in continuous mode? (Set the load current to $\Delta I/2$.)
3. Change `Lg` to 1 mm. What happens to the inductance and to the saturation current?
4. Open `examples/Applications` in your LTspice folder and find a real buck controller, such as the LT8609. Which parts do you recognise?

**Next:** [11 · Sensing](../11-sensing)
