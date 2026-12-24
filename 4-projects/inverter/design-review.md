# Design review

The reasons behind the [inverter](README.md), written the way a colleague would want to read them before approving a build.

## Choices

| Decision | Chosen | Rejected, and why |
|---|---|---|
| Voltage | 48 V in, 24 V AC out | 400 V in, 230 V out. The same control works, but a mistake could kill. This version teaches as much and can sit on a desk |
| Topology | full bridge | half bridge: needs twice the supply voltage, and a split capacitor bank |
| PWM | unipolar, 40 kHz | bipolar: ripple at 40 kHz instead of 80 kHz, and twice the voltage step, so the filter would need about 8 times the LC for the same output ripple |
| Control | capacitor-current damping with a voltage PI loop | voltage loop only: with no load, the filter peak at 5 kHz limits it to less than 100 Hz. A damping resistor would work, but burns power |
| Current sensor for damping | 1:100 current transformer | shunt: both ends of the filter capacitor move with the bridge, so it would need a fast isolated amplifier |
| MOSFET | 100 V, 14 mΩ, fast body diode | 100 V, 7.4 mΩ (AONR66922). Lower conduction loss, but the slow body diode in its model rang up to 120 V in [lesson 14](../../2-power/14-half-bridge) |
| Fault response | latch off | current limiting: gentler, but needs a second control loop that must also be proved stable |

## Main numbers

| Quantity | Calculation | Value |
|---|---|---|
| Output current | 100 VA / 24 V | 4.2 A rms, 5.9 A peak |
| Modulation depth | 33.9 / 48 | 0.71 |
| Lowest supply voltage | the sine begins to clip at about 35 V, plus 10% for the loop to work with | about 40 V |
| Filter inductor, total | 48 V / (8 × 40 kHz × 1.5 A) | 100 µH |
| Inductor ripple | 25% of the peak current | 1.5 A peak to peak |
| Filter capacitor | resonance at 5 kHz: 100 times the output, 1/16 of the ripple | 10 µF |
| Output ripple | 1.5 A / (8 × 10 µF × 80 kHz) | 0.23 V peak to peak |
| Damping resistance | 2π × 12 kHz × 100 µH | 7.5 Ω |
| Trip level | above the 13.1 A that the inductor carries with the rectifier load, below inductor saturation | 16 A |

## Gate drive and snubbers

The first version had one 33 Ω resistor per gate and one snubber per leg, as in [lesson 14](../../2-power/14-half-bridge). It passed every voltage limit, but it hid two problems:

- **False turn-on.** When one MOSFET of a leg switches on, the jump of the switch node pushes current into the gate of its partner. That gate rose to 2.9 V. The datasheet allows a threshold as low as 1.6 V, so both could conduct together.
- **Ringing on the upper MOSFET.** The only snubber sat between the switch node and ground. While the lower MOSFET is on, it is shorted and does nothing.

| Version, at the peak of the sine | Gate that should be off | Highest MOSFET voltage |
|---|---:|---:|
| First version | 2.9 V | 63 V |
| Second snubber, across the upper MOSFET | 2.8 V | 62 V |
| Second snubber, and fast turn-off (Schottky diode and 10 Ω) | 2.5 V | 68 V |
| Second snubber, and 2.2 nF from gate to source | 2.7 V | 52 V |
| Fast turn-off and 2.2 nF, without the second snubber | 1.0 V | **107 V** |
| **All three** | **0.7 V** | **51 V** |

Look at the fifth row. A gate held down firmly also makes the body diode of the MOSFET stop abruptly, and without the second snubber the voltage peak passes the 100 V rating. Fixing one problem alone could have destroyed the bridge.

## Losses

From `power-stage.asc`, with real MOSFET and driver models, at three points of the sine wave:

| Point on the sine | Output | Lost in the power stage |
|---:|---:|---:|
| 0.25 of the supply | 22 W | 0.5 W |
| 0.50 | 93 W | 1.2 W |
| 0.71 (the peak) | 189 W | 2.0 W |

Averaged over a cycle this is about 1.2 W, or almost 99% efficiency. At the peak the four MOSFETs take 1.2 W of the 2.0 W, the winding resistance of the inductors 0.65 W and the snubbers 0.2 W.

The file adds up the loss of each part. Input power minus output power gives the same answer only after the filter has settled completely: measured too early, it hides almost 1 W.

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
2. **Dead time distorts near zero current.** The loop leaves about 0.1% with 0.2 µs of dead time, and 0.18% with 0.3 µs.
3. **The latch needs a power cycle.** Fine on a bench, not in a product.
4. **No feedforward from the supply.** The loop gain rises with the 48 V rail. At 56 V it is 17% higher, and the crossover of the whole loop moves from 15.1 to 16.9 kHz. The phase margin stays above 60° ([lesson 15](../../2-power/15-control-loop)).
5. **The gate drive relies on short connections.** The diode, the 2.2 nF and the snubbers work only if they sit next to their MOSFET. The rest of the layout matters less: with 20 nH of stray inductance instead of 5 nH, the simulated peak is still only 71 V. Probe from drain to source, and from gate to source, first on a real board.
6. **The real triangle is smaller than the ideal one.** [Lesson 12](../../2-power/12-sine-and-triangle) gives ±2.3 V, but the control simulations use ±2.5 V. That adds about 8% to the loop gain, which costs no phase margin.
