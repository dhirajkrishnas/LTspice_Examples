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
- **Big signals:** a sine of peak $V_p$ needs a slope of $2\pi f V_p$. For 10 V at 20 kHz that is 1.27 V/µs, **five times** more than the op-amp can manage.
  The output becomes a triangle that climbs for a quarter of a period: $0.25 \times 12.5 = 3.1$ V.
- **Offset:** 10 µV × 10.09 = 0.1 mV. Harmless here, but a gain of 1000 would make it 10 mV.

## Simulate

![Gain](img/gain.png)
![Slew limiting](img/slew.png)

20 kHz is well inside the 79 kHz bandwidth, yet the big signal is destroyed. **`.ac` cannot show this.** It
treats the circuit as linear, so it knows nothing about slew rate or supply rails. Always run a `.tran` at full
signal size too.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Gain | 10.1 V/V | **10.1 V/V** | ±0.5% of hand value | ✅ |
| Bandwidth | 79 kHz | **91.4 kHz** | ±25% of hand value | ✅ |
| Output peak, 50 mV input | 490 mV | **493 mV** | ±8% of hand value | ✅ |
| Output peak, 1 V input | 3.1 V | **3.41 V** | ±25% of hand value | ✅ |
| Fastest output, 1 V input | 250 kV/s | **248 kV/s** | ±25% of hand value | ✅ |
<!-- /results -->

## Find the bug

In `bug.asc`, the output sits near a supply rail and ignores the input. All the resistors are right.

<details><summary>Answer</summary>

The `+` and `−` inputs are swapped. The feedback now **pushes the output further** in whatever direction it is already moving, until it hits a rail.
That makes the circuit a comparator with memory (a Schmitt trigger). Feedback for an amplifier must return to the `−` input.

</details>

## Try it

1. Swap in an `LT1007`. It has 8 MHz of GBW and slews at 2.5 V/µs. Is the 1 V input clean now?
2. What is the largest 20 kHz output the LT1001 can give without slewing? (Set $2\pi f V_p$ equal to the slew rate.)
3. Set `V1` and `V2` to 5 V. How close to the rails does the output get?

**Next:** [06 · When the simulator lies](../06-when-the-simulator-lies)
