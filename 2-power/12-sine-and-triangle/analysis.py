"""Distortion of the settled sine wave."""
import harmonics
import lt


def measure(path):
    if path.stem == "triangle":
        return {}
    d = lt.read_raw(path)[0]
    return {"thd": harmonics.fit(d["time"], d["V(sine)"], 50, cycles=20)["thd"]}
