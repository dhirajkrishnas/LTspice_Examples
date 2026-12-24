# 21 · Bandgap reference

**You will learn** how a chip makes a voltage that does not change with temperature or supply, using only parts that do.

**Before this:** [18 · Current mirrors](../18-current-mirrors), [20 · Two-stage op-amp](../20-two-stage-op-amp)

Every regulator, converter and sensor compares against something. On a chip that something is usually a **bandgap reference**, and it always comes out near **1.2 V**. That is the bandgap of silicon in electron-volts, extended down to absolute zero (at room temperature it is 1.12 eV).

![Bandgap](img/temperature.svg)

## The idea

Add two voltages with opposite temperature behaviour:

| | At 27 °C | Slope |
|---|---:|---|
| Base-emitter voltage of `X16` | 0.72 V | **falls** about 1.7 mV/°C |
| Difference between a small and an 8 times larger PNP | $V_T \ln 8 = 54\ mV$ | **rises** 0.18 mV/°C |

Multiply the second by 9 and the slopes cancel. The resistors set that factor. With their contacts, `X18` is 97.8 kΩ and `X17` is 10.8 kΩ, a ratio of 9.05:

$$V_{ref} = V_{BE} + \frac{X18}{X17} \cdot V_T \ln 8 = 0.72 + 9.05 \times 54\ mV = 1.21\ V$$

The lengths alone give 95/10.45 = 9.09. The contacts at the ends add about 110 Ω to each resistor, which counts more in the short one.

How the circuit does it:

1. The amplifier (`X5` to `X9`) adjusts the current until `va` = `vb`.
2. Then `X17` has exactly the 54 mV difference across it, which sets the current.
3. `X3` copies that current, about 5 µA, into `X18`, which is the same kind of resistor, 9 times longer. **The resistor's own error cancels**, because only the ratio counts.
4. `X10` to `X12` start the circuit, as in lesson 18.

It uses 3.3 V transistors and a 3.3 V supply: the inputs sit at 0.72 V, and the PMOS pair needs another 1.14 V from gate to source. That is 1.86 V already. With a 1.8 V supply the reference still works at 27 °C, but falls below 1.1 V at -40 °C.

## Predict

The amplifier's input error is added to the 54 mV, so it is multiplied by 9 as well. With an input error of 2 mV, how far off is the output?

<details><summary>Answer</summary>

About $2 \times 9 = 18\ mV$, or 1.5% of 1.21 V. The simulation gives 19 mV, because the larger current also raises the base-emitter voltage a little.

</details>

## Results

![Temperature](img/temperature.png)
![Start-up](img/start-up.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Reference voltage at 27 °C | 1.21 V | **1.21 V** | ±1% of hand value | ✅ |
| Drift from -40 to 125 °C | – | **13.2 ppm/°C** | at most 30 ppm/°C | ✅ |
| Supply at which it reaches 1.20 V | – | **1.67 V** | at most 2.2 V | ✅ |
| Change per volt of supply | – | **228 µV** | at most 2 mV | ✅ |
| Highest voltage during start-up | – | **1.21 V** | at most 1.25 V | ✅ |
| Voltage after start-up | 1.21 V | **1.21 V** | ±1% of hand value | ✅ |
| Spread between chips (standard deviation) | 1.4% | **1.49%** | ±30% of hand value | ✅ |
| Supply rejection at 1 kHz | – | **75.9 dB** | at least 60 dB | ✅ |
| Supply rejection at 1 MHz | – | **35.2 dB** | at least 25 dB | ✅ |
<!-- /results -->

![Mismatch](img/mismatch.png)

**Look at the last chart.** A single simulation says 1.214 V. With realistic mismatch, chips differ by ±3% (two sigma), because no two transistors are identical.

**Where the 1.4% comes from.** The threshold voltage of each 3.3 V transistor has a random error of $12\ mV / \sqrt{W \cdot L}$, with sizes in µm ([lesson 22](../22-corners-and-mismatch) explains this). A pair has $\sqrt{2}$ times more:

- input pair `X7`/`X8`, 200 µm² each: $12/\sqrt{200} \times \sqrt{2} = 1.2\ mV$
- mirror `X5`/`X6`, 32 µm² each: $12/\sqrt{32} \times \sqrt{2} = 3\ mV$. Its gm is about 0.45 of that of the input pair (from a simulation), so seen from the input this is $1.4\ mV$
- together: $\sqrt{1.2^2 + 1.4^2} = 1.8\ mV$, times 9 is 17 mV, or **1.4%** of 1.21 V

The current mirrors and the resistors add a little more. The limit in the table is wide because 40 chips are a small sample: the spread itself is only known to about ±11%.

That is why the matched transistors are so large. With a quarter of the area for `X1` to `X9` and `X13`, this circuit spreads by 2.8% instead of 1.5%, almost twice as much. Products add a trim: a few switches that adjust `X18` after production.

## Find the bug

The start-up circuit in `bug.asc` was made stronger "to be safe". The temperature sweep is still perfect. The product does not work.

<details><summary>Answer</summary>

`X10` is now `w=2 l=1` instead of `w=0.42 l=8`. It pulls so hard that the reference overshoots to 2.3 V. The amplifier then cuts the current completely, the reference falls,
and the start-up circuit kicks again. It never settles. A start-up circuit must be just strong enough.
DC analysis cannot show this. Only a `.tran` from zero volts can.

</details>

## Try it

1. Change `X18` to `l=93` and then `l=97`. Which way does the curve tilt? This is how the best value was found.
2. Set `corner=2`. Then go back to `corner=1` and add `.step param rcorner list 0.85 1 1.15`, which changes every resistor by 15%. The voltage moves by a few millivolts. Why so little?
3. Give `X15` a `mult` of 24. What must `X18` become? What is the advantage?

<details><summary>Answers</summary>

1. With 93 µm it falls when hot: 1.204 V at 27 °C, 1.198 V at 125 °C. With 97 µm it rises: 1.220 V at -40 °C, 1.225 V at 125 °C. A longer `X18` gives more weight to the rising part.
2. `corner=2` gives +4 mV, and the resistors give ±4 mV. Only the ratio of the resistors counts for the rising part. The base-emitter voltage does depend on the current, but only on its logarithm: 15% is worth $V_T \ln 1.15 = 3.6\ mV$.
3. The difference is now $V_T \ln 24 = 82\ mV$, so the factor drops from 9 to about 6: `l=61` gives the flattest curve, at 1.217 V. The advantage: an input error of the amplifier is multiplied by 6 instead of 9. The price is current: 40 µA in total instead of 27 µA, because `X17` now has 82 mV across it.

</details>

**Next:** [22 · Corners and mismatch](../22-corners-and-mismatch)
