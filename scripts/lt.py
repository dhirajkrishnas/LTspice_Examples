"""Small LTspice helpers: find it, run it, read its results. Standard library only,
except read_raw, which needs numpy."""
import os
import re
import shutil
import sqlite3
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"


def find_ltspice():
    """LTSPICE environment variable first, then the usual install folders."""
    places = [os.environ.get("LTSPICE", "")]
    for base in (os.environ.get("ProgramFiles", ""), os.environ.get("LOCALAPPDATA", "")):
        places += [f"{base}/ADI/LTspice/LTspice.exe", f"{base}/Programs/ADI/LTspice/LTspice.exe"]
    for p in places:
        if p and Path(p).is_file():
            return p
    raise SystemExit("LTspice not found. Install it (docs/setup.md) or set LTSPICE to LTspice.exe")


def decode(raw):
    """LTspice writes UTF-16 or an 8-bit encoding, depending on the file."""
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16")
    if raw[1:2] == b"\0":
        return raw.decode("utf-16-le")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace")


def stage(lesson):
    """Copy a lesson (and models/) into build/ so runs never dirty the repository."""
    dst = BUILD / lesson.relative_to(ROOT)
    dst.mkdir(parents=True, exist_ok=True)
    for f in lesson.iterdir():
        if f.suffix in (".asc", ".asy", ".lib", ".sub", ".cir", ".txt"):
            shutil.copy2(f, dst / f.name)
    models = BUILD / "models"
    models.mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "models").rglob("*"):
        t = models / f.relative_to(ROOT / "models")
        if f.is_file() and (not t.exists() or t.stat().st_mtime < f.stat().st_mtime):
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, t)
    return dst


@contextmanager
def one_at_a_time():
    """Wait for our turn. Two LTspice runs side by side can fight over the processor until neither makes progress."""
    import msvcrt
    BUILD.mkdir(exist_ok=True)
    with open(BUILD / "ltspice.lock", "a+b") as f:
        while True:
            try:
                f.seek(0)
                msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError:
                time.sleep(0.1)
        try:
            yield
        finally:
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)


def simulate(path, timeout=600):
    """Run one schematic or netlist in batch mode. Raises with the log on failure."""
    path = Path(path)
    for ext in (".log", ".raw", ".db"):
        path.with_suffix(ext).unlink(missing_ok=True)
    # Slightly raised priority: LTspice's solver threads wait for each other, and stall if other programs keep interrupting them.
    with one_at_a_time():
        p = subprocess.run([find_ltspice(), "-b", str(path)], timeout=timeout,
                           creationflags=getattr(subprocess, "ABOVE_NORMAL_PRIORITY_CLASS", 0))
    log = path.with_suffix(".log")
    text = decode(log.read_bytes()) if log.exists() else "(no log file)"
    if p.returncode or not path.with_suffix(".raw").exists():
        raise RuntimeError(f"{path.name} did not simulate:\n{text[-2500:]}")
    return text


def read_measures(path):
    """{name: [value per step]}. A failed measurement gives None.

    A plain WHEN returns its x value. Complex results return their magnitude."""
    db = Path(path).with_suffix(".db")
    if not db.exists():
        return {}
    con = sqlite3.connect(db)
    out = {}
    names = con.execute("select ID, Name, Type, Complex, Expression from Measurements").fetchall()
    for i, name, kind, cplx, expr in names:
        vals = []
        for re_, im, at, ok in con.execute(
                'select Re, Im, "AT", Success from Results where ID=? order by Step', (i,)):
            if not ok:
                vals.append(None)
            elif kind == 3:
                vals.append(at)
            elif cplx and im:
                vals.append((re_ ** 2 + im ** 2) ** 0.5)
            else:
                vals.append(re_)
        out[name] = vals
    con.close()
    return out


def read_steps(path):
    """[{param: value}] for a .step run."""
    con = sqlite3.connect(Path(path).with_suffix(".db"))
    out = {}
    for step, name, val in con.execute(
            "select s.Step, p.Name, s.Value from Steps s join Parameters p on p.Key=s.Key"):
        out.setdefault(step, {})[name] = val
    con.close()
    return [out[k] for k in sorted(out)]


def read_raw(path):
    """List of steps; each step is {trace name: numpy array}. The first key is the x axis."""
    import numpy as np
    b = Path(path).with_suffix(".raw").read_bytes()
    enc = "utf-16-le" if b[1:2] == b"\0" else "latin-1"
    tag = "Binary:\n".encode(enc)
    i = b.find(tag)
    head, data = b[:i].decode(enc), b[i + len(tag):]
    get = lambda k: re.search(rf"^{k}:\s*(.*)$", head, re.M).group(1).strip()
    n, m, flags = int(get("No. Variables")), int(get("No. Points")), get("Flags")
    lines = head.splitlines()
    j = next(k for k, l in enumerate(lines) if l.startswith("Variables"))
    names = [l.split("\t")[2] for l in lines[j + 1:j + 1 + n]]
    if "complex" in flags:
        a = np.frombuffer(data, "<c16", m * n).reshape(m, n)
        d = {k: a[:, c] for c, k in enumerate(names)}
        d[names[0]] = a[:, 0].real
    elif "double" in flags:
        a = np.frombuffer(data, "<f8", m * n).reshape(m, n)
        d = {k: a[:, c] for c, k in enumerate(names)}
    else:
        a = np.frombuffer(data, np.dtype([("x", "<f8"), ("y", "<f4", (n - 1,))]), m)
        d = {names[0]: a["x"].copy()}
        d.update({k: a["y"][:, c].astype(float) for c, k in enumerate(names[1:])})
    if names[0] == "time":
        d["time"] = np.abs(d["time"])
    if "stepped" not in flags:
        return [d]
    x = d[names[0]]
    back = np.diff(x) < 0
    if x[0] > x[min(1, m - 1)]:            # downward sweep
        back = np.diff(x) > 0
    cut = [0, *(np.nonzero(back)[0] + 1), m]
    return [{k: v[p:q] for k, v in d.items()} for p, q in zip(cut, cut[1:])]
