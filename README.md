# Learn analog design with LTspice

[![Checks](https://github.com/dhirajkrishnas/LTspice_Examples/actions/workflows/checks.yml/badge.svg)](https://github.com/dhirajkrishnas/LTspice_Examples/actions/workflows/checks.yml)

A free, hands-on course that starts with one resistor and one capacitor and ends with two complete designs: a **100 VA sine-wave inverter** and a **voltage regulator on a chip**.
Everything runs in the free simulator **LTspice**. You need no hardware and no other software.

<table>
<tr>
<td width="50%"><a href="4-projects/inverter"><img src="4-projects/inverter/img/load-step.png" alt="Inverter load step"></a></td>
<td width="50%"><a href="4-projects/ldo"><img src="4-projects/ldo/img/load-step.png" alt="Regulator load step"></a></td>
</tr>
<tr>
<td><b><a href="4-projects/inverter">100 VA pure-sine inverter</a></b><br>48 V DC to 24 V AC with analog control. 0.1% distortion, recovers from a full load step in 57 µs, survives a short circuit, stable in all of 100 random builds.</td>
<td><b><a href="4-projects/ldo">1.8 V regulator on a chip</a></b><br>36 parts in the open SKY130 process, no external capacitor. Stable from 0 to 4 mA, checked over process, voltage, temperature and mismatch.</td>
</tr>
</table>

<sub>Both are simulated and not yet built. Each project says what is still missing.</sub>

## Start here

1. [Install LTspice and get this repository](docs/setup.md)
2. Open `1-core/00-first-circuit/rc-step.asc` and press **Run**
3. Follow [lesson 00](1-core/00-first-circuit)

You should know what voltage, current and resistance are. The lessons explain the rest, and the [glossary](docs/glossary.md) helps when you forget a word.

## What makes it different

- **You predict first.** Every lesson works out the main results by hand, then simulates them. If they differ, you find out why.
- **Every lesson has a planted bug.** The schematic looks right and gives a wrong answer. Can you find it?
- **The results are checked.** A script runs the simulations and compares 230 results with their limits. The results tables are its output.
- **Failure is part of it.** You will see ringing, oscillation, saturation, thermal limits, and a simulator that lies.

## The lessons

Do the core first. Then choose a path, or do both.

```mermaid
flowchart LR
  C["<b>Core</b><br/>00 to 09"] --> P["<b>Power electronics</b><br/>10 to 16"] --> I["Project:<br/>inverter"]
  C --> A["<b>Chip design</b><br/>17 to 22"] --> L["Project:<br/>regulator"]
```

### Core · 1-core

| | Lesson | You will learn |
|---|---|---|
| 00 | [First circuit](1-core/00-first-circuit) | Draw, run, and read an RC filter three ways |
| 01 | [Circuit basics](1-core/01-circuit-basics) | Ohm, Kirchhoff, Thevenin, and the largest power a source can give |
| 02 | [RLC and damping](1-core/02-rlc-and-damping) | Why circuits ring, and how to stop it |
| 03 | [Diodes and rectifiers](1-core/03-diodes-and-rectifiers) | From AC to DC, and predicting the ripple |
| 04 | [Transistors](1-core/04-transistors) | Amplifying and switching |
| 05 | [Real op-amps](1-core/05-real-op-amps) | Bandwidth, slew rate and offset |
| 06 | [When the simulator lies](1-core/06-when-the-simulator-lies) | Five ways to get a confident wrong answer |
| 07 | [Loop gain and stability](1-core/07-loop-gain-and-stability) | The most useful lesson here |
| 08 | [Noise and tolerance](1-core/08-noise-and-tolerance) | Designs that work every time, not once |
| 09 | [Filters and driving an ADC](1-core/09-filters-and-adc-driving) | Getting a clean signal into a computer |

### Path A: power electronics · 2-power

| | Lesson | You will learn |
|---|---|---|
| 10 | [DC-DC converters](2-power/10-dc-dc-converters) | Buck, boost, and choosing an inductor |
| 11 | [Sensing](2-power/11-sensing) | Measuring what is not connected to ground |
| 12 | [Sine and triangle](2-power/12-sine-and-triangle) | Two oscillators |
| 13 | [PWM and dead time](2-power/13-pwm-and-dead-time) | A sine hidden in pulses |
| 14 | [Half-bridge](2-power/14-half-bridge) | Gate drive, ringing and losses with real MOSFETs |
| 15 | [Control loop](2-power/15-control-loop) | Two feedback loops, proved stable twice |
| 16 | [Filters, noise and heat](2-power/16-emi-and-heat) | What comes after "it works" |
| | **[Project: inverter](4-projects/inverter)** | All of it together, with a [design review](4-projects/inverter/design-review.md) and [build guide](4-projects/inverter/build.md) |

### Path B: chip design · 3-chip

These lessons use real transistor models of [SkyWater SKY130](models/sky130), a chip process that is open to everyone.

| | Lesson | You will learn |
|---|---|---|
| 17 | [SKY130 transistors](3-chip/17-sky130-transistors) | Choosing a size from charts |
| 18 | [Current mirrors](3-chip/18-current-mirrors) | Copying a current, and making the first one |
| 19 | [Differential amplifier](3-chip/19-differential-amplifier) | The most common block on any analog chip |
| 20 | [Two-stage op-amp](3-chip/20-two-stage-op-amp) | High gain that stays stable |
| 21 | [Bandgap reference](3-chip/21-bandgap-reference) | A voltage that ignores temperature |
| 22 | [Corners, mismatch and layout](3-chip/22-corners-and-mismatch) | Does it still work on a bad day? |
| | **[Project: regulator](4-projects/ldo)** | All of it together, with the [way to a real chip](4-projects/ldo/tapeout.md) |

### Gallery · 5-gallery

[16 short examples](5-gallery) of what else LTspice can do: signals on long wires, antenna matching, a crystal oscillator, a phase-locked loop, a motor, a battery, sound you can listen to, and more.

**Looking for one feature?** The [LTspice guide](docs/using-ltspice.md) lists every kind of analysis and where it is used.

## How far you can trust the numbers

| | |
|---|---|
| **Simulated** | Everything. Run with LTspice 26.2.1 on Windows. |
| **Compared with a second simulator** | The SKY130 models and circuits, with ngspice: eight results agree within 0.5%. |
| **Measured on hardware** | Nothing yet. The [inverter](4-projects/inverter) has a [build guide](4-projects/inverter/build.md), and its table has an empty *Measured* column. |

If you build something, please open an issue and say how it went.

## More

[Setup](docs/setup.md) · [LTspice guide and feature list](docs/using-ltspice.md) · [Glossary](docs/glossary.md) · [LTspice from Python](docs/python.md) · [LTspice with an AI agent](docs/ai-agent.md) · [Maintaining this repository](docs/maintaining.md)

Free to use and share under the [MIT licence](LICENSE). The SKY130 models have their own [Apache 2.0 licence](models/sky130/LICENSE).
LTspice is a product of Analog Devices. This course is independent of them.
