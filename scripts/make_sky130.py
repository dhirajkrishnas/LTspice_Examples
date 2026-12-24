"""Builds models/sky130/*.lib, the SKY130 chip models in a form LTspice can read.

    python scripts/make_sky130.py

You only need this to rebuild the models from their source. It downloads the original
files (Apache-2.0) and makes these changes:

1. Sizes. The originals expect widths and lengths scaled to micrometres by the
   simulator. LTspice has no such setting, so the scaling is written into the device line.
2. Corners. The five process corners are separate files that differ in about 15% of
   their numbers. Here they are one file, and the parameter "corner" picks one:
   1 typical, 2 slow, 3 fast, 4 fast NMOS + slow PMOS, 5 slow NMOS + fast PMOS.
   (SKY130 calls the last two "sf" and "fs", the other way round from most processes.)
3. Mismatch. The parameter "mismatch" (0 or 1) gives every transistor its own random error.
   The originals give every transistor its own copy of all the size bins, which makes
   LTspice take seconds per transistor to load. Here the bins are shared, and each
   transistor gets one random threshold shift. MATCHING holds its size, fitted so that the
   spread in drain current is the same as with the original equations.
4. Junctions. Drain and source areas default to a normal layout instead of zero.
"""
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/google/skywater-pdk-libs-sky130_fd_pr/main/"
OUT = Path(__file__).resolve().parents[1] / "models" / "sky130"
CORNERS = ["tt", "ss", "ff", "sf", "fs"]
# Device: threshold mismatch in volts for 1 um2 of gate area (one sigma)
MATCHING = {"nfet_01v8": 4.5e-3, "pfet_01v8": 6.5e-3, "nfet_g5v0d10v5": 12e-3, "pfet_g5v0d10v5": 12e-3}
HEADER = """* SKY130 {name} for LTspice.
* Copyright 2020 The SkyWater PDK Authors. Licensed under the Apache License, Version 2.0.
* Changed from the original: see scripts/make_sky130.py and models/sky130/README.md.
* Source: https://github.com/google/skywater-pdk-libs-sky130_fd_pr
"""
# The extra 0.1 pm keeps the smallest sizes inside their bin after rounding.
SUBCKT = """.subckt sky130_fd_pr__{d} d g s b l=1 w=1 mult=1 nf=1
m1 d g s b sky130_fd_pr__{d}__model l={{l*1u+0.1p}} w={{w*1u+0.1p}} m={{mult}} nf={{nf}} delvto={{mismatch*gauss({vt})/sqrt(l*w*mult)}}
+ ad={{w*0.29p}} as={{w*0.29p}} pd={{2*(w+0.29)*1u}} ps={{2*(w+0.29)*1u}}
.ends"""
PARTS = """
* Bipolar transistor, emitter 3.4 um x 3.4 um, collector always at the substrate (ground).
.subckt sky130_fd_pr__pnp_05v5_W3p40L3p40 c b e mult=1
q1 c b e pnp34 {{mult}}
.model pnp34 pnp tref=30 subs=1 cjc=14.2f cje=19.4f fc=0.5 mjc=0.24 mje=0.3 vjc=0.54 vje=0.74
+ tf=0.615n tr=50n af=1.3018 kf=4.9435e-11 rb=73.32 re=5.3848 irb=0.2m rc=100 rbm=25.19
+ is={{7.119e-18*{dkispp5x}}} bf={{16.603*{dkbfpp5x}}} ise={{1.031e-15*{dkisepp5x}}} nf={{{dknfpp5x}}}
+ vaf=111.6 ikf=0.38589m ne=1.64 br=0.2675 nr=1 var=4.3 ikr=4.3m nkf=0.426 isc=1.9855e-15 nc=1
+ xtb=1.692 xti=5 eg=1.125
.ends

* Poly resistor, 2000 ohm per square. The original's small voltage dependence is left out.
* rcorner scales every resistor on the chip together.
.param rcorner=1
.subckt sky130_fd_pr__res_xhigh_po a b w=0.69 l=10 mult=1
.param we=w-0.056-0.0672*max(0.69-w,0)
.param body=2000*(l-0.0592)/we*rcorner*(1+mismatch*gauss(0.0347)/sqrt(w*l*mult))
r1 a 1 {{188.2/(we+1.41)/mult}} tc=-4.3e-4,-1.3e-5
r2 1 2 {{body/mult}} tc=-1.47e-3,2.7e-6
r3 2 b {{188.2/(we+1.41)/mult}} tc=-4.3e-4,-1.3e-5
.ends

* Metal capacitor: 2 fF per um2 plus 0.19 fF per um of edge.
.subckt sky130_fd_pr__cap_mim_m3_1 a b w=10 l=10 mult=1
c1 a b {{mult*(2f*w*l+0.38f*(w+l))*(1+mismatch*gauss(0.028)/sqrt(w*l*mult))}}
.ends
"""
NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?(?![\w.])")


def fetch(path):
    with urllib.request.urlopen(SOURCE + path) as r:
        return r.read().decode("utf-8")


def merge(lines):
    """One line from the same line in all five corners."""
    if len(set(lines)) == 1:
        return lines[0]
    if len({NUMBER.sub("#", x) for x in lines}) != 1:
        lines = same_names(lines)
    values = iter(zip(*[NUMBER.findall(x) for x in lines]))
    inside = "{" in lines[0]

    def one(m):
        v = next(values)
        if len({float(x) for x in v}) == 1:
            return m.group(0)
        f = "corners(" + ",".join(v) + ")"
        return f if inside else "{" + f + "}"
    return NUMBER.sub(one, lines[0])


def same_names(lines):
    """Some corners leave out a size-dependence term (names in l, w or p) when it is zero."""
    pairs = [dict(re.findall(r"(\w+) = (\S+)", x)) for x in lines]
    names = list(dict.fromkeys(n for p in pairs for n in p))
    missing = [n for n in names if any(n not in p for p in pairs)]
    if not lines[0].startswith("+") or any(n[0] not in "lwp" for n in missing):
        raise ValueError(f"corners do not line up: {lines}")
    return ["+ " + " ".join(f"{n} = {p.get(n, '0')}" for n in names) for p in pairs]


def without_mismatch(line):
    """Remove "+x_slope_spectre*(...)", the random part, from an expression."""
    m = re.search(r"\+\w+_spectre\*\(", line)
    if not m:
        return line
    depth, end = 1, m.end()
    while depth:
        depth += {"(": 1, ")": -1}.get(line[end], 0)
        end += 1
    return line[:m.start()] + line[end:]


def useful(text):
    """Drop comments, blank lines and the includes that would pull in the original files."""
    return [x.rstrip() for x in text.splitlines() if x.strip() and not x.startswith("*") and not x.lower().startswith(".include")]


def build(d):
    full = f"sky130_fd_pr__{d}"
    models, params = [], []
    for c in CORNERS:
        models.append(useful(fetch(f"cells/{d}/{full}__{c}.pm3.spice")))
        params.append(useful(fetch(f"cells/{d}/{full}__{c}.corner.spice")))
    if len({len(m) for m in models}) != 1 or len({len(p) for p in params}) != 1:
        raise ValueError(f"{d}: corner files have different lengths")
    body = [merge(x) for x in zip(*models)]
    head = [merge(x) for x in zip(*params)]

    first = next(i for i, x in enumerate(body) if x.startswith(".model"))
    last = next(i for i, x in enumerate(body) if x.startswith(".ends"))
    body = [without_mismatch(x) for x in body[first:last]]
    text = "\n".join([*head, *body])
    if "spectre" in text or re.search(r"\bmult\b", text):
        raise ValueError(f"{d}: something in the models still depends on the transistor's size")

    sub = SUBCKT.format(d=d, vt=MATCHING[d])
    (OUT / f"{d}.lib").write_text("\n".join([HEADER.format(name=d), sub, text]) + "\n", encoding="ascii", newline="\n")
    print(d, "done")


def write(name, title, text):
    (OUT / name).write_text(HEADER.format(name=title) + text + "\n", encoding="ascii", newline="\n")


def build_parts():
    """PNP, resistor and capacitor, written out by hand from the equations in the originals."""
    corner = [fetch(f"models/corners/{c}/nonfet.spice") for c in CORNERS]
    names = ("dkispp5x", "dkbfpp5x", "dknfpp5x", "dkisepp5x")
    pnp = {n: "corners(" + ",".join(re.search(rf"\b{n}\s*=\s*(\S+)", t).group(1) for t in corner) + ")" for n in names}
    write("parts.lib", "bipolar transistor, resistor and capacitor", PARTS.format(**pnp))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "LICENSE").write_text(fetch("LICENSE"), encoding="utf-8", newline="\n")
    pick = ".func corners(tt,ss,ff,sf,fs) {if(corner<1.5,tt,if(corner<2.5,ss,if(corner<3.5,ff,if(corner<4.5,sf,fs))))}"
    write("common.lib", "shared parameters", "\n".join([pick, *useful(fetch("models/parameters/lod.spice"))]))
    for v, kind in (("1v8", "01v8"), ("3v3", "g5v0d10v5")):
        write(f"sky130_{v}.lib", f"transistors for {v.replace('v', '.')} V, plus the other parts",
              "\n".join(f".include {x}.lib" for x in ("common", "parts", f"nfet_{kind}", f"pfet_{kind}")))
    build_parts()
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(build, MATCHING))
