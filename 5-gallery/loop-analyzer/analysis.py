"""Reads the result that the analyzer writes into the log."""
import re

import lt


def measure(path):
    log = lt.decode(path.with_suffix(".log").read_bytes())
    m = re.search(r"F\(0dB\) = ([\d.]+) ([kM]?)Hz, Phase Margin = ([-\d.]+)", log)
    return {"fc": float(m[1]) * {"": 1, "k": 1e3, "M": 1e6}[m[2]], "pm": float(m[3])}
