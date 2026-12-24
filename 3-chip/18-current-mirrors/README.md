# 18 · Current mirrors and bias

**You will learn** how a chip copies currents, and where the first current comes from.

**Before this:** [17 · SKY130 transistors](../17-sky130-transistors)

Boards use resistors to set currents. On a chip, resistors are large and inaccurate, but **two transistors side by side are almost identical**. So one good current is made once and copied everywhere.

## Part 1: copy a current

![Mirrors](img/mirror.svg)

**Left, the simple mirror.** `X1` and `X2` have the same gate voltage and the same size, so they carry the same current. Almost: the current of `X2` still grows with its drain voltage.

**Right, the wide-swing cascode.** `X6` sits on top of `X7` and holds the drain voltage of `X7` still. The output resistance is multiplied by the gain of `X6`:

$$r_{out} \approx (g_m r_o) \cdot r_o$$

`X3` is a small, long transistor. It makes the bias voltage `vb` just high enough to keep `X7` saturated, so the output still works near 0.3 V.

> Mirrors use a **low** gm/Id (here about 9) and a **long** channel. Both make the copy less sensitive to small threshold differences.

## Part 2: make a current from nothing

![Reference](img/bias.svg)

`X3` and `X4` force equal currents into `X1` and `X2`. `X2` is four times larger, so it needs less gate voltage. The difference appears across `R1`:

$$I = \frac{V_{GS1} - V_{GS2}}{R_1} \approx \frac{72\ mV}{7.2\ k\Omega} \approx 10\ µA$$

The supply voltage is not in the equation. That is the point.

**The trap:** zero current is also a valid solution. All gates sit at the rails, nothing flows, and nothing changes. `X5`, `X6` and `X7` are the **start-up circuit**: while there is no current, `X5` pulls the PMOS gates low. Once current flows, `X6` switches `X5` off.

## Predict

1. How far off is the simple mirror at 1.5 V? (Clue: gain about 150, gm/Id about 9: $r_o \approx 150/90\ µ = 1.7\ M\Omega$.)
2. The cascode transistor has a gain above 50. What output resistance do you expect?

## Results

![Mirror](img/mirror.png)
![Start-up](img/bias.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Simple mirror, 1.5 V output | 10 µA | **10.5 µA** | ±6% of hand value | ✅ |
| Simple mirror, output resistance | – | **1.62 MΩ** | at least 800 kΩ | ✅ |
| Cascode mirror, 1.5 V output | 10 µA | **10 µA** | ±1% of hand value | ✅ |
| Cascode mirror, output resistance | – | **75.9 MΩ** | at least 20 MΩ | ✅ |
| Cascode mirror, only 0.3 V output | 10 µA | **9.71 µA** | ±5% of hand value | ✅ |
| Reference current at 1.6 V supply | 10 µA | **9.75 µA** | ±8% of hand value | ✅ |
| Reference current at 2.0 V supply | 10 µA | **10.4 µA** | ±8% of hand value | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` gives nothing at 1.6 V. Then the supply jumps to 2.0 V, and suddenly it works. In the lab this is the circuit that "works after you touch it".

<details><summary>Answer</summary>

The gate of `X5` is grounded, so the start-up circuit does nothing. The reference sits in its zero-current state until the jump in the supply couples through a capacitance and wakes it up.
An operating point (`.op`) can miss this, because the solver may find the good solution. Always ramp the supply from zero with `.tran`.

</details>

## Try it

1. Give `X2` in `mirror.asc` twice the width. Then use `mult=2` instead. Which is the better way to make 20 µA on a real chip, and why?
2. Set `corner=2` and `corner=3` in `bias.asc`. How much does the current move? Compare with a plain resistor from the supply.
3. Make `X3`, `X4` and `X8` twice as long. What happens to the difference between 1.6 V and 2.0 V?

**Next:** [19 · Differential amplifier](../19-differential-amplifier)
