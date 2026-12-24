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
| Highest MOSFET voltage | – | **51.4 V** | at most 80 V | ✅ |
| Highest gate voltage of a MOSFET that is off | – | **708 mV** | at most 1.6 V | ✅ |
| Power stage efficiency at the peak of the sine | – | **99%** | at least 97% | ✅ |
<!-- /results -->

| Also | Target | Simulated | Measured |
|---|---|---|---|
| Output voltage | 24 V ±2% | see above | – |
| Efficiency of the whole unit | above 90% | power stage only, see [design review](design-review.md#losses) | – |
| MOSFET temperature at 40 °C | below 100 °C | about 52 °C ([lesson 16](../../2-power/16-emi-and-heat), with 2.9 A rms in each MOSFET) | – |

By hand: 100 VA at 24 V is 4.17 A rms, or 5.9 A peak. Half of the 1.5 A ripple comes on top, which makes 6.6 A. The fault current should stop at the 16 A trip level.
*Recovery* means that the output is back within 5% of the 34 V peak.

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

No single simulation answers every question. A model with real MOSFETs needs 2 ns steps, so 40 ms of it would take half an hour or more.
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

**A rectifier.** Most electronics draw current in short pulses at the peak. This is the standard test for an inverter, and where cheap ones flatten the sine. This load is a little harder than the specification: it draws 4.8 A rms, which is 115 VA, for 77 W of real power.

![Rectifier load](img/rectifier.png)

**A short circuit.** The current rises at up to 48 V / 100 µH = 0.48 A/µs, so it needs at least 33 µs to reach 16 A. Then a latch turns every MOSFET off until power is cycled.

![Short circuit](img/short-circuit.png)

**Real parts.** Every resistor and capacitor in the control loop is varied at random within its tolerance.

![Tolerance](img/tolerance.png)

**Real MOSFETs.** With 5 nH of stray inductance, the voltage peak is 51 V, on a 48 V supply and 100 V MOSFETs. The gate of a MOSFET that is off must also stay low while its partner switches. The first version failed that test: see [how it was fixed](design-review.md#gate-drive-and-snubbers).

![Voltage across the MOSFETs](img/switch-node.png)

## Go deeper

- [Design review](design-review.md): the choices, the options rejected, the losses, and what the simulation does **not** cover.
- [Build it](build.md): parts list, test points and a safe first power-up.

## Try it

1. The latch trips if an empty 11.8 mF capacitor is connected. `rectifier-load.asc` avoids this by starting the capacitor charged to 30 V (`V10`). Design a soft start for `V3` that makes the trick unnecessary.
2. Lower the 48 V supply (`V5`) in steps. At which voltage does the sine begin to clip? What happens at 56 V?
3. Remove the damping: set `R9` to 1 GΩ in `load-step.asc`. Watch the load step again.
4. Change the design to 60 Hz. Which parts change, and which do not?

<details><summary>Answers</summary>

1. Make the reference grow slowly. Replace `V3` with a behavioural source, `V=2.015*sin(2*pi*50*time)*min(1,time/0.5)`, set `V10` to 0 and simulate 560 ms. With a ramp of 0.5 s the current peaks at 15.3 A and the latch holds. With 0.3 s it trips. In a real design choose a longer ramp, because 15.3 A leaves almost no margin.
2. At about 35 V. There `ctl` reaches the 2.5 V top of the triangle, and the bridge cannot give more. Distortion is 0.11% at 36 V, 0.26% at 34 V and 2% at 33 V. At 56 V the output is unchanged: the loop lowers `ctl` from 2.1 V to 1.9 V.
3. Before the step, with no load, the output already carries an 11 kHz wobble of about 1.5 V peak to peak, because the loop is unstable. After the step it takes 180 µs to recover instead of 57 µs. The load then adds enough damping to calm it.
4. Only the sine changes. In the Wien bridge, `R1` and `R2` of [lesson 12](../../2-power/12-sine-and-triangle) go from 31.8k to 26.5k. The filter, the control loop, the PWM and the power stage stay the same, because 60 Hz is still far below the 8 kHz crossover. Distortion stays at 0.1%.

</details>
