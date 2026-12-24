# 12 · Sine and triangle

**You will learn** how to make the two waveforms every analog inverter needs: a clean 50 Hz sine and a 40 kHz triangle.

**Before this:** [11 · Sensing](../11-sensing)

## The sine: a Wien bridge

![Sine oscillator](img/sine.svg)

`R1`, `C1`, `R2` and `C2` feed the output back to the `+` input. At one frequency only,

$$f = \frac{1}{2\pi RC} = \frac{1}{2\pi \times 31.8k \times 100n} = 50\text{ Hz}$$

the signal returns in phase and exactly **three times smaller**. So the amplifier needs a gain of exactly 3:

- a little less, and the sine dies away
- a little more, and it grows until it clips against the supplies

No fixed resistor is exact enough. The gain must be **adjusted all the time**.

| Part | Job |
|---|---|
| `J1`, a JFET | acts as a resistor controlled by voltage, about 470 Ω here |
| `D1`, `R7` | send in a pulse of current on every positive peak |
| `R8` | takes away a steady current, which sets the target |
| `U2`, `C5` | add up the difference and move the JFET's gate until the two balance |

How large is the sine? The loop settles when the average current through `D1` equals the 5 V / 3.83 MΩ = 1.31 µA that `R8` takes away. The input of `U2` supplies about 0.25 µA of it, so 1.06 µA is left for `D1`. The average of a half-wave is $V_{peak}/\pi$, less half of the diode drop (0.28 V at this tiny current):

$$V_{peak} = \pi \times (1.06\,µ \times 470k + 0.14) = 2.0\text{ V}$$

The input current matters here: 0.1 µA more or less moves the peak by 0.15 V. An op-amp with FET inputs would avoid that.

This is **automatic gain control** (AGC). It must be slow. If it reacts within one cycle, it bends the sine it is meant to protect.

![Start-up](img/start-up.png)

Look at the start. The sine clips at 5 V before the control catches up. The inverter must therefore **wait** for the
oscillator to settle before it switches on. Finding this in simulation costs nothing.

## The triangle: an integrator and a comparator

![Triangle generator](img/triangle.svg)

`U1` integrates a constant current, which gives a straight ramp. When the ramp reaches the threshold, `U2` flips and the ramp turns round.

- `U1`'s `+` input sits at 2.5 V, half of `U2`'s 0 to 5 V output, so the ramp is equally steep both ways.
- `R2 = R3` sets the turning points to ±2.5 V.
- Period: $T = 4RC = 4 \times 6.19k \times 1n = 24.8$ µs, which is 40.4 kHz.

![Triangle](img/triangle.png)

The simulated triangle stops a little short of ±2.5 V. The comparator's output does not quite reach 0 V and 5 V, so its
thresholds move inwards. A smaller triangle means a higher PWM gain, which the control loop must allow for.

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Sine frequency | 50 Hz | **50 Hz** | ±1% of hand value | ✅ |
| Sine peak | 2 V | **2.01 V** | ±3% of hand value | ✅ |
| Sine distortion | – | **0.0954%** | at most 0.3% | ✅ |
| Triangle frequency | 40.4 kHz | **40.5 kHz** | ±4% of hand value | ✅ |
| Triangle top | 2.5 V | **2.32 V** | ±12% of hand value | ✅ |
| Triangle bottom | -2.5 V | **-2.29 V** | ±12% of hand value | ✅ |
<!-- /results -->

## Find the bug

In `bug.asc` the sine never leaves the supply rails. This was a real mistake, made while this lesson was being written.

<details><summary>Answer</summary>

`D1` is reversed. A larger sine now pushes the gate voltage the **wrong way**, which raises the gain and makes the sine larger still. An amplitude
control is a feedback loop like any other, so its sign matters (see [lesson 05](../../1-core/05-real-op-amps)). When a
loop sits hard against a rail, check its sign before anything else.

</details>

## Try it

1. Change `R1` and `R2` for 60 Hz.
2. `C3` sits at the gate of the JFET. Shrink it to 100 pF. What happens to the distortion, and why?
3. What does a 1% error in `R3` do to the amplitude?

<details><summary>Answers</summary>

1. $R = \frac{1}{2\pi \times 60 \times 100n} = 26.5$ kΩ. LTspice then gives 60.05 Hz.
2. It rises from 0.1% to 0.7%, mostly at 100 Hz. The control voltage carries 0.25 V of ripple, and `C3` keeps much of it away from the gate. With 100 pF, twice as much ripple reaches the gate, so the resistance of the JFET changes within each cycle and bends the sine.
3. Hardly anything: the peak stays within 1% of 2 V. The loop moves the JFET from 470 Ω to 570 Ω (`R3` 1% high) or 370 Ω (1% low), and the gain is 3 again. The amplitude is set by `R7`, `R8` and `D1`, not by `R3`.

</details>

**Next:** [13 · PWM and dead time](../13-pwm-and-dead-time)
