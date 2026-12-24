# Gallery

Short examples of what else LTspice can do. Each one is a single schematic and one page. They do not depend on each other: pick what looks interesting.

## Power and motors

| | Example | Shows |
|---|---|---|
| <img src="dc-motor/img/start.png" width="260" alt="A DC motor from a model file"> | [A DC motor from a model file](dc-motor) | `.lib`, `.subckt`, your own symbol: how to use a downloaded model |
| <img src="battery/img/discharge.png" width="260" alt="How long does the battery last?"> | [How long does the battery last?](battery) | behavioural model, `table()` |
| <img src="transformer-saturation/img/saturation.png" width="260" alt="When a magnetic core gives up"> | [When a magnetic core gives up](transformer-saturation) | non-linear inductor (`Hc`, `Bs`, `Br`) |
| <img src="mosfet-temperature/img/temperature.png" width="260" alt="How hot does the MOSFET get?"> | [How hot does the MOSFET get?](mosfet-temperature) | `SOAtherm-NMOS`, thermal simulation |
| <img src="car-power-surge/img/surge.png" width="260" alt="Surviving a car battery"> | [Surviving a car battery](car-power-surge) | ISO 7637-2 test pulses, TVS diode |

## Signals

| | Example | Shows |
|---|---|---|
| <img src="heartbeat/img/heartbeat.png" width="260" alt="Cleaning up a heartbeat"> | [Cleaning up a heartbeat](heartbeat) | a signal from a text file (`PWL file=`), `Laplace` sources |
| <img src="temperature-sensor/img/temperature.png" width="260" alt="A temperature sensor for 10 cents"> | [A temperature sensor for 10 cents](temperature-sensor) | `.step temp`, `.tf`, a resistor with a formula |
| <img src="photodiode-amplifier/img/pulse.png" width="260" alt="Photodiode amplifier"> | [Photodiode amplifier](photodiode-amplifier) | transimpedance amplifier, choosing one capacitor |
| <img src="guitar-distortion/img/clipping.png" width="260" alt="Guitar distortion you can listen to"> | [Guitar distortion you can listen to](guitar-distortion) | `.wave`: sound output, `.four`: harmonics |
| <img src="crystal-oscillator/img/start-up.png" width="260" alt="8 MHz crystal oscillator"> | [8 MHz crystal oscillator](crystal-oscillator) | `xtal`, oscillator start-up |
| <img src="phase-locked-loop/img/lock.png" width="260" alt="Phase-locked loop"> | [Phase-locked loop](phase-locked-loop) | `modulate`, `B` sources, feedback in frequency |

## High frequency

| | Example | Shows |
|---|---|---|
| <img src="transmission-line/img/edges.png" width="260" alt="Why fast signals need a series resistor"> | [Why fast signals need a series resistor](transmission-line) | `tline`, reflections |
| <img src="s-parameters/img/s-parameters.png" width="260" alt="Matching a 433 MHz antenna"> | [Matching a 433 MHz antenna](s-parameters) | `.net`, S-parameters |

## Tools and tricks

| | Example | Shows |
|---|---|---|
| <img src="loop-analyzer/img/loop-analyzer.svg" width="260" alt="Measuring a loop like in the lab"> | [Measuring a loop like in the lab](loop-analyzer) | frequency response analyzer: `fra` part and `.fra` command |
| <img src="build-your-own-block/img/response.png" width="260" alt="Build your own block"> | [Build your own block](build-your-own-block) | hierarchical schematic, own symbol, parameters |
| <img src="state-machine/img/states.png" width="260" alt="Traffic light"> | [Traffic light](state-machine) | `.machine`: a state machine in SPICE |

## More examples

LTspice comes with its own collection: **File** → **Open Examples**. `Educational` has more than 80 small circuits, and `Applications` has a ready test circuit for thousands of Analog Devices parts.

Next: [the lessons](../README.md#the-lessons), or [every feature and where it is used](../docs/using-ltspice.md).
