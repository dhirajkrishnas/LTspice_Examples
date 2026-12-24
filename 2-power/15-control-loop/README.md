# 15 · Control loop

**You will learn** how feedback turns a rough switching bridge into a clean, stiff sine wave, and how to prove it is stable.

**Before this:** [14 · Half-bridge](../14-half-bridge), and [07 · Loop gain](../../1-core/07-loop-gain-and-stability)

Without feedback the output depends on the load, the supply and the dead time, and the LC filter rings at every change. This lesson closes the loop with four op-amps.

![Control circuit](img/switching.svg)

## Step 1: tame the filter

From [lesson 02](../../1-core/02-rlc-and-damping): 100 µH and 10 µF ring at 5 kHz with almost no damping. A real damping resistor would
burn power. Instead, **make the bridge behave like one**: measure the capacitor current and subtract it from the drive.

$$R_v = \underbrace{\frac{48}{2.5}}_{\text{bridge gain}} \times \underbrace{0.1}_{\text{V per A}} \times \underbrace{\frac{10k}{2.55k}}_{U3} = 7.5\ Ω$$

7.5 Ω is more than the 6.3 Ω needed for critical damping, and it dissipates nothing.

## Step 2: close the voltage loop

`U2` compares the output with the sine and corrects the difference. The proportional gain $K_p = 35.7k/10k$ sets the speed, and `C1` adds an integrator that removes the error at low frequency. With no load, the loop gain is

$$T(s) = \frac{19.2 \times 3.57 \times 0.0592}{1 + sR_vC + s^2LC}\left(1 + \frac{1}{sR_7C_1}\right)$$

The factors are the bridge gain (48/2.5), $K_p$ and the output sensing (10k/169k). Setting $|T| = 1$ gives a crossover of **8 kHz** with **65°** of phase margin. That is 160 times faster than the 50 Hz sine, and 10 times slower than the 80 kHz ripple.

The sensing also sets the output: a reference of 2.015 V peak gives 2.015 × 16.9 = 34 V peak, which is 24 V rms.

## Step 3: check it, twice

`.ac` cannot analyse a circuit that switches. So use an **averaged model**: replace the PWM and the bridge with their average, $48 \times \text{duty}$. That circuit is smooth, and `.ac` works (`voltage-loop.asc`).

But is the average honest? `switching-loop.asc` checks it on the real switching circuit. It injects a small sine into the loop at four frequencies and measures what comes back.

![Loop gain](img/loop-gain.png)

The dots land on the line: 6.7 kHz and 73° measured, against 6.8 kHz and 73° predicted, at full load.

LTspice can do this for you: its `fra` part with the `.fra` command injects the sines and draws the Bode plot. See `examples/Educational/FRA` in your LTspice folder.

> **Two loops, two checks.** The current loop sits inside the voltage loop. `total-loop.asc` breaks the circuit where **both** pass, at the output of `U3`.
> A design is only stable if that point is stable too.

## Results

![Waveforms](img/waveforms.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Voltage loop crossover, no load | 8 kHz | **7.93 kHz** | ±5% of hand value | ✅ |
| Voltage loop phase margin, no load | 65° | **64.1°** | ±5% of hand value | ✅ |
| Voltage loop phase margin, full load | – | **73.3°** | at least 60° | ✅ |
| Phase margin of both loops together, worst case | – | **60.2°** | at least 50° | ✅ |
| Crossover measured on the switching circuit | 6.8 kHz (averaged model) | **6.74 kHz** | ±8% of hand value | ✅ |
| Phase margin measured on the switching circuit | 73° (averaged model) | **73.2°** | ±8% of hand value | ✅ |
| Output | 24 V | **24 V** | ±1% of hand value | ✅ |
| Distortion | – | **0.0998%** | at most 0.5% | ✅ |
<!-- /results -->

## Find the bug

In `bug.asc` the phase margin is negative at every load. One part is connected the wrong way round.

<details><summary>Answer</summary>

The current transformer's output winding is reversed. The loop now **adds** the capacitor current instead of subtracting it, which gives the filter
negative resistance: it feeds the ringing. Swapping two transformer wires is one of the easiest mistakes to make on a real board. Check polarity at low voltage, with the loop open.

</details>

## Try it

1. Remove the damping: set `R9` to 1 GΩ in `voltage-loop.asc`. What is the phase margin now? How slow must the loop become before it is stable without a load?
2. Double the loop gain in `total-loop.asc`: `R7` to 71.4k and `C1` to 5n. The error halves. What happens to the phase margin?
3. The 48 V supply rises to 56 V (change it in both `B1` and `B2`). The bridge gain rises with it. Is the loop still stable?

<details><summary>Answers</summary>

1. 15° at full load and −3° without a load, so it oscillates at about 11 kHz. A smaller $K_p$ alone is not enough, because the integrator still meets the tall filter peak at 5 kHz. It takes almost no $K_p$ **and** a `C1` of about 330 nF. The crossover is then 55 Hz, useless for a 50 Hz sine.
2. The worst case falls from 60° to 44°, and the crossover rises from 15 kHz to 18 kHz. It still works, but 45° is the usual minimum, before any part tolerance.
3. Yes. The gain is 17% higher, but so is the damping resistance. The worst case of the total loop is 63°, with the crossover at 16.9 kHz instead of 15.1 kHz.

</details>

**Next:** [16 · Filters, noise and heat](../16-emi-and-heat)
