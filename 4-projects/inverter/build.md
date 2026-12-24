# Build it

> **Nobody has built this yet.** Treat these steps as a plan, and check every part against its datasheet. 48 V is generally safe to touch when dry, but the supply can deliver enough current to burn you and start a fire.

## Parts

Parts named here have models in LTspice's own library. For the rest, the rating is what matters. Check stock before you design the board.

| Block | Part | Quantity | Rating that matters |
|---|---|---:|---|
| Bridge | AONR66924 MOSFET | 4 | 100 V, 14 mΩ |
| Gate drive | LTC4446 half-bridge driver | 2 | 100 V, 12 V supply |
| Gate drive | BAT46WJ diode | 2 | 100 V Schottky |
| Gate drive | 33 Ω resistor, 100 nF 25 V X7R | 4, 2 | |
| Snubber | 4.7 Ω 0.5 W, 1 nF 100 V C0G | 2, 2 | |
| Bus capacitors | 47 µF ceramic or film, 220 µF electrolytic | 1, 1 | 80 V or more |
| Filter inductor | 50 µH | 2 | saturates above 20 A, below 20 mΩ |
| Filter capacitor | 10 µF film | 1 | 63 V AC |
| Current transformer | 1:100, with a 10 Ω 1% burden | 1 | 20 A peak, at least 10 mH |
| Shunt | 10 mΩ, 4-terminal | 1 | 3 W, 1% |
| Control | LT1499 quad op-amp | 1 | ±5 V |
| Oscillator | LT1498 dual op-amp, 2N5484 JFET, 1N4148 | 1, 1, 2 | |
| Triangle | LT1800 op-amp, LT1719 comparator | 1, 1 | |
| PWM and trip | LT1719 comparator | 3 | |
| Logic | 74HC14, 74HC08, 74HC74 | 1 each | 5 V |
| Output sensing | 169 kΩ and 10 kΩ, **0.1%** | 2, 2 | matching sets the accuracy |
| Timing | 1% resistors, C0G or film capacitors | – | X7R drifts too much |

Bench supplies: 48 V with an adjustable current limit, 12 V, and ±5 V.

## Test points

`48 V`, `12 V`, `+5 V`, `−5 V`, `sine`, `triangle`, `ctl`, `ctln`, all four gate signals **before** the drivers, both switch nodes, `ics`, `isense`, `trip`, both outputs. Put a ground pin next to every one.

## First power-up

Do these in order. Stop if a step fails.

1. **±5 V only.** The sine is 2 V peak and settles in about 2 s. The triangle is close to ±2.3 V at 40 kHz.
2. **±5 V, loop open** (`R8` out, a ±1 V sine into the PWM). Look at the four gate signals. The two of each leg must never overlap. The gap is 0.15 to 0.3 µs.
3. **Add 12 V, still no 48 V.** The low-side gates swing 0 to 12 V.
4. **48 V input set to 12 V, limit 0.2 A.** Look at the switch nodes. No load, loop still open.
5. **Check the current transformer.** Load the output lightly. `ics` must be in phase with the current into the filter capacitor. If it is upside down, swap its wires ([lesson 15](../../2-power/15-control-loop) shows why).
6. **Test the trip.** Lower the threshold to 1 A and load the output until it latches. Restore it.
7. **Close the loop at 12 V** with a small reference. The output must be a quiet sine. Buzzing or high-frequency noise means it is oscillating: stop.
8. **Raise the input to 48 V in steps of 6 V**, watching the switch-node peak and the temperature.
9. **Load it:** 10%, 50%, 100%, then the rectifier, then the short circuit.

Hold the bridge disabled until the sine has settled. During the first second it clips at 5 V.

## What to record

Fill in the *Measured* column of the [specification](README.md#specification): output voltage, distortion, efficiency, step response, trip time and temperature. **A difference from the simulation is a result, not a failure.** Write down why.
