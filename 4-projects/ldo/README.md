# Project · 1.8 V regulator on a chip

A **low-dropout regulator (LDO)** in the open SKY130 process: 3.3 V in, **1.8 V out, up to 4 mA**. It contains its own voltage reference, bias, error amplifier, current limit and compensation: 36 parts, and none outside the chip.
Every block comes from a lesson in the [chip path](../../3-chip).

> **Status: schematic simulated, no layout yet, not manufactured.** The specification was chosen so that it could go onto a low-cost shared chip run. See [tapeout.md](tapeout.md).

![Load step](img/load-step.png)

## Specification

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Output, no load | 1.8 V | **1.8 V** | ±1% of hand value | ✅ |
| Drop from no load to 4 mA | – | **0.367%** | at most 1% | ✅ |
| Current used by the chip itself | – | **91.6 µA** | at most 120 µA | ✅ |
| Dip when 4 mA is switched on in 1 µs | – | **94.9 mV** | at most 150 mV | ✅ |
| Overshoot when it is switched off | – | **112 mV** | at most 180 mV | ✅ |
| Time to start, with a supply that rises in 10 µs | – | **13.2 µs** | at most 30 µs | ✅ |
| Lowest supply at 4 mA | – | **2.13 V** | at most 2.5 V | ✅ |
| Change per volt of supply | – | **1.2 mV** | at most 5 mV | ✅ |
| Lowest phase margin, 0 to 4 mA, 0 to 20 pF | – | **62.6°** | at least 55° | ✅ |
| Lowest loop gain | – | **63.8 dB** | at least 55 dB | ✅ |
| Lowest phase margin of 20 corner cases | – | **57.5°** | at least 50° | ✅ |
| Lowest output of 20 corner cases, 4 mA | – | **1.78 V** | at least 1.75 V | ✅ |
| Highest output of 20 corner cases, 4 mA | – | **1.8 V** | at most 1.85 V | ✅ |
| Spread between chips (standard deviation) | – | **1.6%** | at most 2% | ✅ |
| Supply rejection at 1 kHz | – | **63.1 dB** | at least 55 dB | ✅ |
| Supply rejection at 100 kHz | – | **27.7 dB** | at least 20 dB | ✅ |
| Output noise, 10 Hz to 100 kHz | – | **280 µV** | at most 400 µV | ✅ |
| Current into a short circuit | – | **9.81 mA** | at most 15 mA | ✅ |
| Output after the short is removed | 1.8 V | **1.8 V** | ±1% of hand value | ✅ |
<!-- /results -->

## How it works

![Schematic](img/ldo.svg)

| Block | Parts | Lesson |
|---|---|---|
| Reference, 1.21 V | `X1` to `X19` | [21 · Bandgap](../../3-chip/21-bandgap-reference) |
| Bias current | `X21`, `X22` | [18 · Current mirrors](../../3-chip/18-current-mirrors) |
| Error amplifier | `X23` to `X27` | [19 · Differential amplifier](../../3-chip/19-differential-amplifier) |
| Pass transistor, 200 µm wide | `X28` | [17 · Transistors](../../3-chip/17-sky130-transistors) |
| Compensation | `X29`, `X30` | [20 · Two-stage op-amp](../../3-chip/20-two-stage-op-amp) |
| Feedback divider | `X31`, `X32` | |
| Current limit | `X33` to `X37` | |

The amplifier compares the reference with a fraction of the output and moves the gate of `X28` until they agree:

$$V_{out} = 1.214 \times \left(1 + \frac{X31}{X32}\right) = 1.214 \times \left(1 + \frac{14.7\ k\Omega}{30.4\ k\Omega}\right) = 1.8\ V$$

**The current limit.** `X33` is a small copy of the pass transistor and carries 1% of its current. `X34` and `X35` divide that by 20 and compare it with a fixed 5 µA from `X36`. Above about 10 mA, `X37` turns on and pulls the gate up.

## The design problem: no output capacitor

A normal LDO has a capacitor of 1 µF or more at its output. On a shared run, the path from a circuit to its chip pin can have up to 500 Ω, so an external capacitor would do little. (It also means that the full 4 mA is for other circuits on the same chip: 500 Ω would lose 2 V.) This is a **capacitor-less** LDO, which is harder:

| Problem | Decision |
|---|---|
| Without load, the output pole is slow and the loop can oscillate | The divider draws 40 µA. That keeps the pass transistor awake. |
| The first pole must be the slowest at any load | Miller capacitor `X30` from output to gate, 6 pF |
| A load step has nothing to live on but the loop | `X30` also passes the dip straight to the gate, faster than the amplifier |

`X30` started at 12 pF. Half of that doubled the bandwidth and cut the dip from 123 mV to 95 mV. The lowest phase margin fell from 74° to 63°, still above the 55° wanted.

![Loop gain](img/loop-gain.png)
![Accuracy](img/accuracy.png)

**Corners move the output by about 1%, mismatch by a few percent.** Accuracy is limited by random errors in the reference's amplifier (`X5` to `X8`, see [lesson 21](../../3-chip/21-bandgap-reference#results)), not by the process. The feedback divider and the error amplifier add only 0.4%. A real chip may spread somewhat more, because the [mismatch model](../../models/sky130#what-was-changed) is optimistic for some 3.3 V transistors. A trim of `X18` or `X31` would remove most of it.

The corner cases change the transistors, not the resistors. Resistors that are all 15% too large or too small move the output by up to 0.5% more, and the phase margin by less than 1°.

![Short circuit](img/short-circuit.png)

## What it does not do well

- **Fast load steps.** The numbers are for a 1 µs edge. A 4 mA step in 5 ns pulls the output down by 0.62 V.
- **Fast supply noise** passes straight through, because the loop is too slow. At 1 MHz only 8 dB of rejection is left, above 3 MHz about 2 dB or less.
- **More than 20 pF of load** eats phase margin: at 100 pF and no load only 34° is left.
- **Protection.** There is a current limit, but no thermal shutdown. At 10 mA into a short circuit the chip dissipates 33 mW, which is harmless here.

## Files

| File | Question |
|---|---|
| `ldo.asc` | Start-up and load step |
| `supply.asc` | How low can the supply go? |
| `stability.asc`, `stability-corners.asc` | Is the loop stable at every load, and on every chip? |
| `accuracy-corners.asc`, `accuracy-mismatch.asc` | How accurate is the output? |
| `ripple.asc`, `noise.asc` | How clean is the output? |
| `short-circuit.asc` | Does it survive, and recover? |

Run them all with `python scripts/run.py ldo`.

## Make it yours

1. Change the output to 1.5 V. Which single part changes?
2. Add an enable input. One transistor that pulls the right node to the supply is enough. Which node?
3. Raise the current limit to 15 mA. Which single part changes?

<details><summary>Answers</summary>

1. `X31`. It must be $(1.5/1.214 - 1) \times 30.4\ k\Omega = 7.2\ k\Omega$, which is `l=6.9`. The simulation gives 1.502 V. More of the output now reaches the amplifier, so the loop is faster and the phase margin falls from 63° to 59°.
2. `gate`. Add a `pfet5` with `w=5 l=0.5`: source and bulk at `vdd`, drain at `gate`, and its own gate at the enable input. A low input switches the regulator off: the output falls to 0.5 mV. The chip still draws 50 µA, because the reference and the amplifier keep running.
3. `X34`. It divides the copied current, so it goes from `mult=20` to `mult=30`. The simulation gives 15.1 mA into a short circuit.

</details>
