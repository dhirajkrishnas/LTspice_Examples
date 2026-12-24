"""Turns the raw waveforms into the numbers in the specification table, and draws the figures."""
import numpy as np

import harmonics
import lt


def output(d):
    return d["time"], d["V(oa)"] - d["V(ob)"]


def ideal(t):
    return 24 * 2 ** 0.5 * np.sin(2 * np.pi * 50 * t)


def slow(t, v, n=6):
    """Average over n switching ripples (12.5 us each), so that only the real error is left."""
    x = np.arange(t[0], t[-1], 0.5e-6)
    k = 25 * n
    return x, np.convolve(np.interp(x, t, v), np.ones(k) / k, "same")


def measure(path):
    d = lt.read_raw(path)
    if path.stem == "inverter":
        full, idle = (harmonics.fit(*output(s), 50, cycles=1) for s in d)
        t, v = output(d[0])
        late = t > 20e-3
        return {"vrms": full["rms"], "thd": full["thd"], "thd_idle": idle["thd"],
                "regulation": 100 * (idle["rms"] - full["rms"]) / full["rms"], "ipk": abs(d[0]["I(L1)"][late]).max(),
                "ctl": abs(d[0]["V(ctl)"][late]).max()}
    if path.stem == "rectifier-load":
        r = harmonics.fit(*output(d[0]), 50, cycles=1)
        i = d[0]["I(R14)"][d[0]["time"] > 20e-3]
        return {"vrms": r["rms"], "thd": r["thd"], "ipk": abs(i).max()}
    if path.stem == "load-step":
        t, v = output(d[0])
        x, e = slow(t, v - ideal(t), 1)
        after = (x > 25e-3) & (x < 27e-3)
        off = x[after][abs(e[after]) > 0.05 * 24 * 2 ** 0.5]
        return {"recovery": off.max() - 25e-3 if len(off) else 0}
    if path.stem == "short-circuit":
        t, i, ok = d[0]["time"], d[0]["I(L1)"], d[0]["V(ok)"]
        t = t - t[0] + 20e-3 if t[0] < 1e-3 else t
        trip = t[(t > 25e-3) & (ok < 2.5)]
        return {"trip": trip[0] - 25e-3 if len(trip) else None, "ifault": abs(i).max(), "after": abs(i[t > 26e-3]).max()}
    return {}


def figures(stage, img, plt):
    t, v = output(lt.read_raw(stage / "load-step.asc")[0])
    i = lt.read_raw(stage / "load-step.asc")[0]["I(L1)"]
    fig, ax = plt.subplots(2, 1, sharex=True, figsize=(7.6, 5))
    ax[0].plot(t * 1e3, v)
    ax[0].plot(t * 1e3, ideal(t), color="#888888", lw=1, ls=(0, (4, 3)))
    ax[0].annotate("dashed: ideal sine", (0.99, 0.06), xycoords="axes fraction", ha="right", color="#666666", fontsize=9)
    ax[0].set(title="Full load switched on at the peak: the output is back within 0.06 ms", ylabel="Output (V)", xlim=(24.8, 25.6), ylim=(0, 45))
    ax[1].plot(t * 1e3, i)
    ax[1].set(ylabel="Inductor current (A)", xlabel="Time (ms)", ylim=(-5, 18))
    fig.tight_layout()
    fig.savefig(img / "load-step.png")

    d = lt.read_raw(stage / "short-circuit.asc")[0]
    t = d["time"] - d["time"][0] + 20e-3 if d["time"][0] < 1e-3 else d["time"]
    fig, ax = plt.subplots(2, 1, sharex=True, figsize=(7.6, 4.6))
    ax[0].plot((t - 25e-3) * 1e6, d["I(L1)"])
    ax[0].axhline(16, color="#888888", lw=1, ls=(0, (4, 3)))
    ax[0].annotate("trip level", (0.99, 16), xycoords=("axes fraction", "data"), ha="right", va="bottom", color="#666666", fontsize=9)
    ax[0].set(title="Output shorted at time zero: the latch turns the bridge off", ylabel="Inductor current (A)", ylim=(-2, 20), xlim=(-50, 150))
    ax[1].plot((t - 25e-3) * 1e6, d["V(ok)"])
    ax[1].set(ylabel="Enable (V)", xlabel="Time after the short (µs)")
    fig.tight_layout()
    fig.savefig(img / "short-circuit.png")

    pm = np.array(lt.read_measures(stage / "tolerance.asc")["pm"])
    fig, ax = plt.subplots(figsize=(7.6, 3))
    ax.hist(pm, bins=15, color="#257de0", edgecolor="white", linewidth=1.5)
    ax.set(title="Phase margin of 100 inverters built from real-tolerance parts", xlabel="Phase margin (°)", ylabel="Inverters")
    fig.tight_layout()
    fig.savefig(img / "tolerance.png")
