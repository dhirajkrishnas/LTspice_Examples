"""Draws the pictures in each lesson: the schematics, and the plots listed in lesson.json."""
import json
import re
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import draw
import lt

COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
plt.rcParams.update({
    "figure.dpi": 110, "savefig.facecolor": "white", "font.size": 10, "font.family": "sans-serif",
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#999999",
    "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666",
    "axes.grid": True, "grid.color": "#e8e8e8", "grid.linewidth": 0.8, "axes.axisbelow": True,
    "axes.titlesize": 11.5, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlecolor": "#191919",
    "lines.linewidth": 1.8, "legend.frameon": False, "legend.fontsize": 9,
    "axes.prop_cycle": plt.cycler(color=COLOURS)})
TRACE = re.compile(r"(?:[VI][A-Za-z]*|[SYZ]\d\d)\([^()]*\)")


def value(expr, d):
    """Evaluate 'V(a)-V(b)' style expressions on one step of data."""
    low = {k.lower(): v for k, v in d.items()}
    names = {}

    def sub(m):
        names[f"_{len(names)}"] = low[m.group(0).lower()]
        return f"_{len(names)-1}"
    return eval(TRACE.sub(sub, expr), {"np": np, "abs": np.abs, "pi": np.pi}, names)


def curves(p, steps):
    """Yield (x, step index, step label, data) for a plot."""
    chosen = p.get("pick", range(len(steps)))
    for n, i in enumerate(chosen):
        d = steps[i]
        yield next(iter(d.values())), n, (p.get("steps") or [""] * len(steps))[n], d


def plot(p, stage, out):
    steps = lt.read_raw(stage / p["file"])
    panels, kind = p["panels"], p.get("kind", "tran")
    fig, axes = plt.subplots(len(panels), 1, sharex=True, squeeze=False,
                             figsize=(p.get("width", 7.6), p.get("height", 1.0 + 2.3 * len(panels))))
    for ax, pan in zip(axes[:, 0], panels):
        k = 0
        for x, n, label, d in curves(p, steps):
            for expr, name in pan["y"]:
                y = value(expr, d)
                if kind == "ac":
                    y = np.unwrap(np.angle(y)) * 180 / np.pi if pan.get("phase") else 20 * np.log10(np.abs(y) + 1e-30)
                    if pan.get("phase"):
                        y = y + 360 * round((pan.get("near", 0) - y[0]) / 360)
                y = np.real(y) * pan.get("scale", 1)
                many = p.get("cloud")
                text = " · ".join(t for t in (name if len(pan["y"]) > 1 or not label else "", label) if t)
                ax.plot(x * p.get("xscale", 1), y, label=text or None,
                        **({"color": COLOURS[0], "alpha": .18, "lw": .8} if many else {"color": COLOURS[k % 8]}))
                k += 1
        if (kind in ("ac", "noise") or p.get("logx")) and not p.get("linear"):
            ax.set_xscale("log")
        if kind == "noise" or pan.get("log"):
            ax.set_yscale("log")
        for y0, text in pan.get("lines", []):
            ax.axhline(y0, color="#888888", lw=1, ls=(0, (4, 3)))
            left = pan.get("lines_at") == "left"
            ax.annotate(text, (.01 if left else 1, y0), xycoords=("axes fraction", "data"), ha="left" if left else "right", va="bottom", color="#666666", fontsize=8.5)
        if "ylim" in pan:
            ax.set_ylim(*pan["ylim"])
        ax.set_ylabel(pan["label"])
        if pan.get("title"):
            ax.set_title(pan["title"])
        if k > 1 and not p.get("cloud"):
            ax.legend(loc=pan.get("legend", "best"), ncol=pan.get("cols", 1))
    if "x" in p:
        axes[-1, 0].set_xlim(*p["x"])
    axes[-1, 0].set_xlabel(p["xlabel"])
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def stale(stage, name, sims):
    """True if there is no result yet, or if the schematic (or a file it uses) changed after the last run."""
    raw = (stage / name).with_suffix(".raw")
    used = [f for f in stage.iterdir() if f.name == name or f.suffix in (".asc", ".asy", ".lib", ".sub", ".txt")
            and f.name not in sims and not f.name.startswith("bug")]
    return not raw.exists() or raw.stat().st_mtime < max(f.stat().st_mtime for f in used)


def make(lesson):
    from run import analysis, load
    info, stage = load(lesson), lt.stage(lesson)
    img = lesson / "img"
    img.mkdir(exist_ok=True)
    for f in sorted(lesson.glob("*.asc")):
        if not f.name.startswith("bug"):
            draw.draw(f, img / f"{f.stem}.svg")
    mod, plots = analysis(lesson), info.get("plots", [])
    extra = mod and hasattr(mod, "figures")                  # these pictures can need any of the results
    for name in dict.fromkeys([p["file"] for p in plots] + (list(info["sims"]) if extra else [])):
        if stale(stage, name, info["sims"]):
            lt.simulate(stage / name)
    for p in plots:
        plot(p, stage, img / p["out"])
    if extra:
        mod.figures(stage, img, plt)
    print("drew", lesson.name)
