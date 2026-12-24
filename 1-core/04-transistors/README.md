# 04 · Transistors: amplifier and switch

**You will learn** the two jobs of a transistor: amplifying small signals, and switching power on and off.

**Before this:** [03 · Diodes and rectifiers](../03-diodes-and-rectifiers)

## Job 1: the amplifier

![Amplifier](img/amplifier-gain.svg)

A transistor turns a small change in base voltage into a change in collector current, and `RC` turns that current back into a voltage.
First it needs a steady **bias** current, so the signal has room to move both up and down.

**Predict the bias**

- Base: $12 \times \frac{10}{57} = 2.1$ V. The emitter sits about 0.67 V lower, at 1.43 V.
- Current: $1.43 / 1500 = 0.95$ mA, so the collector sits at $12 - 0.95\,\text{mA} \times 4.7\,\text{k}\Omega = 7.5$ V.

**Predict the gain**

- The transistor's own emitter resistance is $r_e = V_T / I_C = 26\,\text{mV} / 0.95\,\text{mA} = 27$ Ω.
- `CE` shorts out `RE2` for signals, but not `RE1`, so
  $\text{gain} = -\frac{4.7k \parallel 100k}{27 + 100} = -35$.

`RE1` costs gain on purpose. Without it the gain would depend on $r_e$, which changes with temperature and with the signal itself.

A signal that is too big **clips**. The top goes flat when the transistor is fully off, and the bottom when it is fully on.

![Clipping](img/clip.png)
![Gain](img/gain.png)

## Job 2: the switch

![Switch](img/switch.svg)

A MOSFET is a resistor you turn on with voltage. Here it drives a relay coil: 120 Ω and 50 mH. The transistor adds about 2 Ω, so the current is $12/122 = 98$ mA.

The danger is **turning off**. The coil's current cannot stop at once, and $V = L\,di/dt$ becomes as large as it needs to be to keep it flowing.
`D1` gives that current a safe path back to the supply, which holds the drain at $12 + 0.8 = 12.8$ V.

![Switch waveforms](img/switch.png)

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Collector current | 950 µA | **949 µA** | ±5% of hand value | ✅ |
| Collector voltage | 7.5 V | **7.54 V** | ±4% of hand value | ✅ |
| Gain at 1 kHz | 35 V/V | **34.8 V/V** | ±8% of hand value | ✅ |
| Low corner | – | **30.1 Hz** | 5 Hz to 60 Hz | ✅ |
| High corner | – | **15.3 MHz** | at least 1 MHz | ✅ |
| Coil current | 98 mA | **98.2 mA** | ±3% of hand value | ✅ |
| Voltage lost in the switch | – | **216 mV** | at most 500 mV | ✅ |
| Highest drain voltage | 12.8 V | **12.8 V** | ±5% of hand value | ✅ |
<!-- /results -->

## Find the bug

`bug.asc` turns the coil on perfectly. Plot the drain voltage at 5 ms. Would you build it?

<details><summary>Answer</summary>

`D1` is missing, so the drain shoots far above the supply, to about 3900 V in this simulation. The 2N7002 is rated for 60 V and would break down.
**LTspice will not warn you.** This model has no breakdown voltage in it, so the simulation carries on with a
transistor that would already be dead. Check peak voltage, current and power against the datasheet yourself, every time.

</details>

## Try it

1. Set `RE1` to `1u`, which is as good as a short circuit. How much gain do you get in `amplifier-gain.asc`, and what happens to the shape of the 20 mV signal in `amplifier-clip.asc`?
2. Set the temperature to 75 °C with `.temp 75`. How far do the bias and the gain move from their values at 27 °C?
3. Drive the 2N7002 gate with 2.5 V instead of 5 V. Why does it get hot? Hold `Alt` and click the transistor to plot its power.

<details><summary>Answers</summary>

1. The gain rises from 35 to 167, close to $4.5\,\text{k}\Omega / 27\,\Omega$. The shape gets worse: the output now swings 2.7 V up but 3.7 V down, and the distortion grows from 0.9% to 17%. The signal itself changes $r_e$, and nothing hides that any more.
2. Not far. The collector current rises from 0.95 mA to 1.01 mA and the collector drops from 7.5 V to 7.3 V, because the base-emitter voltage falls by about 2 mV per degree. The gain falls by 2%, from 34.8 to 34.1. With `RE1` shorted it falls by 8.5%.
3. The model starts to conduct at 1.6 V, so 2.5 V turns it on only partly. It passes 62 mA and drops 4.6 V, which makes 285 mW of heat instead of 21 mW. The coil also gets less current than it needs.

</details>

**Next:** [05 · Real op-amps](../05-real-op-amps)
