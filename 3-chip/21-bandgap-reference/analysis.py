"""Spread of the reference over 40 chips."""
import numpy as np

import lt


def measure(path):
    if path.stem != "mismatch":
        return {}
    v = np.array(lt.read_measures(path)["v"])
    return {"spread": 100 * v.std() / v.mean()}


def figures(stage, img, plt):
    v = np.array(lt.read_measures(stage / "mismatch.asc")["v"])
    fig, ax = plt.subplots(figsize=(7.6, 3))
    ax.hist(v, bins=12, color="#257de0", edgecolor="white", linewidth=1.5)
    ax.set(title="40 chips, before trimming", xlabel="Reference voltage (V)", ylabel="Chips")
    fig.tight_layout()
    fig.savefig(img / "mismatch.png")
