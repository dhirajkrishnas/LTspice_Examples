"""Measures the loop gain of the switching circuit, one injected frequency at a time, and draws it over the averaged model."""
import numpy as np

import lt


def phasor(t, v, f):
    """Amplitude and phase of one frequency, fitted over a whole number of its cycles."""
    keep = t >= t[-1] - int((t[-1] - t[0]) * f) / f
    x = np.linspace(t[keep][0], t[-1], 60000)
    m = np.column_stack([np.ones_like(x), np.cos(2 * np.pi * f * x), np.sin(2 * np.pi * f * x)])
    c = np.linalg.lstsq(m, np.interp(x, t, v), rcond=None)[0]
    return c[1] - 1j * c[2]


def measured(path):
    f = np.array([2e3, 4e3, 6.3e3, 10e3])
    return f, np.array([phasor(d["time"], d["V(vfb)"], x) / phasor(d["time"], d["V(vfbx)"], x) for x, d in zip(f, lt.read_raw(path))])


def measure(path):
    if path.stem == "switching":
        import harmonics
        d = lt.read_raw(path)[0]
        r = harmonics.fit(d["time"], d["V(oa)"] - d["V(ob)"], 50, cycles=1)
        return {"vrms": r["rms"], "thd": r["thd"]}
    if path.stem != "switching-loop":
        return {}
    f, g = measured(path)
    lf, mag, ph = np.log(f), np.log(abs(g)), np.degrees(np.unwrap(np.angle(g)))
    fc = np.exp(np.interp(0, -mag, lf))
    return {"fc": fc, "pm": np.interp(np.log(fc), lf, ph)}


def figures(stage, img, plt):
    d = lt.read_raw(stage / "voltage-loop.asc")[0]
    f, g = d["frequency"].real, d["V(vfb)"] / d["V(vfbx)"]
    x, m = measured(stage / "switching-loop.asc")
    fig, ax = plt.subplots(2, 1, sharex=True, figsize=(7.6, 5.4))
    ax[0].semilogx(f, 20 * np.log10(abs(g)), label="averaged model (.ac)")
    ax[0].semilogx(x, 20 * np.log10(abs(m)), "o", ms=8, label="switching circuit (.tran)")
    ax[1].semilogx(f, np.degrees(np.angle(g)))
    ax[1].semilogx(x, np.degrees(np.angle(m)), "o", ms=8)
    ax[0].axhline(0, color="#888888", lw=1, ls=(0, (4, 3)))
    ax[0].set(title="The averaged model predicts the switching circuit", ylabel="Loop gain (dB)", xlim=(100, 30e3), ylim=(-15, 45))
    ax[1].set(ylabel="Phase margin (°)", xlabel="Frequency (Hz)", ylim=(0, 180))
    ax[0].legend()
    fig.tight_layout()
    fig.savefig(img / "loop-gain.png")
