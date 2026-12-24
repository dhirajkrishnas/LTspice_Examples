"""Turn an LTspice schematic (.asc) into an SVG picture, using the symbols LTspice installs.

    python scripts/draw.py in.asc out.svg
"""
import math
import os
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lt import decode

SIZE = {0: 10, 1: 14, 2: 18, 3: 24, 4: 32, 5: 44, 6: 60, 7: 84}
WINDOW_ATTR = {0: "InstName", 3: "Value", 123: "Value2", 39: "SpiceLine", 40: "SpiceLine2", 38: "SpiceModel"}
_cache = {}


def symbol_dirs(here):
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "LTspice/lib/sym"
    return [here, here.parent.parent / "models", base]


def load_symbol(name, here):
    rel = name.replace("\\", "/")
    key = (rel, str(here))
    if key in _cache:
        return _cache[key]
    for d in symbol_dirs(here):
        p = d / f"{rel}.asy"
        if p.is_file():
            break
        hit = next(d.glob(f"*/{rel}.asy"), None) if d.exists() and "/" not in rel else None
        if hit:
            p = hit
            break
    else:
        raise FileNotFoundError(f"symbol {name}")
    s = {"shapes": [], "windows": {}, "attrs": {}, "pins": []}
    for line in decode(p.read_bytes()).splitlines():
        w = line.split()
        if not w:
            continue
        if w[0] in ("LINE", "RECTANGLE", "CIRCLE", "ARC"):
            k = {"LINE": 4, "RECTANGLE": 4, "CIRCLE": 4, "ARC": 8}[w[0]]
            s["shapes"].append((w[0], [int(v) for v in w[2:2 + k]], len(w) > 2 + k))
        elif w[0] == "TEXT":
            s["shapes"].append(("TEXT", [int(w[1]), int(w[2]), w[3], int(w[4])], " ".join(w[5:])))
        elif w[0] == "WINDOW":
            s["windows"][int(w[1])] = (int(w[2]), int(w[3]), w[4], int(w[5]))
        elif w[0] == "SYMATTR":
            s["attrs"][w[1]] = line.split(None, 2)[2] if len(w) > 2 else ""
        elif w[0] == "PIN":
            s["pins"].append({"at": (int(w[1]), int(w[2])), "just": w[3], "off": int(w[4])})
        elif w[0] == "PINATTR" and s["pins"]:
            s["pins"][-1][w[1]] = line.split(None, 2)[2]
    _cache[key] = s
    return s


def place(o, x, y):
    """Symbol-local point to sheet offset. The mirror is applied after the rotation."""
    r = int(o[1:])
    x, y = {0: (x, y), 90: (-y, x), 180: (-x, -y), 270: (y, -x)}[r]
    return (-x, y) if o[0] == "M" else (x, y)


def parse(path):
    d = {"wires": [], "flags": [], "symbols": [], "texts": [], "shapes": [], "iopins": {}}
    for line in decode(Path(path).read_bytes()).splitlines():
        w = line.split()
        if not w:
            continue
        if w[0] == "WIRE":
            d["wires"].append(tuple(map(int, w[1:5])))
        elif w[0] == "FLAG":
            d["flags"].append((int(w[1]), int(w[2]), w[3]))
        elif w[0] == "IOPIN":
            d["iopins"][(int(w[1]), int(w[2]))] = w[3]
        elif w[0] == "SYMBOL":
            d["symbols"].append({"name": w[1], "at": (int(w[2]), int(w[3])), "o": w[4], "attrs": {}, "windows": {}})
        elif w[0] == "WINDOW":
            d["symbols"][-1]["windows"][int(w[1])] = (int(w[2]), int(w[3]), w[4], int(w[5]))
        elif w[0] == "SYMATTR":
            d["symbols"][-1]["attrs"][w[1]] = line.split(None, 2)[2] if len(w) > 2 else ""
        elif w[0] == "TEXT":
            d["texts"].append((int(w[1]), int(w[2]), w[3], int(w[4]), line.split(None, 5)[5]))
        elif w[0] in ("LINE", "RECTANGLE", "CIRCLE"):
            d["shapes"].append((w[0], [int(v) for v in w[2:6]], len(w) > 6))
    return d


class Canvas:
    def __init__(self):
        self.out, self.xs, self.ys = [], [], []

    def box(self, *pts):
        for x, y in pts:
            self.xs.append(x)
            self.ys.append(y)

    def line(self, a, b, cls, dash=False):
        self.box(a, b)
        d = ' stroke-dasharray="6 5"' if dash else ""
        self.out.append(f'<path class="{cls}" d="M{a[0]} {a[1]}L{b[0]} {b[1]}"{d}/>')

    def shape(self, kind, pts, cls, dash=False):
        if kind == "LINE":
            return self.line(pts[0], pts[1], cls, dash)
        (x1, y1), (x2, y2) = pts[:2]
        x, y, w, h = min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1)
        self.box((x, y), (x + w, y + h))
        d = ' stroke-dasharray="6 5"' if dash else ""
        if kind == "RECTANGLE":
            self.out.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"{d}/>')
        elif kind == "CIRCLE":
            self.out.append(f'<ellipse class="{cls}" cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}"/>')

    def arc(self, pts, cls, mirrored):
        (x1, y1), (x2, y2), s, e = pts
        cx, cy, rx, ry = (x1 + x2) / 2, (y1 + y2) / 2, abs(x2 - x1) / 2, abs(y2 - y1) / 2
        if not rx or not ry:
            return
        ang = lambda p: math.atan2((p[1] - cy) / ry, (p[0] - cx) / rx)
        a, b = ang(s), ang(e)
        if mirrored:
            a, b = b, a
        sweep = (a - b) % (2 * math.pi)        # LTspice arcs run anticlockwise on screen
        p = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in (a, b)]
        self.box(*p)
        self.out.append(f'<path class="{cls}" d="M{p[0][0]:.1f} {p[0][1]:.1f}A{rx} {ry} 0 '
                        f'{int(sweep > math.pi)} 0 {p[1][0]:.1f} {p[1][1]:.1f}"/>')

    def text(self, x, y, s, just, size, cls="t", up=False):
        fs = SIZE.get(size, 18)
        anchor, dy = {"Left": ("start", .35), "Right": ("end", .35), "Center": ("middle", .35),
                      "Top": ("middle", .95), "Bottom": ("middle", -.2)}.get(just, ("start", .35))
        lines = s.split("\\n")
        wide = max(len(l) for l in lines) * fs * .56
        x0 = x - {"start": 0, "end": wide, "middle": wide / 2}[anchor]
        if up:
            self.box((x - fs, y - wide), (x + fs, y))
        else:
            self.box((x0, y - fs), (x0 + wide, y + fs * 1.25 * len(lines)))
        rot = f' transform="rotate(-90 {x} {y})"' if up else ""
        for i, l in enumerate(lines):
            self.out.append(f'<text class="{cls}" x="{x}" y="{y + fs*dy + i*fs*1.25:.1f}" '
                            f'text-anchor="{anchor}" font-size="{fs}"{rot}>{escape(l)}</text>')


def flip(j):
    return {"Left": "Right", "Right": "Left", "Top": "Bottom", "Bottom": "Top"}.get(j, j)


def placed_text(o, win):
    """Position, justification and direction of a symbol's text after placement."""
    x, y, just, size = win
    vert = just[0] == "V" and just != "V"
    j = just[1:] if vert else just
    r, mir = int(o[1:]), o[0] == "M"
    px, py = place(o, x, y)
    up = vert != (r in (90, 270))
    if up:
        return px, py, j, size, True
    if r in (90, 270):                      # vertical text turned level
        if (r == 270) != mir:
            j = {"Top": "Bottom", "Bottom": "Top"}.get(j, j) if not mir else j
        if mir and r == 270:
            j = {"Top": "Bottom", "Bottom": "Top"}.get(j, j)
    else:
        if (r == 180) != mir:
            j = {"Left": "Right", "Right": "Left"}.get(j, j)
        if r == 180:
            j = {"Top": "Bottom", "Bottom": "Top"}.get(j, j)
    return px, py, j, size, False


def draw(asc, svg):
    asc = Path(asc).resolve()
    d, c = parse(asc), Canvas()
    ends = {}
    for x1, y1, x2, y2 in d["wires"]:
        c.line((x1, y1), (x2, y2), "w")
        for p in ((x1, y1), (x2, y2)):
            ends[p] = ends.get(p, 0) + 1
    for s in d["symbols"]:
        sym, o, (ox, oy) = load_symbol(s["name"], asc.parent), s["o"], s["at"]
        P = lambda x, y: (place(o, x, y)[0] + ox, place(o, x, y)[1] + oy)
        for kind, v, extra in sym["shapes"]:
            if kind == "TEXT":
                px, py, j, size, up = placed_text(o, (v[0], v[1], v[2], v[3]))
                c.text(px + ox, py + oy, extra, j, size, "p", up)
                continue
            pts = [P(*v[i:i + 2]) for i in range(0, len(v), 2)]
            if kind == "ARC":
                c.arc(pts, "s", o[0] == "M")
            else:
                c.shape(kind, pts, "s", extra)
        for pin in sym["pins"]:
            p = P(*pin["at"])
            ends[p] = ends.get(p, 0) + 1
            if pin["just"] not in ("NONE",) and pin.get("PinName"):
                j, off, (x, y) = pin["just"], pin["off"], pin["at"]
                dx, dy = {"LEFT": (off, 0), "RIGHT": (-off, 0), "TOP": (0, off), "BOTTOM": (0, -off)}.get(j, (0, 0))
                px, py, jj, size, up = placed_text(o, (x + dx, y + dy, j.capitalize().replace("Vtop", "Top"), 1))
                c.text(px + ox, py + oy, pin["PinName"].replace("_", "", 1) if pin["PinName"][0] == "_" else pin["PinName"], jj, size, "p", up)
        attrs = {**sym["attrs"], **s["attrs"]}
        for i, w in {**sym["windows"], **s["windows"]}.items():
            text = attrs.get(WINDOW_ATTR.get(i, ""), "")
            if text and text != '""' and w[3] != 0 and w[2] != "Invisible":
                px, py, j, size, up = placed_text(o, w)
                c.text(px + ox, py + oy, text, j, size, "t", up)
    for (x, y), n in ends.items():
        if n >= 3:
            c.out.append(f'<rect class="j" x="{x-4}" y="{y-4}" width="8" height="8"/>')
    for x, y, name in d["flags"]:
        if name == "0":
            c.box((x - 16, y), (x + 16, y + 16))
            c.out.append(f'<path class="g" d="M{x-16} {y}h32l-16 16z"/>')
            continue
        dirs = {(1 if x2 > x1 else -1 if x2 < x1 else 0, 1 if y2 > y1 else -1 if y2 < y1 else 0)
                for a in d["wires"] for x1, y1, x2, y2 in (a, (a[2], a[3], a[0], a[1])) if (x1, y1) == (x, y)}
        if dirs == {(1, 0)}:
            c.text(x - 5, y, name, "Right", 2, "n")
        elif dirs == {(-1, 0)}:
            c.text(x + 5, y, name, "Left", 2, "n")
        elif dirs == {(0, -1)}:
            c.text(x, y + 2, name, "Top", 2, "n")
        elif (0, -1) in dirs:                                # a wire goes up from here: write beside it
            left = (-1, 0) not in dirs
            c.text(x + (-7 if left else 7), y - (0 if left else 12), name, "Right" if left else "Left", 2, "n")
        else:
            c.text(x, y - 3, name, "Bottom", 2, "n")
    for kind, v, dash in d["shapes"]:
        c.shape(kind, [tuple(v[:2]), tuple(v[2:])], "b", dash)
    for x, y, j, size, body in d["texts"]:
        c.text(x, y, body[1:], j, size, "d" if body[0] == "!" else "c")
    m = 24
    x0, y0 = min(c.xs) - m, min(c.ys) - m
    w, h = max(c.xs) + m - x0, max(c.ys) + m - y0
    css = ("path,rect,ellipse{fill:none;stroke-linecap:round}.w{stroke:#2a5db0;stroke-width:2}"
           ".s{stroke:#222;stroke-width:2}.b{stroke:#888;stroke-width:1.5}.g{stroke:#2a5db0;stroke-width:2}"
           ".j{fill:#2a5db0}text{font-family:Arial,Helvetica,sans-serif;fill:#222}"
           ".n{fill:#2a5db0;font-weight:bold}.d{fill:#111;font-family:Consolas,Menlo,monospace}"
           ".c{fill:#00695c}.p{fill:#666}")
    Path(svg).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" width="{min(w,1100):.0f}">'
        f'<style>{css}</style><rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" style="fill:#fff"/>'
        + "".join(c.out) + "</svg>\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    draw(sys.argv[1], sys.argv[2])
