# 21 · Bandgap reference

**You will learn** how a chip makes a voltage that does not change with temperature or supply, using only parts that do.
**Before this:** [18 · Current mirrors](../18-current-mirrors), [20 · Two-stage op-amp](../20-two-stage-op-amp)

Every regulator, converter and sensor compares against something. On a chip that something is usually a **bandgap reference**, and it always comes out near **1.2 V**, the bandgap of silicon.

![Bandgap](img/temperature.svg)

## The idea

Add two voltages with opposite temperature behaviour:

| | At 27 °C | Slope |
|---|---:|---|
| Base-emitter voltage of `X16` | 0.72 V | **falls** about 1.7 mV/°C |
| Difference between a small and an 8 times larger PNP | $V_T \ln 8 = 54\ mV$ | **rises** 0.18 mV/°C |

Multiply the second by 9 and the slopes cancel:

$$V_{ref} = V_{BE} + \frac{X18}{X17} \cdot V_T \ln 8 = 0.72 + 9.05 \times 54\ mV = 1.21\ V$$

How the circuit does it:

1. The amplifier (`X5` to `X9`) adjusts the current until `va` = `vb`.
2. Then `X17` has exactly the 54 mV difference across it, which sets the current.
3. `X3` copies that current into `X18`, which is the same kind of resistor, 9 times longer. **The resistor's own error cancels**, because only the ratio counts.
4. `X10` to `X12` start the circuit, as in lesson 18.

It uses 3.3 V transistors: the inputs sit near 0.7 V, and a PMOS pair cannot reach that from 1.8 V.

## Predict

The amplifier's input error is added to the 54 mV, so it is multiplied by 9 as well. With an input error of 2 mV, how far off is the output?

## Results

![Temperature](img/temperature.png)
![Start-up](img/start-up.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Reference voltage at 27 °C | 1.21 V | **1.21 V** | ±1% of hand value | ✅ |
| Drift from -40 to 125 °C | – | **13.2 ppm/ °C** | at most 30 ppm/ °C | ✅ |
| Works from a supply of | – | **1.67 V** | at most 2.2 V | ✅ |
| Change per volt of supply | – | **228 µV** | at most 2 mV | ✅ |
| Highest voltage during start-up | – | **1.21 V** | at most 1.25 V | ✅ |
| Voltage after start-up | 1.21 V | **1.21 V** | ±1% of hand value | ✅ |
| Spread between chips (standard deviation) | 1.5% | **1.49%** | ±35% of hand value | ✅ |
| Supply rejection at 1 kHz | – | **75.9 dB** | at least 60 dB | ✅ |
| Supply rejection at 1 MHz | – | **35.2 dB** | at least 25 dB | ✅ |
<!-- /results -->

![Mismatch](img/mismatch.png)

**Look at the last chart.** A single simulation says 1.214 V. With realistic mismatch, chips differ by ±3% (two sigma), because no two transistors are identical. That is why the matched transistors are so large:
with a quarter of their area this circuit spread by 3.5% instead of 1.5%. Products add a trim: a few switches that adjust `X18` after production.

## Find the bug

The start-up circuit in `bug.asc` was made stronger "to be safe". The temperature sweep is still perfect. The product does not work.

<details><summary>Answer</summary>

`X10` is now `w=2 l=1` instead of `w=0.42 l=8`. It pulls so hard that the reference overshoots to 2 V. The amplifier then cuts the current completely, the reference falls,
and the start-up circuit kicks again. It hunts forever. A start-up circuit must be just strong enough.
DC analysis cannot show this. Only a `.tran` from zero volts can.

</details>

## Try it

1. Change `X18` to `l=93` and then `l=97`. Which way does the curve tilt? This is how the best value was found.
2. Set `corner=2`. The voltage moves by a few millivolts, although the resistors and transistors changed by 10% and more. Why so little?
3. Give `X15` a `mult` of 24. What must `X18` become? What is the advantage?

**Next:** [22 · Corners and mismatch](../22-corners-and-mismatch)
