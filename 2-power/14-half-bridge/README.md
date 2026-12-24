# 14 · Half-bridge: gate drive, ringing and losses

**You will learn** how to drive the upper switch, why switch nodes ring, and how to choose a gate resistor.

**Before this:** [13 · PWM and dead time](../13-pwm-and-dead-time)

![Half-bridge](img/half-bridge.svg)

Two MOSFETs, one gate driver. The inverter uses two copies of this. `L2` is not a part you buy: it is the 5 nH of
**stray inductance** in a short, good board layout.

## The bootstrap: a supply that rides up and down

The upper MOSFET's source jumps between 0 V and 48 V, and its gate must stay about 11 V **above** that.

- When the switch node is low, `C1` charges from 12 V through `D1`, which keeps about 0.4 V: 12 − 0.4 = 11.6 V.
- When it goes high, `C1` rides up with it and powers the upper gate.

`C1` must hold much more charge than the gate needs. The gate takes 12 nC here, so 100 nF loses only 0.12 V.
(The datasheet says 21 nC at 10 V, which is still only 0.2 V.)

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

| Gate resistor | Peak voltage | Energy the upper MOSFET loses per cycle at 6 A | Loss at 40 kHz |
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
| Upper MOSFET, energy lost per cycle, 4.7 Ω | – | **753 nJ** | at most 1 µJ | ✅ |
| Upper MOSFET, energy lost per cycle, 33 Ω | – | **4.03 µJ** | at most 5 µJ | ✅ |
| False turn-on voltage at the low gate pin | – | **2.38 V** | at most 2.64 V | ✅ |
<!-- /results -->

The last row matters. When the switch node jumps, it pushes current into the lower gate through the MOSFET's own capacitance. If that gate passes its threshold, both switches are on.

The threshold of this model is 2.64 V, so the pin stays just below it. That is **not** a safe margin:

- The chip has 1.4 Ω of its own in series with the gate. Behind it the voltage reaches about 3 V, so the lower MOSFET does conduct for 2 to 3 ns.
- The datasheet allows a threshold as low as 1.6 V.

Always measure at the gate pin, after the resistor. The driver side of `R2` shows only 0.34 V and looks perfectly safe.
The [inverter](../../4-projects/inverter/design-review.md#gate-drive-and-snubbers) shows how to fix it: a separate path for turning off, a capacitor from gate to source, and a second snubber across the upper MOSFET.

## Find the bug

In `bug.asc` the high-side gate gets less than 3 V, and the current does not reach 6 A. One value is wrong.

<details><summary>Answer</summary>

`C1` is 470 pF instead of 100 nF. The gate needs 12 nC, but 470 pF at 12 V holds only 5.6 nC. The gate never gets its voltage. As the current rises, the MOSFET
cannot carry it and drops 39 V at 4.5 A: about 175 W at the end of the pulse, and 0.6 mJ per pulse. At 40 kHz that is 24 W in a part that can lose about 2 W without a heat sink. **It would burn out within seconds.** Rule: make the bootstrap capacitor at least 10 times the gate charge divided by the drive voltage.

</details>

## Try it

1. Double `L2` to 10 nH, a mediocre layout. What does the peak become with 33 Ω? Can a larger gate resistor still save it?
2. Remove the snubber (`R3` and `C2`). How long does the ringing last now?
3. Replace both MOSFETs with `AONR66922`. It has half the resistance, but the body diode in its model is six times slower. What happens?

<details><summary>Answers</summary>

1. The peak rises from 76 V to 80 V, right at the limit. Yes: 47 Ω brings it back to 75 V, but the upper MOSFET then loses 5.4 µJ per cycle instead of 4.0 µJ.
2. About 0.7 µs until it is below 5 V. With the snubber it is over within 20 ns of the peak. The peak also grows, from 76 V to 92 V with 33 Ω.
3. The slow diode lets 60 to 76 A build up before it lets go, and the switch node hits 120 V with **either** gate resistor. It stops there only because the model breaks down at 120 V. The part is rated for 100 V, so this is a failure. Low resistance is not everything.

</details>

**Next:** [15 · Control loop](../15-control-loop)
