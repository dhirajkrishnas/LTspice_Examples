"""Reads the .tf results: one point per temperature."""
import lt


def curves(path):
    d = {k.lower(): v for k, v in lt.read_raw(path)[0].items()}
    return d["temperature"], 3.3 * d["transfer_function"], d["output_impedance_at_v(out)"]


def measure(path):
    t, v, r = curves(path)
    at = lambda y, x: float(y[list(t.round()).index(x)])
    return {"v25": at(v, 25), "v0": at(v, 0), "r25": at(r, 25), "r0": at(r, 0)}


def figures(stage, img, plt):
    t, v, r = curves(stage / "temperature-sensor.asc")
    fig, ax = plt.subplots(2, 1, sharex=True, figsize=(7.6, 5.2))
    ax[0].plot(t, v)
    ax[0].set(ylabel="Output (V)", title="Warmer means lower")
    ax[1].plot(t, r / 1e3)
    ax[1].set(ylabel="Output resistance (kΩ)", xlabel="Temperature (°C)")
    fig.tight_layout()
    fig.savefig(img / "temperature.png")
    plt.close(fig)
