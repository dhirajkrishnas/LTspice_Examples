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
| Time to start | – | **13.2 µs** | at most 30 µs | ✅ |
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

$$V_{out} = 1.214 \times \left(1 + \frac{X31}{X32}\right) = 1.8\ V$$

**The current limit.** `X33` is a small copy of the pass transistor and carries 1% of its current. `X34` and `X35` divide that by 20 and compare it with a fixed 5 µA from `X36`. Above about 10 mA, `X37` turns on and pulls the gate up.

## The design problem: no output capacitor

A normal LDO has a capacitor of 1 µF or more at its output. A chip pin on a shared run has a path of up to 500 Ω, so an external capacitor would do nothing. This is a **capacitor-less** LDO, which is harder:

| Problem | Decision |
|---|---|
| Without load, the output pole is slow and the loop can oscillate | The divider draws 40 µA. That keeps the pass transistor awake. |
| The first pole must be the slowest at any load | Miller capacitor `X30` from output to gate, 6 pF |
| A load step has nothing to live on but the loop | `X30` also passes the dip straight to the gate, faster than the amplifier |

`X30` started at 12 pF. Half of that doubled the bandwidth and cut the dip from 120 mV to 95 mV, and the phase margin was still above 55°.

![Loop gain](img/loop-gain.png)
![Accuracy](img/accuracy.png)

**Corners move the output by about 1%, mismatch by a few percent.** Accuracy is limited by the reference's input pair, not by the process. A trim of `X18` or `X31` would remove most of it.

![Short circuit](img/short-circuit.png)

## What it does not do well

- **Fast load steps.** The numbers are for a 1 µs edge. A 4 mA step in a few nanoseconds would pull the output down much further.
- **Supply noise above 1 MHz** passes straight through. The loop is too slow there.
- **More than 20 pF of load** eats phase margin: at 100 pF and no load only about 35° is left.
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
3. Replace `X30` with a cascode-compensated version and see how much supply rejection you gain at 1 MHz.
