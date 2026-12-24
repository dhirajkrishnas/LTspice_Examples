# Build your own block

**Shows:** hierarchical schematic, own symbol, parameters

`lowpass.asc` is an ordinary schematic with ports. `lowpass.asy` is its symbol. Together they are a new part that you can use like any other. Here it is used twice, with different parameters, to make a 4th-order filter.

![Schematic](img/build-your-own-block.svg)

![lowpass](img/lowpass.svg)

![Result](img/response.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Gain at 1 kHz | -3.01 dB | **-3.01 dB** | ±3% of hand value | ✅ |
| Gain at 10 kHz | -80 dB | **-80 dB** | ±3% of hand value | ✅ |
<!-- /results -->

Each block takes its values from the parameters on its instance: `f0` and `Q`. The capacitors are computed inside: $C_1 = \frac{2Q}{2\pi f_0 R}$ and $C_2 = \frac{1}{4\pi f_0 R Q}$. Right-click a block and choose *Open Schematic* to look inside.

**Try it:** add a third block for a 6th-order filter. The three Q values are then 0.518, 0.707 and 1.932.

<details><summary>Answers</summary>

The gain at 1 kHz stays -3 dB, but at 10 kHz it is now -120 dB instead of -80 dB: each block adds 40 dB per decade. All three Q values change, also those of the first two blocks.

</details>

[Back to the gallery](../README.md)
