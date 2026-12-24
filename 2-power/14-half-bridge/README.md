# 14 · Half-bridge: gate drive, ringing and losses

**You will learn** how to drive the upper switch, why switch nodes ring, and how to choose a gate resistor.

**Before this:** [13 · PWM and dead time](../13-pwm-and-dead-time)

![Half-bridge](img/half-bridge.svg)

Two MOSFETs, one gate driver. The inverter uses two copies of this. `L2` is not a part you buy: it is the 5 nH of
**stray inductance** in a short, good board layout.

## The bootstrap: a supply that rides up and down

The upper MOSFET's source jumps between 0 V and 48 V, and its gate must stay about 11 V **above** that.

- When the switch node is low, `C1` charges from 12 V through `D1`.
- When it goes high, `C1` rides up with it and powers the upper gate.

`C1` must hold much more charge than the gate needs. The gate takes 10 nC, so 100 nF loses only 0.1 V.

## The double-pulse test

This is how engineers measure a power switch, on the bench and in simulation:

1. **First pulse**, 12.5 µs: the current in `L1` ramps to $\frac{48 \times 12.5\,µ}{100\,µ} = 6$ A.
2. **Gap:** the upper switch turns off at 6 A. The current moves to the lower MOSFET.
3. **Second pulse:** the upper switch turns on into 6 A. This is the hard one.

## Why it rings

During the gap, current flows through the lower MOSFET's body diode. A diode that is carrying current cannot block voltage until its
charge is removed (**reverse recovery**). So for a few nanoseconds the upper switch sees almost a short circuit, and the current overshoots. When the diode
finally lets go, that extra energy, stored in `L2`, throws the switch node far above 48 V.

![Turn-on](img/turn-on.png)

A larger gate resistor turns the switch on more slowly, so the spike is smaller. The price is more heat.

| Gate resistor | Peak voltage | Energy lost per cycle at 6 A | Loss at 40 kHz |
|---:|---:|---:|---:|
| 4.7 Ω | about 91 V | 0.75 µJ | 0.03 W |
| 33 Ω | about 76 V | 4.0 µJ | 0.16 W |

The MOSFET is rated for 100 V. A common rule is to stay below **80%** of the rating, so this design uses 33 Ω. The extra 0.13 W is cheap.

`R3` and `C2` are a **snubber**: a small resistor and capacitor that soak up the ringing that is left.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Current when the switch opens | 6 A | **5.98 A** | ±1.5% of hand value | ✅ |
| High-side gate voltage | 11.6 V | **11 V** | ±8% of hand value | ✅ |
| Peak switch-node voltage, 4.7 Ω gate resistor | – | **90.6 V** | at least 80 V | ✅ |
| Peak switch-node voltage, 33 Ω gate resistor | – | **75.9 V** | at most 80 V | ✅ |
| Turn-on loss per pulse, 33 Ω | – | **2.07 µJ** | at most 5 µJ | ✅ |
| Turn-off loss per pulse, 33 Ω | – | **1.96 µJ** | at most 4 µJ | ✅ |
| False turn-on voltage at the low gate | – | **344 mV** | at most 1 V | ✅ |
<!-- /results -->

The last row matters. When the switch node jumps, it pushes current into the lower gate through the MOSFET's own capacitance. If that gate rose above about 2 V, both switches would be on.

## Find the bug

In `bug.asc` the high-side gate gets less than 3 V, and the current does not reach 6 A. One value is wrong.

<details><summary>Answer</summary>

`C1` is 470 pF instead of 100 nF. The gate takes 10 nC, but 470 pF at 12 V holds only 5.6 nC. The gate never gets its voltage, so the MOSFET stays half on, with
high voltage and high current together. **It would burn out in milliseconds.** Rule: make the bootstrap capacitor at least 10 times the gate charge divided by the drive voltage.

</details>

## Try it

1. Double `L2` to 10 nH, a mediocre layout. What does the peak become? Can a gate resistor still save it?
2. Remove the snubber. How long does the ringing last now?
3. Replace the MOSFETs with `AONR66922`. It has half the resistance, but its body diode is far slower. What happens?

**Next:** [15 · Control loop](../15-control-loop)
