# LTspice from Python

A design is never simulated once. After each change you want to know whether **everything** still works. This page shows how this repository does that.
No extra package is needed for the first half.

## Run a schematic without the window

```text
"C:\Program Files\ADI\LTspice\LTspice.exe" -b my-circuit.asc
```

In PowerShell, put `&` in front. If you installed LTspice only for yourself, it is in `%LOCALAPPDATA%\Programs\ADI\LTspice`.

`-b` means batch. LTspice runs, writes `.log` and `.raw`, and closes. The `.meas` results are in the log, and also in a small SQLite database (`.db`) that Python can read directly.

## Use the helpers

[`scripts/lt.py`](../scripts/lt.py) is about 160 lines and does the rest. Run this in the folder of the repository:

```python
import sys
sys.path.insert(0, "scripts")
import lt

lt.simulate("1-core/00-first-circuit/rc-step.asc")
print(lt.read_measures("1-core/00-first-circuit/rc-step.asc"))   # {'tau': [0.000101], ...}

step = lt.read_raw("1-core/00-first-circuit/rc-step.asc")[0]     # needs numpy
print(step["time"][-1], step["V(out)"][-1])
```

With `.step`, every measurement is a list with one value per step, and `read_raw` returns one set of curves per step.

## Check a design like software

Each lesson has a `lesson.json` that says what to simulate and what the answer must be:

```json
{"m": "fc", "what": "-3 dB frequency", "unit": "Hz", "hand": 1593, "tol": 1}
```

`python scripts/run.py 00` runs it and prints PASS or FAIL. This is a **regression test**: change a resistor in the inverter, run one command, and see which of its 14 limits you broke.

| Command | What it does |
|---|---|
| `run.py list` | Shows every lesson |
| `run.py 15` | Simulates one lesson and checks it |
| `run.py 15 bug` | Checks that the planted bug is caught |
| `run.py test 2` | Everything in `2-power` |
| `run.py 15 figures` | Draws its pictures |

If LTspice is in an unusual place, set the environment variable `LTSPICE` to `LTspice.exe`.

## Two warnings

- **Run one LTspice at a time.** It already uses several processor cores. Two copies can slow each other down until neither gets anywhere. `lt.simulate` therefore waits its turn if another script in this repository is running one.
- **Batch runs hide warnings.** Read the log when a result surprises you.

## Other tools

[spicelib](https://pypi.org/project/spicelib/) and [PyLTSpice](https://pypi.org/project/PyLTSpice/) are larger packages that also edit netlists and schematics.
