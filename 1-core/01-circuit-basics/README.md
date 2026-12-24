# 01 · Circuit basics: Ohm, Kirchhoff and Thevenin

**You will learn** the three rules behind every circuit, and how to shrink any resistor network to one source and one resistor.

**Before this:** [00 · First circuit](../00-first-circuit)

![Loaded divider](img/thevenin.svg)

## The idea

| Rule | In words |
|---|---|
| **Ohm** | $V = I R$: voltage across a resistor is current times resistance |
| **Kirchhoff, current** | What flows into a node flows out of it |
| **Kirchhoff, voltage** | Go round any loop and the voltages add to zero |

SPICE does exactly this. It writes one current equation per node and solves them all together.

**Thevenin's shortcut:** any mix of sources and resistors, seen from two terminals, behaves like one voltage
$V_{th}$ behind one resistance $R_{th}$.

- $V_{th}$ is the voltage with nothing connected.
- $R_{th}$ is that voltage divided by the current into a short circuit.

## Predict

For the 12 V divider above:

- $V_{th} = 12 \times \frac{1k}{3k+1k} = 3$ V
- $R_{th} = 3k \parallel 1k = 750$ Ω, so a short circuit takes $3/750 = 4$ mA
- The load gets the most power when it takes half the voltage: $\frac{V_{th}^2}{4R_{th}} = 3$ mW

Now use the shortcut on a circuit that is slow to solve any other way: a bridge with a 10 kΩ meter across it.

![Bridge](img/bridge.svg)

Remove `R5`. The two sides sit at 5.000 V and $10 \times \frac{1.1}{2.1} = 5.238$ V, so $V_{th} = 0.238$ V. The two sides
look like $500 + 523.8 = 1023.8$ Ω. Put the meter back: $I = \frac{0.238}{1023.8 + 10000} = 21.6$ µA.

## Simulate

`thevenin.asc` replaces the load with a current source and sweeps it from 0 to 4 mA with `.dc I1 0 4m 10u`.
That draws the whole load line in one run.

![Load line](img/load-line.png)

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Open-circuit voltage | 3 V | **3 V** | ±0.1% of hand value | ✅ |
| Short-circuit current | 4 mA | **4 mA** | ±0.1% of hand value | ✅ |
| Thevenin resistance | 750 Ω | **750 Ω** | ±0.1% of hand value | ✅ |
| Most power the load can take | 3 mW | **3 mW** | ±0.1% of hand value | ✅ |
| Current through the bridge | 21.6 µA | **21.6 µA** | ±0.5% of hand value | ✅ |
| Left node with the meter connected | 5.01 V | **5.01 V** | ±0.1% of hand value | ✅ |
<!-- /results -->

## Find the bug

In `bug.asc` the output **rises** as the load takes more current. What is wrong?

<details><summary>Answer</summary>

`I1` is upside down, so it pushes current into the output instead of drawing it out. In SPICE, positive current enters
the first terminal of a source and leaves from the second. The arrow on the symbol shows the direction. For the same reason, the current of a battery that is delivering power reads as negative.

</details>

## Try it

1. Change `R2` to 3 kΩ. Predict $V_{th}$, $R_{th}$ and the best load before you run it.
2. In the bridge, what value of `R4` makes the meter read zero? Check it.
3. Add `.tf V(out) V1` to `thevenin.asc` in place of the `.dc` line. LTspice reports the output resistance directly.

**Next:** [02 · RLC and damping](../02-rlc-and-damping)
