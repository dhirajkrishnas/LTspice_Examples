# 18 · Current mirrors and bias

**You will learn** how a chip copies currents, and where the first current comes from.

**Before this:** [17 · SKY130 transistors](../17-sky130-transistors)

Boards use resistors to set currents. On a chip, resistors are large and inaccurate, but **two transistors side by side are almost identical**. So one good current is made once and copied everywhere.

## Part 1: copy a current

![Mirrors](img/mirror.svg)

**Left, the simple mirror.** `X1` and `X2` have the same gate voltage and the same size, so they carry the same current. Almost: the current of `X2` still grows with its drain voltage.

**Right, the wide-swing cascode.** `X6` sits on top of `X7` and holds the drain voltage of `X7` still. The output resistance of `X7` is multiplied by the gain of `X6`:

$$r_{out} \approx (g_{m6}\, r_{o6}) \cdot r_{o7}$$

`X3` is a small, long transistor. It makes the bias voltage `vb` just high enough to keep `X7` saturated, so the output still works near 0.3 V.

> Mirrors use a **low** gm/Id (here about 9.5) and a **long** channel. At low gm/Id a small threshold difference changes the current less. A long channel gives more area, so the difference itself is smaller, and more output resistance.

## Part 2: make a current from nothing

![Reference](img/bias.svg)

`X3` and `X4` force equal currents into `X1` and `X2`. `X2` is four times larger, so it needs less gate voltage. The difference appears across `R1`:

$$I = \frac{V_{GS1} - V_{GS2}}{R_1} \approx \frac{72\ mV}{7.2\ k\Omega} \approx 10\ µA$$

Where do the 72 mV come from? `X1` carries 2.5 µA per µm of width, `X2` only 0.625. In the charts of lesson 17 (L = 1 µm) that is 89 mV less gate voltage. The source of `X2` sits above its bulk, which raises its threshold and takes about 16 mV back.

The supply voltage is not in the equation. That is the point.

**The trap:** zero current is also a valid solution. All gates sit at the rails, nothing flows, and nothing changes. `X5`, `X6` and `X7` are the **start-up circuit**: while there is no current, `X5` pulls the PMOS gates low. Once current flows, `X6` switches `X5` off.

## Predict

1. How far off is the simple mirror at 1.5 V? (Clue: at L = 1 µm the gain is about 150, see `gain.asc` in lesson 17. With gm/Id = 9.5, $r_o \approx 150/95\ µ = 1.6\ M\Omega$. The copy is exact when the output voltage equals the gate voltage, 0.78 V.)
2. The cascode transistor `X6` is 0.5 µm long, so its gain is about 130. What output resistance do you expect?

<details><summary>Answers</summary>

1. The output is 1.5 − 0.78 = 0.72 V above the point of the exact copy: 0.72 V / 1.6 MΩ = 0.45 µA, so about 4.5% too much. The simulation gives 4.8%.
2. At most 130 × 1.6 MΩ ≈ 200 MΩ. The simulation gives 76 MΩ, because `X7` has only 0.37 V on its drain. That is close to the edge of saturation, and its own output resistance is only 0.47 MΩ there. This is the price of working down to 0.3 V. It is still 47 times better than the simple mirror.

</details>

## Results

![Mirror](img/mirror.png)
![Start-up](img/bias.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Simple mirror, 1.5 V output | 10 µA | **10.5 µA** | ±6% of hand value | ✅ |
| Simple mirror, output resistance | 1.6 MΩ | **1.62 MΩ** | at least 800 kΩ | ✅ |
| Cascode mirror, 1.5 V output | 10 µA | **10 µA** | ±1% of hand value | ✅ |
| Cascode mirror, output resistance | – | **75.9 MΩ** | at least 20 MΩ | ✅ |
| Cascode mirror, only 0.3 V output | 10 µA | **9.71 µA** | ±5% of hand value | ✅ |
| Reference current at 1.6 V supply | 10 µA | **9.75 µA** | ±8% of hand value | ✅ |
| Reference current at 2.0 V supply | 10 µA | **10.4 µA** | ±8% of hand value | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` gives no current: not at 1.6 V, and not after the supply rises to 2.0 V. But an operating point (`.op`) of the same circuit shows a healthy 9.7 µA. In the lab this is the circuit that "works after you touch it".

<details><summary>Answer</summary>

The gate of `X5` is grounded, so the start-up circuit does nothing. The reference sits in its zero-current state, and only tiny leakage currents can wake it up. With `.tran 3m` you can watch it: it starts after about 0.13 ms at 27 °C, but only after 1.2 ms at −20 °C (add `.temp -20`).
The operating point misses this, because both solutions are valid and the solver finds the good one. Always ramp the supply from zero with `.tran`.

</details>

## Try it

1. Give `X2` in `mirror.asc` twice the width. Then use `mult=2` instead. Which is the better way to make 20 µA on a real chip, and why?
2. Set `corner=2` and `corner=3` in `bias.asc`. How much does the current move? Then compare the change from 1.6 V to 2.0 V with the simplest bias of all: an 86 kΩ resistor from `vdd` into `X1` alone ($V_{GS}$ about 0.73 V).
3. Make `X3`, `X4` and `X8` twice as long. What happens to the difference between 1.6 V and 2.0 V? Then also double `w` and `l` of `X1` and `X2`.

<details><summary>Answers</summary>

1. `mult=2`. At equal drain voltages `w=4` gives 20.5 µA, 2.4% too much, because the electrical width of a transistor is not exactly the drawn width. `mult=2` gives 20.0 µA: two copies of the same transistor share every error of shape. So chip designers build ratios from equal units.
2. Little: 9.75 µA becomes 9.96 (slow) and 9.58 µA (fast), about ±2%. (`R1` is an ideal resistor here. A real one on the chip adds its own error of about ±15%.) The plain resistor gives (1.6 − 0.73)/86k = 10.1 µA and (2.0 − 0.73)/86k = 14.8 µA: about 45% more, against 7% for this circuit.
3. It shrinks, but not by half: from 6.6% to 5.7%. The rest comes from `X2`: its drain voltage follows the supply, and it is still 1 µm long. With `X1` and `X2` at `w=8 l=2` as well, 4.8% is left.

</details>

**Next:** [19 · Differential amplifier](../19-differential-amplifier)
