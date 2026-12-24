# Design review

The reasons behind the [inverter](README.md), written the way a colleague would want to read them before approving a build.

## Choices

| Decision | Chosen | Rejected, and why |
|---|---|---|
| Voltage | 48 V in, 24 V AC out | 400 V in, 230 V out. The same control works, but a mistake could kill. This version teaches as much and can sit on a desk |
| Topology | full bridge | half bridge: needs twice the supply voltage, and a split capacitor bank |
| PWM | unipolar, 40 kHz | bipolar: ripple at 40 kHz instead of 80 kHz, so the filter would need about 4 times the LC |
| Control | capacitor-current damping with a voltage PI loop | voltage loop only: the filter peak at 5 kHz limits it to a few hundred Hz. A damping resistor would work, but burns power |
| Current sensor for damping | 1:100 current transformer | shunt: both ends of the filter capacitor move with the bridge, so it would need a fast isolated amplifier |
| MOSFET | 100 V, 14 mΩ, fast body diode | 100 V, 7.4 mΩ. Lower conduction loss, but its slow body diode rang up to 120 V in [lesson 14](../../2-power/14-half-bridge) |
| Fault response | latch off | current limiting: gentler, but needs a second control loop that must also be proved stable |

## Main numbers

| Quantity | Calculation | Value |
|---|---|---|
| Output current | 100 VA / 24 V | 4.2 A rms, 5.9 A peak |
| Modulation depth | 33.9 / 48 | 0.71 |
| Lowest supply voltage | 33.9 V + drops + 10% for the loop to work with | about 40 V |
| Filter inductor, total | 48 / (8 × 40 kHz × 1.5 A) | 100 µH |
| Inductor ripple | 25% of the peak current | 1.5 A peak to peak |
| Filter capacitor | resonance at 5 kHz: 100 times the output, 1/16 of the ripple | 10 µF |
| Output ripple | 1.5 A / (8 × 10 µF × 80 kHz) | 0.23 V peak to peak |
| Damping resistance | 2π × 12 kHz × 100 µH | 7.5 Ω |
| Trip level | above the 12.8 A rectifier peak, below inductor saturation | 16 A |

## Losses

From `power-stage.asc`, with real MOSFET and driver models, at three points of the sine wave:

| Point on the sine | Output | Lost in the power stage |
|---:|---:|---:|
| 0.25 of the supply | 22 W | 0.3 W |
| 0.50 | 94 W | 0.8 W |
| 0.71 (the peak) | 191 W | 1.5 W |

Averaged over a cycle this is about 0.8 W, which is a little over 99% efficiency.

**Do not quote that figure for the finished unit.** It leaves out inductor core loss, the control circuit, the input filter, connectors and wiring. A realistic total is 5 to 8 W, so expect 92 to 95%.

## What the simulation does not cover

| Not modelled | Why it matters | What to do |
|---|---|---|
| Core loss and saturation of the real inductor | heat, and loss of protection if it saturates below 16 A | choose one rated above 20 A, and measure its temperature |
| Noise coupled into the control ground | the most common reason a stable design misbehaves | keep power and signal grounds apart, and join them at the shunt |
| Real layout inductance | sets the ringing | place the bus capacitor within 10 mm of the MOSFETs |
| Oscillator and power stage in one run | 2 s of start-up against 200 ns steps | simulated separately. The build guide holds the bridge off until the sine has settled |
| Logic delays over temperature | dead time shifts | measure it on both legs, cold and warm |
| Conducted emissions | may fail a legal limit | needs a real board and a LISN |

## Weak points

1. **An empty capacitor trips the latch.** Large rectifier loads need a soft start.
2. **Dead time distorts near zero current.** The loop reduces it to about 0.1%, but it is the largest source of distortion left.
3. **The latch needs a power cycle.** Fine on a bench, not in a product.
4. **No feedforward from the supply.** The loop gain rises with the 48 V rail. At 56 V the crossover is 17% higher.
