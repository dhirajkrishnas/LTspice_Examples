"""Statistics of the 500 random circuits, and their histogram."""
import numpy as np

import lt


def corner(path):
    return np.array(lt.read_measures(path)["fc"])


def measure(path):
    if path.stem != "tolerance":
        return {}
    fc = corner(path)
    return {"spread": 100 * fc.std() / fc.mean(), "worst": 100 * abs(fc / 1591.5 - 1).max()}


def figures(stage, img, plt):
    fc = corner(stage / "tolerance.asc")
    fig, ax = plt.subplots(figsize=(7.6, 3.2))
    ax.hist(fc, bins=25, color="#257de0", edgecolor="white", linewidth=1.5)
    for x in (1591.5 * 0.943, 1591.5 * 1.063):
        ax.axvline(x, color="#666666", lw=1, ls=(0, (4, 3)))
    ax.annotate("worst case", (1591.5 * 0.943, .97), xycoords=("data", "axes fraction"), xytext=(4, 0), textcoords="offset points", va="top", color="#666666", fontsize=9)
    ax.annotate("worst case", (1591.5 * 1.063, .97), xycoords=("data", "axes fraction"), xytext=(-4, 0), textcoords="offset points", ha="right", va="top", color="#666666", fontsize=9)
    ax.set(title="Corner frequency of 500 circuits built from 1% and 5% parts", xlabel="Corner frequency (Hz)", ylabel="Circuits")
    fig.tight_layout()
    fig.savefig(img / "histogram.png")
