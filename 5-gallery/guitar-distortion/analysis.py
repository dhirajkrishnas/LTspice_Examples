"""Reads the harmonics that .four writes into the log."""
import re

import lt


def measure(path):
    log = lt.decode(path.with_suffix(".log").read_bytes())
    blocks = log.split("Fourier components of ")[1:]
    h6 = {b.split()[0].lower(): 100 * float(re.search(r"^ *6\s+\S+\s+\S+\s+(\S+)", b, re.M)[1]) for b in blocks}
    return {"h6": h6["v(out)"], "h6dry": h6["v(amp)"]}
