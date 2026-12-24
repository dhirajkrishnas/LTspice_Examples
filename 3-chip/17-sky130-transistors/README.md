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

The square-law formula from textbooks is off by a factor of two or more here. So designers use one number instead:

$$\frac{g_m}{I_D} = \text{how much transconductance you get per ampere}$$

| gm/Id | Region | Use it for |
|---:|---|---|
| 5 to 8 | strong inversion | current mirrors, speed |
| 10 to 16 | moderate | **most amplifiers** |
| 20 and up | weak | lowest power |

![Drain current](img/curves.png)

## Predict

You need $g_m$ = 100 µA/V, and you choose gm/Id = 15 with L = 0.5 µm.

1. The current follows at once: $I_D = 100\ µ / 15 = 6.67\ µA$.
2. Read the current per µm from the chart: 3.0 µA for NMOS, 0.54 µA for PMOS.
3. Divide: $W = 6.67/3.0 = 2.2$ µm for NMOS, $6.67/0.54 = 12$ µm for PMOS.

![Sizing charts](img/gm-id.png)

No square law, no iteration. The PMOS needs more than five times the width for the same job, because holes move more slowly.

## Simulate

| File | Question |
|---|---|
| `curves.asc` | What does the transistor do? |
| `gmid.asc` | How do I size it? (makes the charts) |
| `check.asc` | Does the sized transistor deliver 100 µA/V? |
| `gain.asc` | How much voltage gain can one transistor give, for each length? |

Three habits for chip schematics:

- Sizes are **plain numbers in micrometres**: `w=5 l=0.5`. Writing `w=5u` makes a transistor a million times too narrow.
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

The shortest transistor is the fastest, and nearly useless as an amplifier: a gain of 18. That is why analog transistors are rarely drawn at minimum length.

## Find the bug

In `bug.asc` the PMOS transistor appears to have nine times the expected gm. That is not good news.

<details><summary>Answer</summary>

Its bulk is connected to ground instead of `vdd`. Source and bulk form a **diode**, and with 1.8 V across it, it conducts hard. You are measuring the diode, not the transistor.
On a real chip this burns milliamperes and can destroy the circuit (latch-up). Check the bulk of every PMOS first.

</details>

## Try it

1. Size both transistors for gm = 100 µA/V again, now at gm/Id = 20. How much current do you save, and how much area does it cost?
2. In `check.asc` set `corner=2` (slow chip) and `corner=3` (fast chip). The current is fixed, so gm hardly moves. Why is that useful?
3. In `curves.asc` change `l` from 0.5 to 0.15 and keep W/L the same. Look at the slope of the flat part. What does it do to the gain?

**Next:** [18 · Current mirrors](../18-current-mirrors)
