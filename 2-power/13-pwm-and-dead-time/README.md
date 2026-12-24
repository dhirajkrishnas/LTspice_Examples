# 13 · PWM and dead time

**You will learn** how a comparator turns a smooth sine into switching pulses, and how to stop two switches from shorting the supply.

**Before this:** [12 · Sine and triangle](../12-sine-and-triangle)

## PWM: a sine hidden in pulses

![Unipolar PWM](img/unipolar.svg)

Compare a sine with a triangle. While the sine is higher, the output is on. A taller sine keeps it on for longer, so the
**average** follows the sine. This is pulse-width modulation (PWM).

A full bridge has two legs. The load sits **between** them, so it can see +48 V, 0 V or −48 V. Here one leg follows the sine and the
other follows its mirror image (**unipolar** PWM).

$$V_{out,peak} = \frac{V_{sine}}{V_{triangle}} \times V_{dc} = \frac{1.77}{2.5} \times 48 = 34\text{ V} \quad (24\text{ V rms})$$

Both legs carry the same 40 kHz noise, and it cancels between them. The lowest noise left is near **80 kHz**, so the output filter can be smaller.

![Spectrum](img/spectrum.png)

## Dead time: never both on

The two switches of a leg connect the 48 V supply to ground. If both are on, even for 50 ns, hundreds of amps flow (**shoot-through**).
Real switches take time to turn off, so each one must wait before it turns on.

![Dead-time circuit](img/dead-time.svg)

- Turning **on**, the signal must charge `C1` through `R1`, which is slow: $RC\ln\frac{5}{5-3} = 0.92 \times 220\text{ ns} = 202$ ns.
- Turning **off**, `D1` empties `C1` at once.

![Dead time](img/dead-time.png)

Dead time has a price. The output loses about $2 \times t_d \times f \times V_{dc} = 2 \times 0.2\,µ \times 40k \times 48 = 0.77$ V, and the loss changes sign with the
current. This bends the sine near zero crossings. The [control loop](../15-control-loop) removes most of it.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| 50 Hz output, peak | 34 V | **34 V** | ±1% of hand value | ✅ |
| Noise near 40 kHz, one leg | – | **22.6 V** | at least 10 V | ✅ |
| Noise near 40 kHz, between legs | – | **7.59 mV** | at most 500 mV | ✅ |
| Gap before the high switch turns on | 202 ns | **195 ns** | ±10% of hand value | ✅ |
| Gap before the low switch turns on | 202 ns | **206 ns** | ±10% of hand value | ✅ |
| Both on at once | – | **0 V** | at most 100 mV | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` has the same parts, but both switches are on together at every edge.

<details><summary>Answer</summary>

Both diodes are reversed. Now turning **on** is instant and turning **off** is slow, exactly the wrong way round. On a real board this destroys both MOSFETs at first power-up.
Always look at the gate signals with the 48 V supply **off**.

</details>

## Try it

1. A real 74HC14 may switch anywhere from about 45% to 70% of its supply. What range of dead time does that give?
2. Set the sine to 2.7 V, taller than the triangle. What happens to the output?
3. Give both legs the same sine. What is the output, and why?

**Next:** [14 · Half-bridge](../14-half-bridge)
