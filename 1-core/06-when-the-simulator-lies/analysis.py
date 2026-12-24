"""Reads the distortion that .four writes to the log."""
import re

from lt import decode


def measure(path):
    log = decode(path.with_suffix(".log").read_bytes())
    m = re.search(r"Total Harmonic Distortion:\s*([\d.eE+-]+)%", log)
    return {"thd": float(m.group(1))} if m else {}
