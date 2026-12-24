# Project · 100 VA pure-sine inverter

Turns 48 V DC into **24 V AC, 50 Hz**, for loads up to 100 VA. The control is entirely analog: no microcontroller and no code.
Every block comes from a lesson in the [power path](../../2-power).

> **Status: simulated, not yet built.** The *Measured* column below is empty on purpose. The voltages are low so that it can be built and tested safely.

![Output](img/output.png)

## Specification

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Output voltage at 100 VA | 24 V | **24 V** | ±2% of hand value | ✅ |
| Change from no load to full load | – | **0.00657%** | -1% to 1% | ✅ |
| Distortion, 100 VA resistive load | – | **0.0998%** | at most 1% | ✅ |
| Distortion, no load | – | **0.134%** | at most 1% | ✅ |
| Peak inductor current | 6.6 A | **6.51 A** | ±5% of hand value | ✅ |
| Distortion, 100 VA rectifier load | – | **0.315%** | at most 5% | ✅ |
| Peak current, rectifier load | – | **12.8 A** | at most 15 A | ✅ |
| Recovery after a 0 to 100% load step | – | **56.5 µs** | at most 200 µs | ✅ |
| Time to turn off after a short circuit | – | **35.2 µs** | at most 50 µs | ✅ |
| Peak fault current | 16 A | **16.1 A** | ±10% of hand value | ✅ |
| Current 1 ms later | – | **134 µA** | at most 10 mA | ✅ |
| Lowest phase margin of 100 builds | – | **57.8°** | at least 45° | ✅ |
| Highest MOSFET voltage | – | **62.5 V** | at most 80 V | ✅ |
| Power stage efficiency at the peak of the sine | – | **99.2%** | at least 97% | ✅ |
<!-- /results -->

| Also | Target | Simulated | Measured |
|---|---|---|---|
| Output voltage | 24 V ±2% | see above | – |
| Efficiency of the whole unit | above 90% | power stage only, see [design review](design-review.md#losses) | – |
| MOSFET temperature at 40 °C | below 100 °C | about 55 °C ([lesson 16](../../2-power/16-emi-and-heat)) | – |

## How it works

```mermaid
flowchart LR
  S[50 Hz sine<br/>Wien bridge] --> C[Voltage loop<br/>PI]
  C --> D[Damping<br/>subtracts capacitor current]
  D --> P[PWM<br/>40 kHz triangle]
  P --> T[Dead time] --> G[Gate drivers] --> B[Full bridge] --> F[LC filter] --> O[(24 V AC)]
  F -- capacitor current --> D
  O -- output voltage --> C
  B -- supply current --> X[Overcurrent latch] --> T
```

| Block | Lesson |
|---|---|
| Voltage, current and fault sensing | [11 · Sensing](../../2-power/11-sensing) |
| Sine and triangle | [12 · Sine and triangle](../../2-power/12-sine-and-triangle) |
| PWM and dead time | [13 · PWM and dead time](../../2-power/13-pwm-and-dead-time) |
| Gate drive and MOSFETs | [14 · Half-bridge](../../2-power/14-half-bridge) |
| Control | [15 · Control loop](../../2-power/15-control-loop) |
| Input filter and heat | [16 · Filters, noise and heat](../../2-power/16-emi-and-heat) |

![Full schematic](img/inverter.svg)

## Files

No single simulation answers every question. A model with real MOSFETs needs 2 ns steps, so 40 ms of it would take hours.
Each file keeps only the detail its question needs.

| File | Question | Bridge model |
|---|---|---|
| `inverter.asc` | Is the sine clean, with and without load? | fast switches with dead time |
| `rectifier-load.asc` | What if the load is a power supply? | same |
| `load-step.asc` | What if 100 VA is switched on at the worst moment? | same |
| `short-circuit.asc` | Does it survive a short circuit? | same |
| `power-stage.asc` | Do the MOSFETs survive, and what do they lose? | real MOSFET and driver models |
| `tolerance.asc` | Would 100 copies all be stable? | averaged, with real op-amp models |

Run them all with `python scripts/run.py inverter`.

## The hard cases

**A load step.** The full load appears at the peak of the sine. The capacitor supplies the first few microseconds, then the loop takes over.

![Load step](img/load-step.png)

**A rectifier.** Most electronics draw current in short pulses at the peak. This is the standard test for an inverter, and where cheap ones flatten the sine.

![Rectifier load](img/rectifier.png)

**A short circuit.** The current reaches 16 A, and a latch turns every MOSFET off until power is cycled.

![Short circuit](img/short-circuit.png)

**Real parts.** Every resistor and capacitor in the control loop is varied at random within its tolerance.

![Tolerance](img/tolerance.png)

**Real MOSFETs.** With 5 nH of stray inductance, the ringing stays below 80% of the 100 V rating.

![Switch nodes](img/switch-node.png)

## Go deeper

- [Design review](design-review.md): the choices, the options rejected, the losses, and what the simulation does **not** cover.
- [Build it](build.md): parts list, test points and a safe first power-up.

## Try it

1. The latch trips if an empty 11.8 mF capacitor is connected. `rectifier-load.asc` avoids this by starting the capacitor charged to 30 V (`V10`). Design a soft start for `V3` that makes the trick unnecessary.
2. Raise the supply to 56 V and lower it to 42 V. At which voltage does the sine begin to clip?
3. Remove `R9`, the damping. Watch the load step again.
4. Change the design to 60 Hz. Which parts change, and which do not?
