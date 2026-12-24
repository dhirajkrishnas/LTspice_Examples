# 16 · Filters, noise and heat

**You will learn** how to keep switching noise out of the supply, why an input filter can make a good converter oscillate, and how to predict temperature.

**Before this:** [15 · Control loop](../15-control-loop)

## 1. Keep the noise in

The bridge draws its current in 80 kHz pulses. Without a filter, the supply cable becomes a radio antenna. An LC filter lets the capacitor deliver the pulses,
so the supply sees only the average.

![Filter](img/filter-sweep.svg)

Far above resonance, the part that escapes is $\frac{1}{(2\pi f)^2 LC} = 1.79 \times 10^{-3}$. For every amp of ripple, the supply sees 1.8 mA.

## 2. The filter bites back

A regulated converter takes **constant power**. If its input voltage falls, it draws **more** current. That is the opposite of a resistor:

$$R_{in} = -\frac{V^2}{P} = -\frac{48^2}{110} = -21\ Ω$$

A resistor damps ringing. A negative one feeds it. Together with a good, low-loss LC filter, the bus oscillates by itself.

![Input filter](img/input-filter.svg)
![Bus voltage](img/bus.png)

**The fix** is `C2` with `R1`: a cheap electrolytic capacitor, several times larger than `C1`, with a resistor close to $\sqrt{L/C} = 1$ Ω.
Here, a "worse" capacitor makes a better circuit.

## 3. Heat is a circuit too

| Heat | Circuit |
|---|---|
| power (W) | current |
| temperature (°C) | voltage |
| thermal resistance (°C/W) | resistance |
| heat capacity (J/°C) | capacitance |

![Thermal model](img/heat.svg)

This MOSFET is cooled by the board alone: 50 °C/W to 40 °C air. Its resistance grows by about 0.7% per °C, so **hot means more loss, and more loss means hotter**. Solving for the balance,

$$T = \frac{40 + 50\,(0.1 + P_{25}\,(1 - 0.007 \times 25))}{1 - 50 \times 0.007 \times P_{25}}, \qquad P_{25} = I^2 \times 14\text{ m}Ω$$

gives 52.5, 79.9 and 152 °C. The last one is above the usual 150 °C limit. When $50 \times 0.007 \times P_{25}$ reaches 1 there is **no** balance, and the part destroys itself (**thermal runaway**).

![Heating](img/heat.png)

## Results

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Ripple that reaches the supply at 80 kHz | 1.79 mA/A | **1.79 mA/A** | ±3% of hand value | ✅ |
| Filter peak without damping | – | **58.6 A/A** | at least 10 A/A | ✅ |
| Filter peak with damping | – | **1.4 A/A** | at most 1.6 A/A | ✅ |
| Bus wobble after 9 ms, no damping | – | **55 V** | at least 20 V | ✅ |
| Bus wobble after 9 ms, with damping | – | **0 V** | at most 100 mV | ✅ |
| MOSFET temperature at 3 A | 52.5 °C | **52.5 °C** | ±2% of hand value | ✅ |
| MOSFET temperature at 6 A | 79.9 °C | **79.9 °C** | ±2% of hand value | ✅ |
| MOSFET temperature at 9 A | 152 °C | **152 °C** | ±2% of hand value | ✅ |
<!-- /results -->

## Find the bug

Someone "improved" `bug.asc` with a better damping capacitor. Now the bus still wobbles long after a load step. What went wrong?

<details><summary>Answer</summary>

`R1` is 1 mΩ instead of 1 Ω. The extra capacitor is there, but nothing takes energy out of the ringing. In a real circuit this happens when
an electrolytic capacitor is replaced by a low-ESR polymer or ceramic one. **The ESR was doing a job.**

</details>

## Try it

1. Find the largest current for which the MOSFET stays below 100 °C.
2. Halve `R2` with a heat sink. Now what is the largest current?
3. Real EMI limits are checked through a **LISN**, a standard network that gives a 50 Ω measuring point. Add one: 50 µH in series with the supply, and 0.1 µF into 50 Ω from the bus side.
4. Raise the load power to 200 W. How much damping does the filter need now?

**Next:** [the inverter project](../../4-projects/inverter)
