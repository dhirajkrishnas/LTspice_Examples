# 08 · Noise and tolerance

**You will learn** how small a signal your circuit can handle, and how to design so that every copy works, not just the first.

**Before this:** [07 · Loop gain and stability](../07-loop-gain-and-stability)

## Part 1: noise

![Schematic](img/noise.svg)

Every resistor makes random noise: $e_n = \sqrt{4kTR}$. Remember one number: **1 kΩ makes 4 nV/√Hz**.
Op-amps add voltage noise and current noise of their own. Independent noises add as **squares**, so the largest one wins.

**Predict** the noise at the input of this ×101 amplifier:

| Source | nV/√Hz |
|---|---:|
| LT1007 voltage noise | 2.5 |
| `R1` in parallel with `R2` (99 Ω) | 1.28 |
| LT1007 current noise through 99 Ω | 0.04 |
| **Total**, $\sqrt{2.5^2 + 1.28^2}$ | **2.8** |

The output has 101 times that: 283 nV/√Hz. Bandwidth is $8\,\text{MHz}/101 = 79$ kHz, and a gentle single-pole roll-off
lets through 1.57 times as much noise power as a sharp one. So the total is $283\,\text{nV} \times \sqrt{1.57 \times 79k} = 100$ µV rms.

**Simulate** with `.noise V(out) V3 dec 100 10 10Meg`. Plot `V(onoise)` for noise at the output and `V(inoise)` for the same noise referred to the input.

![Noise](img/noise.png)

## Part 2: tolerance

![Tolerance](img/tolerance.svg)

A 1% resistor and a 5% capacitor set a corner frequency. How far off can it be?

- **Worst case:** both at their limits, about 6%.
- **Typical spread:** `mc(value, tol)` picks evenly between the limits, which has a standard deviation of tol/√3.
  Together: $\sqrt{1^2 + 5^2}/\sqrt{3} = 2.94\%$.

`.step param run 1 500 1` builds 500 random circuits. This is a **Monte Carlo** run.

![Histogram](img/histogram.png)

The capacitor does nearly all the damage. A 0.1% resistor here would be money wasted.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Input noise density at 10 kHz | 2.8 nV/√Hz | **2.63 nV/√Hz** | ±8% of hand value | ✅ |
| Output noise density at 10 kHz | 283 nV/√Hz | **265 nV/√Hz** | ±8% of hand value | ✅ |
| Total output noise | 100 µV | **111 µV** | ±20% of hand value | ✅ |
| Spread of the corner (standard deviation) | 2.94% | **2.97%** | ±12% of hand value | ✅ |
| Largest error among 500 circuits | – | **6.21%** | 4.5% to 6.4% | ✅ |
<!-- /results -->

The density is a little low because the LT1007 model has 2.3 nV/√Hz of voltage noise, not 2.5. The total is still higher than by hand, because the
model is faster than the datasheet's typical 8 MHz: its bandwidth here is 122 kHz, not 79 kHz, and more bandwidth lets more noise through.

## Find the bug

`bug.asc` has the same gain of 101 and the same op-amp, but it is several times noisier. Why?

<details><summary>Answer</summary>

The resistors are 100 times larger. 10 kΩ makes 12.8 nV/√Hz, which buries the op-amp's 2.5. The op-amp's current noise
now flows through 10 kΩ as well. **A low-noise op-amp needs low-value resistors around it.** The cost is a higher load current.

</details>

## Try it

1. In `bug.asc`, replace `U1` with an `LTC6241` and set both supplies to 2.5 V (its limit is 6 V in total). CMOS inputs have almost no current noise. How much does that help?
2. Replace `mc` with `gauss` in `tolerance.asc`: `{100n*(1+gauss(0.05/3))}`. How does the histogram change shape?
3. Real capacitors also drift with temperature and voltage. Add ±10% for that: `{mc(100n,0.05)*mc(1,0.1)}`. How much does a 5% capacitor still gain you over a 10% one?

<details><summary>Answers</summary>

1. It does not help: 14.5 nV/√Hz instead of 13.6. The noise of the 10 kΩ (12.8) dominates, and the LTC6241 has more voltage noise (about 7). CMOS wins when the resistors are very large: with `R1` = 1 MΩ and `R2` = 100 MΩ the LT1007 gives 418 nV/√Hz and the LTC6241 only 126.
2. It changes from a flat top with steep sides to a bell shape. The spread falls from 3.0% to 1.8%, and twice as many circuits land within 1% of the target. But the bell has tails: about 1 capacitor in 400 is now more than 5% off.
3. Not much. The spread is 6.6% with the 5% part and 8.5% with a 10% part, because the drift dominates. A capacitor that does not drift (type C0G) helps more than a tighter tolerance.

</details>

**Next:** [09 · Filters and driving an ADC](../09-filters-and-adc-driving)
