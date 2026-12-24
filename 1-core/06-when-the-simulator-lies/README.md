# 06 · When the simulator lies

**You will learn** five ways LTspice can give a confident wrong answer, and the habit that catches each one.

**Before this:** [05 · Real op-amps](../05-real-op-amps)

## The idea

SPICE does not solve your circuit continuously. It takes **time steps**, guesses the next point, checks its error, and moves on.
Everything between two steps is invisible to it. Most wrong answers come from there.

## 1. The method can add or remove energy

This coil and capacitor have no resistance. They must ring for ever.

![Tank](img/ring-trap.svg)

![Trapezoidal](img/trap.png)
![Gear](img/gear.png)

Same circuit, same time step. The only change is `.options method=gear`. Gear integration damps fast ringing, which is
useful to hide numerical noise and **dangerous** when you are asking "will this ring?". Keep the default, trapezoidal (`trap`), unless you know why you are changing it.

## 2. It can step over a short event

![Pulse](img/pulse.svg)

`B1` makes a 4 µs pulse from a formula. In a 10 ms run LTspice may take steps of up to 10 µs (1/1024 of the run) and never see it. The fourth number in
`.tran 0 10m 0 1u` is the **largest step allowed**. 1 µs is enough to notice this pulse. To measure a shape, use at most 1/50 of the fastest thing you care about.
(A `PULSE` source is safe, because LTspice is told where its corners are.)

## 3. It compresses what it saves

To keep files small, LTspice can throw away points that lie almost on a straight line. That is fine for looking, and
bad for measuring distortion. Put `.options plotwinsize=0` on the schematic before any `.four` or FFT, so that this is certainly off.

## 4. `.ac` ignores limits

`.ac` replaces each part with a straight-line model at the operating point. It will happily show 1000 V at the output of a 5 V amplifier.

## 5. Models leave things out

A MOSFET model may have no breakdown voltage, and an ideal inductor never saturates. **LTspice does not tell you when a part is destroyed.**

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Ringing left after 160 cycles, trapezoidal | 1 V | **995 mV** | ±3% of hand value | ✅ |
| Ringing left after 160 cycles, Gear | – | **175 mV** | at most 500 mV | ✅ |
| Height of a 4 µs pulse in a 10 ms run | 1 V | **1 V** | ±0.1% of hand value | ✅ |
| Distortion of a pure sine | – | **0%** | at most 0.001% | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` puts a pure sine through one resistor and one capacitor, which cannot distort. `.four` reports distortion anyway. Two settings of `thd.asc` are missing. Which one causes the distortion?

<details><summary>Answer</summary>

The maximum time step. Without it LTspice takes only about 100 points per cycle, and `.four` reports 0.013%. With a largest step of 0.5 µs it reports 0.000000%.
The missing `plotwinsize=0` makes no difference in this run, but keep it as a habit.

The distortion is made by the simulator, not by the circuit. When you measure something
very small, first measure a circuit where the answer should be **zero**. Whatever you read is your measurement floor.

</details>

## If it will not converge

Try these in order:

1. Look for a real mistake: a floating node, a part value like `1M` (milli) that should be `1Meg`, or a loop of ideal voltage sources.
2. Add the resistance real parts have: `Rser` on inductors and capacitors, slower edges on pulses.
3. Replace sharp `if()` formulas with smooth ones, such as `tanh()`.
4. Add `startup` to `.tran`, or give starting voltages with `.ic`.
5. Only then loosen `reltol` or try the *Alternate* solver.

## Try it

1. Delete the `1u` from `pulse.asc`. Does the pulse survive?
2. In `ring-gear.asc`, make the largest step 1 ns. What happens to the false damping?
3. Halve the time step of any earlier lesson. If the answer changes, the first one was not converged. **Do this for every result you intend to trust.**

<details><summary>Answers</summary>

1. No: the result is 0 V. The largest step is then about 10 µs, and the 4 µs pulse falls between two points. If you move the pulse in time it is sometimes seen, by luck.
2. It disappears. After 100 µs, 0.99 V is left, the same as with the trapezoidal method. Gear is not wrong, but it needs much smaller steps.
3. An example from this page: `ring-gear.asc` ends at 0.17 V with 20 ns steps, 0.97 V with 5 ns and 0.99 V with 2 ns. The first answer was not converged, the last one is.

</details>

**Next:** [07 · Loop gain and stability](../07-loop-gain-and-stability)
