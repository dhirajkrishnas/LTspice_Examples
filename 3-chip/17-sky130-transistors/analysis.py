"""Turns the gate sweep into sizing charts: gm/Id against current per micrometre of width."""
import numpy as np

import lt

W = 5
LENGTHS = ("0.15", "0.5", "1", "2")


def charts(path):
    """{(type, length): (current per um, gm/Id)}"""
    out = {}
    for length, d in zip(LENGTHS, lt.read_raw(path)):
        for kind, trace in (("n", "I(V2)"), ("p", "I(V3)")):
            i = np.abs(d[trace])
            ratio = np.gradient(np.log(i), d["V(gn)"])
            keep = slice(np.argmax(i / W > 1e-8), None)
            out[kind, length] = i[keep] / W, ratio[keep]
    return out


def measure(path):
    if path.stem != "gmid":
        return {}
    c = charts(path)
    out = {}
    for kind in "np":
        density, ratio = c[kind, "0.5"]
        out[f"density_{kind}"] = np.exp(np.interp(-15, -ratio, np.log(density)))
    return out


def figures(stage, img, plt):
    c = charts(stage / "gmid.asc")
    fig, ax = plt.subplots(1, 2, sharey=True, figsize=(8.6, 3.7))
    for a, kind, name in zip(ax, "np", ("NMOS", "PMOS")):
        for length in LENGTHS:
            density, ratio = c[kind, length]
            a.semilogx(density * 1e6, ratio, label=f"L = {length} µm")
        a.axhline(15, color="#888888", lw=1, ls=(0, (4, 3)))
        a.set(title=name, xlabel="Current per µm of width (µA)")
    ax[0].set_ylabel("gm/Id (1/V)")
    ax[1].legend()
    fig.tight_layout()
    fig.savefig(img / "gm-id.png")
