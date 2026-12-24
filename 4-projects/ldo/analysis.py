"""Spread over 40 chips, plus the pictures that combine several simulations."""
import numpy as np

import lt


def measure(path):
    if path.stem != "accuracy-mismatch":
        return {}
    v = np.array(lt.read_measures(path)["v"])
    return {"spread": 100 * v.std() / v.mean()}


def figures(stage, img, plt):
    fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.3))
    corners = np.array(lt.read_measures(stage / "accuracy-corners.asc")["v"])
    chips = np.array(lt.read_measures(stage / "accuracy-mismatch.asc")["v"])
    bins = np.linspace(min(chips.min(), corners.min()) - .005, max(chips.max(), corners.max()) + .005, 16)
    ax[0].hist(corners, bins=bins, color="#257de0", edgecolor="white", linewidth=1.5)
    ax[0].set(title="20 corner cases", xlabel="Output (V)", ylabel="Cases")
    ax[1].hist(chips, bins=bins, color="#f47230", edgecolor="white", linewidth=1.5)
    ax[1].set(title="40 chips with mismatch", xlabel="Output (V)", ylabel="Chips")
    fig.tight_layout()
    fig.savefig(img / "accuracy.png")
    plt.close(fig)

    fig, ax = plt.subplots(2, 1, sharex=True, figsize=(7.6, 5.2))
    for step, d in zip(lt.read_steps(stage / "stability.asc"), lt.read_raw(stage / "stability.asc")):
        if step["cload"] < 1e-11:
            continue
        loop = d["V(fb)"] / d["V(fbx)"]
        name = "no load" if step["iload"] < 1e-5 else f"{step['iload'] * 1e3:g} mA"
        ax[0].semilogx(d["frequency"].real, 20 * np.log10(abs(loop)), label=name)
        margin = np.degrees(np.unwrap(np.angle(loop)))
        margin += 360 * round((180 - margin[0]) / 360)
        ax[1].semilogx(d["frequency"].real, margin, label=name)
    ax[0].axhline(0, color="#888888", lw=1, ls=(0, (4, 3)))
    ax[0].set(ylabel="Loop gain (dB)", ylim=(-40, 80), title="Loop gain with 20 pF at the output")
    ax[1].set(ylabel="Margin from oscillation (°)", ylim=(0, 200), xlabel="Frequency (Hz)")
    ax[0].legend()
    fig.tight_layout()
    fig.savefig(img / "loop-gain.png")
