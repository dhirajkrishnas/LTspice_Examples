# Surviving a car battery

**Shows:** ISO 7637-2 test pulses, TVS diode

A car supply is full of spikes. Test pulse 1 of ISO 7637-2 happens when a coil nearby is switched off: the 12 V line drops to -150 V. LTspice contains these test pulses as parts. `D1` blocks the negative voltage, `C1` keeps the load alive while the supply is gone for 0.2 s, and the TVS diode `D2` conducts if the load side ever gets above about 25 V.

![Schematic](img/car-power-surge.svg)

![Result](img/surge.png)

<!-- results -->
| Quantity | By hand | LTspice | Pass if | |
|---|---:|---:|---|---|
| Lowest voltage on the car line | – | **-150 V** | at most -60 V | ✅ |
| Lowest voltage at the load | – | **8.36 V** | at least 6 V | ✅ |
| Highest voltage at the load | – | **12.8 V** | at most 30 V | ✅ |
<!-- /results -->

The unprotected line sees the full spike. The protected side only droops while `C1` supplies the load: $12.8\ V \cdot e^{-0.2\ s / 0.47\ s} = 8.4$ V.

`D1` has 13 V on one side and -150 V on the other: 163 V in reverse. That is why it is a 200 V type. LTspice does not warn you about a 100 V diode here, because many diode models never break down. Check the ratings yourself.

**Try it:** change the pulse: right-click `U1` and set the model to `Pulse2a_12V` (a positive spike). Which part does the work now?

<details><summary>Answers</summary>

`C1`. The spike lasts only about 50 µs, and the capacitor swallows a peak of 54 A while the load rises by 2.5 V, to 15.4 V. The TVS diode carries no current. Delete `C1` and it has to work: it then takes about 36 A, and the load sees about 51 V.

</details>

[Back to the gallery](../README.md)
