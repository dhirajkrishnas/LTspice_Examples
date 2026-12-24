# Setting up

You need LTspice and this repository. Python is optional.

## 1. Install LTspice

Download it from [Analog Devices](https://www.analog.com/ltspice). It is free and has no size limits.

| System | How |
|---|---|
| Windows 10 or 11 | The installer, or `winget install AnalogDevices.LTspice` |
| macOS | There is a version for the Mac. This course was not tested on it |
| Linux | Analog Devices has no Linux version. LTspice runs under [Wine](https://www.winehq.org). Not tested here either |

This course was made with **LTspice 26.2.1**. The gallery needs a recent version. Lessons may show small differences in others.

## 2. Get this repository

```text
git clone https://github.com/dhirajkrishnas/LTspice_Examples.git
cd LTspice_Examples
```

Or use **Code** → **Download ZIP** on GitHub, and unpack it.

## 3. Check that it works

1. Open `1-core/00-first-circuit/rc-step.asc` in LTspice.
2. Press **Alt+R** to run.
3. Click the wire named `out`. A curve appears that rises to almost 1 V.

You are ready for [lesson 00](../1-core/00-first-circuit). To see what the buttons do, keep the [LTspice guide](using-ltspice.md) open.

## The folders

| Folder | Contents |
|---|---|
| `1-core` | Lessons 00 to 09, for everyone |
| `2-power`, `3-chip` | The two paths |
| `4-projects` | One large design per path |
| `5-gallery` | Short examples |
| `models` | Transistor models for the chip path |
| `scripts` | Python that runs and checks everything. Learners do not need it |

Inside a lesson, `README.md` is the text, every `.asc` file is a schematic you can open, and `bug.asc` is the one with a mistake.

LTspice writes result files next to the schematic (`.raw`, `.log`, `.net`, `.db`). Git ignores them, and you can delete them at any time.

## When something goes wrong

| Problem | Likely reason |
|---|---|
| *Could not open library file* or *Unknown subcircuit* in the chip path | The schematic was moved. It looks for the models in `../../models` |
| A symbol is missing | The same: some parts have their symbol next to the schematic |
| The simulation never ends | Press **Alt+S**. Some project files need minutes, which their page says |
| The result differs from the page | Compare your LTspice version (**Help** → **About LTspice**). If the difference is large, please open an issue |
| *Time step too small* | See the end of [lesson 06](../1-core/06-when-the-simulator-lies) |

## Optional: Python

The scripts repeat every check. They need Windows and Python 3.10 or later. Some checks need `numpy`, and the pictures need `matplotlib`. Run these in the folder of the repository:

```text
pip install numpy matplotlib
python scripts/run.py list
python scripts/run.py 00
```

More in [LTspice from Python](python.md).
