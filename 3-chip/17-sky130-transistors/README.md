# 17 · SKY130 transistors

**You will learn** how to choose the size of a transistor on a chip, using charts instead of guesses.

**Before this:** [Core level](../../1-core), especially [04 · Transistors](../../1-core/04-transistors)

On a board you pick a transistor from a catalogue. On a chip **you draw it**: you choose its width `W` and length `L`.
This path uses real transistor models of a real chip process: [SkyWater SKY130](../../models/sky130), 130 nm, open to everyone.

![Transistor curves](img/curves.svg)

## The idea

Two sizes, two jobs:

| | Make it bigger and you get | and you pay with |
|---|---|---|
| Width `W` | more current | area and capacitance |
| Length `L` | more gain, better matching | speed |

The square-law formula from textbooks fits badly at the low currents that amplifiers use. For the PMOS sized below it gives only half the width you need. So designers use one number instead:

$$\frac{g_m}{I_D} = \text{how much transconductance you get per ampere}$$

| gm/Id | Region | Use it for |
|---:|---|---|
| 5 to 8 | strong inversion | current mirrors, speed |
| 10 to 16 | moderate | **most amplifiers** |
| 20 and up | weak | lowest power |

The PMOS of this process never gets past about 18, however wide you make it.

![Drain current](img/curves.png)

## Predict

You need $g_m$ = 100 µA/V, and you choose gm/Id = 15 with L = 0.5 µm.

1. The current follows at once: $I_D = 100\ µ / 15 = 6.67\ µA$.
2. Read the current per µm from the chart: 3.0 µA for NMOS, 0.54 µA for PMOS.
3. Divide: $W = 6.67/3.0 = 2.2$ µm for NMOS, $6.67/0.54 = 12$ µm for PMOS.

![Sizing charts](img/gm-id.png)

No square law, no iteration. The PMOS needs more than five times the width for the same job. Holes move more slowly than electrons (a factor of 3 to 4 here), and the PMOS also switches off less sharply.

## Simulate

| File | Question |
|---|---|
| `curves.asc` | What does the transistor do? |
| `gmid.asc` | How do I size it? (makes the charts) |
| `check.asc` | Does the sized transistor deliver 100 µA/V? |
| `gain.asc` | How much voltage gain can one transistor give, for each length? |

Three habits for chip schematics:

- Sizes are **plain numbers in micrometres**: `w=5 l=0.5`. With `w=5u` the transistor would be a million times too narrow, and LTspice stops with a message that length or width "don't match".
- Every transistor has a fourth terminal, the **bulk**. NMOS bulk goes to ground. PMOS bulk goes to its source or to `vdd`.
- `.param corner=1 mismatch=0` means: a typical chip, with perfectly matched transistors. [Lesson 22](../22-corners-and-mismatch) changes both.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Current at 0.9 V gate, 1.8 V drain (W/L = 5/0.5) | – | **107 µA** | 100 µA to 115 µA | ✅ |
| NMOS current per µm at gm/Id = 15, L = 0.5 | – | **2.98 µA** | 2.8 µA to 3.3 µA | ✅ |
| PMOS current per µm at gm/Id = 15, L = 0.5 | – | **537 nA** | 500 nA to 600 nA | ✅ |
| gm of the sized NMOS | 100 µA/V | **98.9 µA/V** | ±6% of hand value | ✅ |
| gm of the sized PMOS | 100 µA/V | **100 µA/V** | ±6% of hand value | ✅ |
| NMOS intrinsic gain, L = 0.15 | – | **17.6 V/V** | at most 25 V/V | ✅ |
| NMOS intrinsic gain, L = 0.5 | – | **127 V/V** | at least 100 V/V | ✅ |
| PMOS intrinsic gain, L = 0.5 | – | **152 V/V** | at least 100 V/V | ✅ |
<!-- /results -->

The shortest transistor is the fastest, and nearly useless as an amplifier: a gain of 18. That is why analog transistors are rarely drawn at minimum length. The later steps of `gain.asc` show the other end: at L = 1 µm the NMOS reaches 150 and the PMOS 500.

## Find the bug

In `bug.asc` the PMOS transistor appears to have nine times the expected gm. That is not good news.

<details><summary>Answer</summary>

Its bulk is connected to ground instead of `vdd`. Source and drain each form a **diode** with the bulk, and now both diodes conduct. The "gm" you measure is the conductance of the drain diode, not of the transistor.
The source diode has the full 1.8 V across it: in the simulation it draws 25 mA from the supply. On a real chip this can destroy the circuit (latch-up). Check the bulk of every PMOS first.

</details>

## Try it

1. Size the NMOS for gm = 100 µA/V again, now at gm/Id = 20, and the PMOS at 17. How much current do you save, and how much area does it cost?
2. In `check.asc` set `corner=2` (slow chip) and `corner=3` (fast chip). The current is fixed, so gm hardly moves. Why is that useful?
3. In `curves.asc` change `l` from 0.5 to 0.15 and keep W/L the same (`w=1.5 l=0.15`). Look at the slope of the flat part. What does it do to the gain?

<details><summary>Answers</summary>

1. NMOS: 5 µA at 0.69 µA per µm gives W = 7.2 µm: 25% less current for 3.3 times the area. PMOS: 5.9 µA at 0.16 µA per µm gives W = 36 µm: 12% less current for 3 times the area. `check.asc` confirms 102 and 101 µA/V. The last bit of current is expensive.
2. gm goes from 98.9 to 95.3 (slow) and 102 µA/V (fast) for the NMOS, and stays within about 2% for the PMOS. At a fixed current, gm = (gm/Id) · Id, and gm/Id hardly depends on the chip. So bias with a current, not with a voltage: then gain and bandwidth stay where you designed them.
3. At a gate voltage of 0.9 V, the current rises 6% between 0.9 V and 1.8 V on the drain for L = 0.5, and 42% for L = 0.15. A steeper slope means a lower output resistance, so the gain falls: 18 instead of 127 in the table above.

</details>

**Next:** [18 · Current mirrors](../18-current-mirrors)
