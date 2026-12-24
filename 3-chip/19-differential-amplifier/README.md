# 19 · Differential amplifier

**You will learn** to design the most common building block on any analog chip, on paper, and hit the numbers at the first try.

**Before this:** [18 · Current mirrors](../18-current-mirrors)

![Amplifier](img/open-loop.svg)

## The idea

- `X1` and `X2` share a fixed current from `X5`. A difference between `inp` and `inn` steers it left or right.
- `X3` and `X4` are a mirror. They copy the left current to the right, so both halves push the output in the same direction.

Five transistors, no resistors. It is called a **5-transistor OTA**: voltage in, current out.

## Design it

Wanted: 12 MHz gain-bandwidth into 2 pF.

| Step | Calculation |
|---|---|
| 1. Transconductance | $g_m = 2\pi \cdot GBW \cdot C_L = 2\pi \times 12M \times 2p = 150\ µA/V$ |
| 2. Current per side, at gm/Id = 15 | $150/15 = 10\ µA$, so 20 µA in the tail |
| 3. Input width, from the [chart](../17-sky130-transistors) | $10/3.0 = 3.3$, take **4 µm** at L = 0.5 |
| 4. Mirror: low gm/Id = 10, long channel | $10/1.2 = 8$ µm at L = 1 |
| 5. Gain | NMOS: $r_o = 127/150µ = 850\ k\Omega$. PMOS mirror: about 3.3 MΩ. In parallel 680 kΩ, times 150 µA/V: about 100, or **40 dB** |
| 6. Slew rate | $I_{tail}/C_L = 20µ/2p = 10\ V/µs$ |

The gains in step 5 come from `gain.asc` in lesson 17. The PMOS reaches 500 at L = 1 µm with 100 µA/V, so $r_o$ = 5 MΩ at 6.67 µA, and 3.3 MΩ at 10 µA.

## Simulate

An amplifier with gain cannot sit still without feedback. But feedback hides the open-loop gain. The trick is `L1` and `C2`:
the 1 GH inductor closes the loop at DC only, and the 1 F capacitor grounds `inn` for signals. Impossible parts, perfectly good simulation.

| File | Question |
|---|---|
| `open-loop.asc` | Gain, bandwidth, phase margin |
| `step.asc` | How fast as a buffer? |
| `input-range.asc` | Which input voltages work? |

![Bode plot](img/open-loop.png)
![Step](img/step.png)

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Voltage gain | 40 dB | **39.7 dB** | ±5% of hand value | ✅ |
| Gain-bandwidth | 12 MHz | **11.9 MHz** | ±10% of hand value | ✅ |
| Phase margin with 2 pF | – | **88.5°** | at least 70° | ✅ |
| Slew rate, rising | 10 V/µs | **9.53 V/µs** | ±15% of hand value | ✅ |
| Gain error at 1.2 V | 5.9 mV | **8.25 mV** | ±45% of hand value | ✅ |
| Lowest input voltage | – | **919 mV** | at most 950 mV | ✅ |
| Highest input voltage | – | **1.34 V** | at least 1.25 V | ✅ |
<!-- /results -->

**Where does the gain error come from?** The two halves are equal only when the output sits at the same voltage as the mirror gate, `1.8 − 1.19 = 0.61 V` (`X3` needs 1.19 V from gate to source). A buffer output of 1.2 V is 0.59 V away from that, so the input must supply 0.59/100 = 5.9 mV. The simulation shows more, because the gain is below 100 on part of the way: near 0.61 V, `X2` has only 0.2 V from drain to source.

**The input range is narrow.** Below 0.9 V the tail transistor `X5` has no voltage left. Above 1.3 V the input transistor `X1` has none left: its drain is held at 0.61 V by the mirror. With 1.8 V supplies you always check this first. It also explains the slow end of the falling step: at 0.6 V the tail current is already collapsing.

## Find the bug

`bug.asc` looks perfect in DC: every current is right. But the gain is only a sixth of what it should be.

<details><summary>Answer</summary>

The mirror `X3`/`X4` was drawn with the same W/L ratio but at the minimum length: `w=1.2 l=0.15`. The ratio sets the current, but the length sets the output resistance, and the gain depends on the weakest resistance at the output node.

</details>

## Try it

1. Redesign it for 24 MHz with the same capacitor. Which numbers change, and which do not?
2. Double both `w` and `l` of `X1` and `X2`. Does the gain rise? What limits it now?
3. For inputs near ground, turn `input-range.asc` upside down: PMOS pair `w=20 l=0.5`, NMOS mirror `w=2 l=1`, PMOS tail and bias `w=8 l=1` (tail with `mult=2`), PMOS bulks at `vdd`. What is the new input range?

<details><summary>Answers</summary>

1. Double every width and every current. gm (300 µA/V), slew rate and supply current double. All lengths, gm/Id and the node voltages stay. The simulation gives 25.6 MHz, 20.4 V/µs and 38.8 dB: the gain hardly changes, because gm doubles and $r_o$ halves.
2. Only from 39.7 to 42.3 dB. The intrinsic gain of the NMOS grows little from L = 0.5 to 1 µm (127 to 150 in lesson 17), and the mirror sits in parallel. With the mirror doubled too (`w=16 l=2`) you get 43.9 dB. The bandwidth stays near 12 MHz, since gm is the same.
3. About 0.15 V to 0.55 V, with the same two limits: 20 mV of error at one end, 10% less tail current at the other. At 0 V the output is 62 mV too high, because the output NMOS needs some voltage. At 0.7 V the tail has already lost a third of its current. The gain at 0.5 V is 38 dB.

</details>

**Next:** [20 · Two-stage op-amp](../20-two-stage-op-amp)
