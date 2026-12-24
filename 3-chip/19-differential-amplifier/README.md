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
| 5. Gain | NMOS 127 in parallel with PMOS: about 100, or **40 dB** |
| 6. Slew rate | $I_{tail}/C_L = 20µ/2p = 10\ V/µs$ |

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
| Slew rate, rising | 10 MV/s | **9.53 MV/s** | ±15% of hand value | ✅ |
| Gain error at 1.2 V | 12 mV | **8.25 mV** | ±45% of hand value | ✅ |
| Lowest input voltage | – | **919 mV** | at most 950 mV | ✅ |
| Highest input voltage | – | **1.34 V** | at least 1.25 V | ✅ |
<!-- /results -->

**The input range is narrow.** Below 0.9 V the tail transistor `X5` has no voltage left. Above 1.3 V the input pair does not. With 1.8 V supplies you always check this first. It also explains the slow end of the falling step: at 0.6 V the tail current is already collapsing.

## Find the bug

`bug.asc` looks perfect in DC: every current is right. But the gain is only a sixth of what it should be.

<details><summary>Answer</summary>

The mirror `X3`/`X4` was drawn with the same W/L ratio but at the minimum length: `w=1.2 l=0.15`. The ratio sets the current, but the length sets the output resistance, and the gain depends on the weakest resistance at the output node.

</details>

## Try it

1. Redesign it for 24 MHz with the same capacitor. Which numbers change, and which do not?
2. Double both `w` and `l` of `X1` and `X2`. Does the gain rise? What limits it now?
3. Swap to a PMOS input pair for inputs near ground. What is the new input range?

**Next:** [20 · Two-stage op-amp](../20-two-stage-op-amp)
