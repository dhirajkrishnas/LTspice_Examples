"""Input offset of 40 copies of the op-amp."""
import numpy as np

import lt


def offsets(path):
    return np.array(lt.read_measures(path)["vos"])


def measure(path):
    return {"spread": offsets(path).std()} if path.stem == "mismatch" else {}


def figures(stage, img, plt):
    fig, ax = plt.subplots(figsize=(7.6, 3))
    ax.hist(1e3 * offsets(stage / "mismatch.asc"), bins=12, color="#257de0", edgecolor="white", linewidth=1.5)
    ax.set(title="Input offset of 40 chips", xlabel="Offset (mV)", ylabel="Chips")
    fig.tight_layout()
    fig.savefig(img / "offset.png")
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(8.6, 3.5))
    for ax, name, title in ((axes[0], "before.asc", "Op-amp of lesson 20"), (axes[1], "corners.asc", "After the fix")):
        for step, d in zip(lt.read_steps(stage / name), lt.read_raw(stage / name)):
            low = step["vdd"] < 1.8
            ax.semilogx(d["frequency"].real, 20 * np.log10(abs(d["V(out)"])), color="#f47230" if low else "#257de0", alpha=.6, lw=1)
        ax.axhline(0, color="#888888", lw=1, ls=(0, (4, 3)))
        ax.set(title=title, xlabel="Frequency (Hz)", xlim=(1, 1e8), ylim=(-30, 90))
    axes[0].set_ylabel("Gain (dB)")
    axes[1].plot([], [], color="#f47230", label="1.62 V supply")
    axes[1].plot([], [], color="#257de0", label="1.98 V supply")
    axes[1].legend(loc="lower left")
    fig.tight_layout()
    fig.savefig(img / "corners.png")
