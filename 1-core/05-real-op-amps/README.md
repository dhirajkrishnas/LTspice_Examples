# 05 · Real op-amps: bandwidth, slew rate and offset

**You will learn** the three limits that separate a real op-amp from the ideal one, and how to check each before you choose a part.

**Before this:** [04 · Transistors](../04-transistors)

![Schematic](img/gain.svg)

## The idea

With an ideal op-amp, two rules solve every circuit: **no current flows into the inputs**, and **feedback makes both inputs equal**.
For this non-inverting amplifier they give $\text{gain} = 1 + R_2/R_1 = 10.09$.

A real op-amp follows those rules only up to a point:

| Limit | What it means | LT1001 |
|---|---|---|
| **Gain-bandwidth (GBW)** | gain × bandwidth is constant | 0.8 MHz |
| **Slew rate** | the fastest the output can move | 0.25 V/µs |
| **Offset** | a small error voltage at the input, multiplied by the gain | 10 µV typical |

The LT1001 is a precision part: very accurate, and slow.

## Predict

- **Bandwidth:** $0.8\,\text{MHz} / 10.09 = 79$ kHz.
- **Small signals:** 50 mV at 20 kHz gives $0.05 \times 10.09 / \sqrt{1 + (20/79)^2} = 0.49$ V.
- **Big signals:** a sine of peak $V_p$ needs a slope of $2\pi f V_p$. For 10 V at 20 kHz that is 1.27 V/µs, **five times** more than the op-amp can manage.
  The output becomes a triangle that climbs for a quarter of a period: $0.25 \times 12.5 = 3.1$ V.
- **Offset:** 10 µV × 10.09 = 0.1 mV. Harmless here, but a gain of 1000 would make it 10 mV. The LT1001 model has no offset, so LTspice will not show it.

## Simulate

![Gain](img/gain.png)
![Slew limiting](img/slew.png)

20 kHz is well inside the 79 kHz bandwidth, yet the big signal is destroyed. **`.ac` cannot show this.** It
treats the circuit as linear, so it knows nothing about slew rate or supply rails. Always run a `.tran` at full
signal size too. The run lasts 1 ms because the triangle starts off-centre and needs time to settle; the plot shows the end of it.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Gain | 10.1 V/V | **10.1 V/V** | ±0.5% of hand value | ✅ |
| Bandwidth | 79 kHz | **91.4 kHz** | ±20% of hand value | ✅ |
| Output peak, 50 mV input | 490 mV | **493 mV** | ±8% of hand value | ✅ |
| Output peak, 1 V input | 3.1 V | **3.04 V** | ±10% of hand value | ✅ |
| Fastest output, 1 V input | 0.25 V/µs | **0.248 V/µs** | ±10% of hand value | ✅ |
<!-- /results -->

Why is the simulated bandwidth 16% higher? The LT1001 model has a GBW of 0.85 MHz, not 0.8, which gives 84 kHz.
It also adds extra delay near 2 MHz, as a real op-amp does. The delay lifts the gain a little near the corner and moves the −3 dB point to 91 kHz.
A GBW from a datasheet is only a typical value, so never design close to it.

## Find the bug

In `bug.asc`, the output sits near a supply rail and ignores the input. All the resistors are right.

<details><summary>Answer</summary>

The `+` and `−` inputs are swapped. The feedback now **pushes the output further** in whatever direction it is already moving, until it hits a rail.
That makes the circuit a comparator with memory (a Schmitt trigger). Feedback for an amplifier must return to the `−` input.

</details>

## Try it

1. In `big-signal.asc`, delete `U1` and put an `LT1007` in the same place. Its datasheet gives a GBW of 8 MHz and a slew rate of 2.5 V/µs. Is the 1 V input clean now?
2. What is the largest 20 kHz output the LT1001 can give without slewing? (Set $2\pi f V_p$ equal to the slew rate.)
3. In `big-signal.asc`, set `V1` and `V2` to 5 V. Slow the input down to 100 Hz, so that slew rate plays no part, and use `.tran 0 20m`. Change the `FROM` time in both `.meas` lines to `10m`. How close to the rails does the output get?

<details><summary>Answers</summary>

1. Yes. The output is a clean 10.1 V sine with about 0.04% distortion. It needs 1.27 V/µs, and the LT1007 has twice that.
2. $V_p = 0.25 \times 10^6 / (2\pi \times 20000) = 2.0$ V. Check it with a 0.2 V input: the output peak is 1.95 V, already with 3% distortion. The limit is soft, so stay well below it.
3. It stops at ±4.04 V, about 1 V from each rail. The LT1001 is not a rail-to-rail op-amp.

</details>

**Next:** [06 · When the simulator lies](../06-when-the-simulator-lies)
