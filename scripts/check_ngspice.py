"""Checks the converted SKY130 models against ngspice with SkyWater's original files.

    python scripts/check_ngspice.py [path to ngspice_con]

Four circuits from the chip path are rebuilt as ngspice netlists on the original,
unconverted model files. Results should match the LTspice values printed beside them.
"""
import re
import shutil
import subprocess
import sys

from lt import BUILD
from make_sky130 import fetch

WORK = BUILD / "ngspice"
FULL = {"n": "nfet_01v8", "p": "pfet_01v8", "n5": "nfet_g5v0d10v5", "p5": "pfet_g5v0d10v5"}
AC = """ac dec 50 1 1G
meas ac gain find vdb(out) at=100
meas ac gbw when vdb(out)=0
"""


def fet(name, kind, w, l, nodes, m=1):
    area, edge = 0.29 * w, 2 * (w + 0.29)
    return (f"X{name} {nodes} sky130_fd_pr__{FULL[kind]} w={w} l={l} ad={area} as={area} pd={edge} ps={edge} "
            f"nrd=0 nrs=0 sa=0 sb=0 sd=0 nf=1 mult=1 m={m}\n")


def poly(name, a, b, l):
    return f"R{name} {a} {b} {2000 * (l - .0592) / 1.944 + 2 * 188.2 / 3.354}\n"


def sources():
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "lod.spice").write_text(fetch("models/parameters/lod.spice"))
    for d in FULL.values():
        parts = [fetch(f"cells/{d}/sky130_fd_pr__{d}__{x}.spice") for x in ("tt.corner", "mismatch.corner", "tt.pm3")]
        text = "\n".join(x for p in parts for x in p.splitlines() if not x.lower().startswith(".include"))
        (WORK / f"{d}.spice").write_text(text)


def run(ngspice, name, kinds, body, commands):
    head = f"* {name}\n.option scale=1e-6\n.include lod.spice\n" + "".join(f".include {FULL[k]}.spice\n" for k in kinds)
    (WORK / f"{name}.sp").write_text(f"{head}{body}.control\n{commands}quit\n.endc\n.end\n")
    r = subprocess.run([ngspice, "-b", f"{name}.sp"], cwd=WORK, capture_output=True, text=True, timeout=120)
    return {k: float(v) for k, v in re.findall(r"^(\w+)\s+=\s+([-+.\deE]+)", r.stdout, re.M)}


def circuits():
    supply = "V1 vdd 0 1.8\nI1 vdd b 10u\nV2 inp 0 dc 1.1 ac 1\n"
    loop = "L1 out inn 1G\nC2 inn 0 1\n"
    tail = fet(6, "n", 2, 1, "b b 0 0") + fet(5, "n", 4, 1, "t b 0 0")
    ota = (tail + fet(1, "n", 4, .5, "a inp t 0") + fet(2, "n", 4, .5, "out inn t 0")
           + fet(3, "p", 8, 1, "a a vdd vdd") + fet(4, "p", 8, 1, "out a vdd vdd") + supply + loop + "C1 out 0 2p\n")
    amp = (tail + fet(1, "n", 4, .5, "a inn t 0") + fet(2, "n", 4, .5, "g inp t 0")
           + fet(3, "p", 8, 1, "a a vdd vdd") + fet(4, "p", 8, 1, "g a vdd vdd")
           + fet(7, "p", 8, 1, "out g vdd vdd", 10) + fet(8, "n", 4, 1, "out b 0 0", 5)
           + poly(9, "g", "z", 1.4) + "C10 z out 2.407p\nC1 out 0 5p\n" + supply)
    pnp = re.search(r"\.model pnp34.*?(?=\n\.ends)", (BUILD.parent / "models/sky130/parts.lib").read_text(), re.S).group(0)
    pnp = re.sub(r"corners\(([^,]+),[^)]*\)", r"\1", pnp)
    q = "".join(f"Q{n} 0 0 {e} 0 pnp34 {k}\n" for n, e, k in ((14, "va", 1), (15, "e2", 8), (16, "e3", 1)))
    gap = "".join(fet(*x) for x in (
        (9, "p5", 10, 8, "t bp vdd vdd"), (7, "p5", 40, 5, "x va t t"), (8, "p5", 40, 5, "y vb t t"),
        (5, "n5", 4, 8, "x x 0 0"), (6, "n5", 4, 8, "y x 0 0"), (13, "n5", 4, 8, "bp y 0 0", 2), (4, "p5", 10, 8, "bp bp vdd vdd"),
        (1, "p5", 10, 8, "va bp vdd vdd"), (2, "p5", 10, 8, "vb bp vdd vdd"), (3, "p5", 10, 8, "vref bp vdd vdd")))
    gap += (q + poly(17, "vb", "e2", 10.45) + poly(18, "vref", "e3", 95) + pnp + "\nV1 vdd 0 3.3\n"
            ".nodeset v(bp)=1.8 v(va)=.72 v(vb)=.72 v(vref)=1.2 v(x)=1.1 v(y)=1.1\n")
    noise = "noise v(out) V2 dec 20 10 100Meg\nsetplot noise1\nlet en=inoise_spectrum[40]\nprint en\n"
    return [
        ("transistors", "np", fet(1, "n", 5, .5, "d1 g1 0 0") + fet(2, "p", 5, .5, "d2 g2 0 0")
         + "Vd1 d1 0 1.8\nVg1 g1 0 0.9\nVd2 d2 0 -1.8\nVg2 g2 0 -1.1\n", "op\nlet idn=-i(vd1)\nlet idp=i(vd2)\nprint idn idp\n",
         {"idn": 106.8e-6, "idp": 8.426e-6}),
        ("lesson-19", "np", ota, AC, {"gain": 39.66, "gbw": 11.90e6}),
        ("lesson-20", "np", amp + loop, AC, {"gain": 73.80, "gbw": 9.269e6}),
        ("lesson-20-noise", "np", amp.replace("a inn t", "a out t"), noise, {"en": 840.3e-9}),
        ("lesson-21", ("n5", "p5"), gap, "op\nlet vref=v(vref)\nprint vref\n", {"vref": 1.2136}),
    ]


if __name__ == "__main__":
    ngspice = sys.argv[1] if len(sys.argv) > 1 else shutil.which("ngspice_con") or shutil.which("ngspice")
    if not ngspice:
        raise SystemExit("ngspice not found. Give its path: python scripts/check_ngspice.py C:/Spice64/bin/ngspice_con.exe")
    sources()
    good = True
    for name, kinds, body, commands, expected in circuits():
        got = run(ngspice, name, kinds, body, commands)
        for k, want in expected.items():
            ok = k in got and abs(got[k] / want - 1) < 0.005
            good &= ok
            print(f"  {'PASS' if ok else 'FAIL'}  {name:<16} {k:<5} LTspice {want:<10.4g} ngspice {got.get(k, float('nan')):.4g}")
    raise SystemExit(0 if good else 1)
