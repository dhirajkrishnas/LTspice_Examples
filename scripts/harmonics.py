"""Measures harmonics in a simulated waveform by least squares, which copes with uneven time steps."""
import numpy as np


def fit(t, v, f, cycles=2, highest=40):
    """Fit the last few cycles. Returns rms of the fundamental, THD in % and the harmonic amplitudes."""
    keep = t >= t[-1] - cycles / f
    x = np.linspace(t[keep][0], t[-1], 100000)
    y = np.interp(x, t, v)
    parts = [np.ones_like(x)]
    for k in range(1, highest + 1):
        parts += [np.cos(2 * np.pi * k * f * x), np.sin(2 * np.pi * k * f * x)]
    c = np.linalg.lstsq(np.column_stack(parts), y, rcond=None)[0]
    a = np.hypot(c[1::2], c[2::2])
    return {"rms": a[0] / 2 ** 0.5, "thd": 100 * np.sqrt((a[1:] ** 2).sum()) / a[0], "harmonics": a}
