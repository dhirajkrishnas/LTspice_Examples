# LTspice guide

What to press, and where each feature is used in this course. For everything else, open **Help** in LTspice, or Analog Devices' [reference on GitHub](https://github.com/analogdevicesinc/ltspice-reference).

## Draw

| Key | | Key | |
|---|---|---|---|
| `R` `C` `L` `D` `V` `I` | place a part | `W` | wire |
| `P` | any other part | `G` | ground. **Every circuit needs one** |
| `N` | name a wire | `T` | comment |
| `.` | SPICE directive | `Ctrl+R`, `Ctrl+E` | rotate, mirror |
| `M`, `S` | move, or move with the wires | `Del` | delete |
| `Ctrl+C` | copy a part | `Ctrl+Z` | undo |
| `Space` | zoom to fit | `Esc` | stop what you are doing |

Right-click a part to change its value.

**Units:** `f p n u m k Meg G T`. Upper and lower case mean the same, so **`M` is milli** and a million is `Meg`.

## Run and look

| | |
|---|---|
| `Alt+R`, `Alt+S` | run or pause, stop |
| Click a wire | its voltage |
| Click a part | its current. On a transistor or op-amp, click one of its pins |
| Drag from one wire to another | the voltage between them |
| `Alt` + click a part | its power |
| Click a trace name | cursor |
| `Ctrl` + click a trace name | average and RMS of what is visible, or the integral |
| Right-click a trace name | change its formula, for example `V(out)/V(in)` |
| **View** → **FFT** | the spectrum (click the plot window first) |
| `Ctrl+L` | log, with the `.meas` results |

## Which analysis?

| Question | Command | Used in |
|---|---|---|
| What happens over time? | `.tran` | [00](../1-core/00-first-circuit) and almost everywhere |
| What happens at each frequency? | `.ac` | [00](../1-core/00-first-circuit), [02](../1-core/02-rlc-and-damping), [07](../1-core/07-loop-gain-and-stability) |
| What if I turn a voltage slowly, or the temperature? | `.dc` | [01](../1-core/01-circuit-basics), [03](../1-core/03-diodes-and-rectifiers), [21](../3-chip/21-bandgap-reference) (temperature) |
| Where does it rest without a signal? | `.op` | LTspice works it out at the start of most runs. With `.op` alone it is all you get |
| Gain and resistances in one step? | `.tf` | [Temperature sensor](../5-gallery/temperature-sensor) |
| How much noise? | `.noise` | [08](../1-core/08-noise-and-tolerance), [20](../3-chip/20-two-stage-op-amp), [regulator](../4-projects/ldo) |
| How much distortion? | `.four` | [06](../1-core/06-when-the-simulator-lies), [Guitar distortion](../5-gallery/guitar-distortion) |
| Is the loop stable? | loop gain with `.ac` | [07](../1-core/07-loop-gain-and-stability), [15](../2-power/15-control-loop), [20](../3-chip/20-two-stage-op-amp) |
| Is a **switching** loop stable? | `.fra` | [Loop analyzer](../5-gallery/loop-analyzer), [15](../2-power/15-control-loop) does it by hand |
| S-parameters? | `.net` | [Antenna matching](../5-gallery/s-parameters) |

## Try many versions

| Question | Command | Used in |
|---|---|---|
| Several values of a part | `.step param` | [02](../1-core/02-rlc-and-damping) |
| Several temperatures | `.step temp` | [Temperature sensor](../5-gallery/temperature-sensor), [22](../3-chip/22-corners-and-mismatch) |
| Random parts (Monte Carlo) | `mc()` with `.step` | [08](../1-core/08-noise-and-tolerance), [inverter](../4-projects/inverter) |
| Process corners and mismatch of a chip | `.step param corner` | [22](../3-chip/22-corners-and-mismatch) |
| Read numbers off the curves | `.meas` | everywhere |

## Describe parts that are not in the library

| I have | Use | Used in |
|---|---|---|
| A formula | `B` source: `V=` or `I=` | [06](../1-core/06-when-the-simulator-lies), [15](../2-power/15-control-loop) |
| A table | `table()` | [Battery](../5-gallery/battery) |
| A transfer function | `Laplace=` | [Heartbeat](../5-gallery/heartbeat) |
| A resistor with a formula | `{...}` as its value | [Temperature sensor](../5-gallery/temperature-sensor) |
| A transistor or diode from a datasheet | `.model` | [Crystal oscillator](../5-gallery/crystal-oscillator) |
| An ideal switch | `SW` model | [09](../1-core/09-filters-and-adc-driving) |
| A model file from a manufacturer | `.lib` and a symbol | [Motor](../5-gallery/dc-motor), [17](../3-chip/17-sky130-transistors) |
| My own circuit, used many times | hierarchy | [Build your own block](../5-gallery/build-your-own-block) |
| Coupled coils | `K` statement | [11](../2-power/11-sensing), [15](../2-power/15-control-loop) |
| A core that saturates | `Hc`, `Bs`, `Br` | [10](../2-power/10-dc-dc-converters), [Saturation](../5-gallery/transformer-saturation) |
| A long cable | `tline` | [Transmission line](../5-gallery/transmission-line) |
| Heat | thermal resistors, or `SOAtherm` | [16](../2-power/16-emi-and-heat), [MOSFET temperature](../5-gallery/mosfet-temperature) |
| Rules and states | `.machine` | [Traffic light](../5-gallery/state-machine) |

## Signals in and out

| | | Used in |
|---|---|---|
| Any shape | `PULSE`, `SINE`, `PWL` | [00](../1-core/00-first-circuit), [21](../3-chip/21-bandgap-reference) |
| From a text file | `PWL file=` | [Heartbeat](../5-gallery/heartbeat) |
| To a sound file | `.wave` | [Guitar distortion](../5-gallery/guitar-distortion) |
| Automotive test pulses | `ISO7637-2` | [Car power surge](../5-gallery/car-power-surge) |

## Not covered here

`.func`, `.ic` and `.save` are used where they are needed, without a lesson of their own. These have no example here: `.nodeset`, `.savebias` and `.loadbias`, IGBTs, and
the heat sink and circuit board models `SOAtherm-HeatSink` and `SOAtherm-PCB`. For an IGBT, see LTspice's own examples: **File** → **Open Examples** → `Educational`.
