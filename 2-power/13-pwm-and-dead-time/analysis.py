"""Spectrum of the bridge output, by FFT of one full 50 Hz cycle."""
import numpy as np

import lt


def spectrum(path):
    d = lt.read_raw(path)[0]
    t = np.linspace(0, 20e-3, 400000, endpoint=False)          # 20 MHz sampling, 50 Hz bins
    a, b = (np.interp(t, d["time"], d[n]) for n in ("V(a)", "V(b)"))
    amp = lambda v: 2 * np.abs(np.fft.rfft(v)) / len(v)
    return np.arange(200001) * 50, amp(a), amp(a - b)


def band(f, s, centre):
    keep = abs(f - centre) < 5e3
    return np.sqrt((s[keep] ** 2).sum())


def measure(path):
    if path.stem != "unipolar":
        return {}
    f, leg, out = spectrum(path)
    return {"fundamental": out[1], "leg40": band(f, leg, 40e3), "out40": band(f, out, 40e3), "out80": band(f, out, 80e3)}


def figures(stage, img, plt):
    f, leg, out = spectrum(stage / "unipolar.asc")
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(7.6, 5.2))
    for ax, s, title in zip(axes, (leg, out), ("One leg: strong switching noise at 40 kHz",
                                              "Between the legs: 40 kHz cancels, and noise starts at 80 kHz")):
        near = s > 0.1
        ax.vlines(f[near] / 1e3, 0, s[near], color="#257de0", lw=1.4)
        ax.set(title=title, ylabel="Amplitude (V)", ylim=(0, 36), xlim=(-3, 180))
    axes[1].set_xlabel("Frequency (kHz)")
    fig.tight_layout()
    fig.savefig(img / "spectrum.png")
