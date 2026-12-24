# Maintaining this repository

Learners do not need this page.

## Check everything

```text
python scripts/lint.py             links, schematics, lesson.json, part names, answers. Takes seconds, no LTspice
python scripts/run.py test         every simulation and every planted bug
python scripts/run.py results      the same, and rewrites the results tables
python scripts/run.py figures      redraws every picture. Simulates only what changed since the last run
```

All except `lint` also take lesson numbers or folder names: `run.py results 15 inverter`.

GitHub runs only `lint`, because LTspice is not available there. A green badge means that the files are consistent, **not** that the simulations pass. Run `test` before every push that changes a circuit.

## How a lesson is made

| File | Contents |
|---|---|
| `README.md` | The text. The part between `<!-- results -->` marks is written by `run.py results` |
| `*.asc` | The schematics |
| `bug.asc` | The same circuit with one mistake |
| `lesson.json` | What to simulate, the limits, and the plots |
| `analysis.py` | Optional: `measure(path)` returns extra results, `figures(stage, img, plt)` draws extra pictures |
| `img/` | Written by `run.py figures`. Do not edit |

In `lesson.json`, each check has these keys:

| Key | Meaning |
|---|---|
| `m` | Name of the measurement: a `.meas` name, or a result of `analysis.py` |
| `what`, `unit` | Text and unit in the table |
| `hand` | The value worked out by hand, in basic units (`0.0001`, not 100 µs) |
| `from` | Where `hand` comes from if it is **not** a hand calculation, for example `"averaged model"`. The table shows it in brackets |
| `tol` | Largest difference from `hand`, in percent |
| `min`, `max` | Limits, with or without `hand` |
| `step` | With `.step`: which step, counted from 0, or `max`, `min`, `mean` or `spread` over all of them. The first step if left out |
| `scale` | Factor for the measured value, for example `100` for percent |

Every check needs at least one limit: `tol`, `min` or `max`. The `bug` entry names the file, the good schematic whose checks it must fail (`same_as`), and the checks that catch it (`caught_by`).

## Rules

1. Work out the answer by hand first. A limit that is copied from the simulation proves nothing.
2. The planted bug must fail one of the lesson's own checks. `run.py` verifies this.
3. Use only parts that come with LTspice, or models whose licence allows sharing, with the licence next to them.
4. Say *simulated* until something has been measured.
5. Write short sentences in plain words. Explain a term where it first appears.
6. Put answers under every "Try it" list. Use backticks for a part name only if the part is in a schematic of that folder: `lint` checks both.
7. If a tolerance is wider than 20%, say on the page why.

## Traps in LTspice

- A straight wire between two pins of the same part disappears. Lead it around the part.
- A net with two names keeps only one of them, and the other cannot be measured.
- Runs that need an accurate answer need a largest time step in `.tran`, and `.options plotwinsize=0`.

## The SKY130 models

`python scripts/make_sky130.py` builds them from the original files. `python scripts/check_ngspice.py <path to ngspice>` compares LTspice with ngspice.
