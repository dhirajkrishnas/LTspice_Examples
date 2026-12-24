# Surviving a car battery

**Shows:** ISO 7637-2 test pulses, TVS diode

A car supply is full of spikes. Test pulse 1 of ISO 7637-2 happens when a coil nearby is switched off: the 12 V line drops to -150 V. LTspice contains these test pulses as parts. `D1` blocks the negative voltage, `C1` keeps the load alive while the supply is gone for 0.2 s, and the TVS diode `D2` clamps anything too high.

![Schematic](img/car-power-surge.svg)

![Result](img/surge.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Lowest voltage on the car line | – | **-150 V** | at most -60 V | ✅ |
| Lowest voltage at the load | – | **8.48 V** | at least 6 V | ✅ |
| Highest voltage at the load | – | **13 V** | at most 30 V | ✅ |
<!-- /results -->

The unprotected line sees the full spike. The protected side only droops while `C1` supplies the load.

**Try it:** change the pulse: right-click `U1` and set the model to `Pulse2a_12V` (a positive spike). Which part does the work now?

[Back to the gallery](../README.md)
