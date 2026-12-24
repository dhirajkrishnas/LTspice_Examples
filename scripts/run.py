"""Run the lessons and check their results. Learners do not need this: every
schematic also opens and runs in the LTspice window.

    python scripts/run.py list                show every lesson
    python scripts/run.py 02                  simulate lesson 02 and check it against its spec
    python scripts/run.py 02 bug              check that the planted bug is caught
    python scripts/run.py 02 figures          redraw its pictures (needs numpy, matplotlib)
    python scripts/run.py test [1 2 15 ...]   everything: results and bugs, for all or some levels
    python scripts/run.py results [1 2 15 ...]  the same, and rewrite the results tables
    python scripts/run.py figures [1 2 15 ...]  redraw the pictures
"""
import importlib.util
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import lt
from lt import ROOT

PLAIN = {"", "%", "dB", "°", "°C", "ppm/°C", "V/V", "bits"}


def lessons():
    return [p.parent for p in sorted(ROOT.glob("[1-5]-*/*/lesson.json"))]


def short(lesson):
    """17-sky130-transistors -> 17, but s-parameters stays s-parameters"""
    first = lesson.name.split("-")[0]
    return first if first.isdigit() else lesson.name


def find(key):
    hits = [l for l in lessons() if key in (l.name, short(l))]
    if len(hits) != 1:
        raise SystemExit(f"No lesson '{key}'. Try: python scripts/run.py list")
    return hits[0]


def load(lesson):
    return json.loads((lesson / "lesson.json").read_text(encoding="utf-8"))


def eng(v, unit):
    """1592 Hz -> 1.59 kHz"""
    if v is None:
        return "no result"
    if unit == "V/s":                                        # slew rates are always quoted per microsecond
        return f"{v / 1e6:.3g} V/µs"
    if unit == "%" and abs(v) < 1e-3:                        # rounding noise, not a result
        return "0%"
    if unit in PLAIN or v == 0:
        s = f"{v:.0f}" if abs(v) >= 999.5 else f"{v:.3g}"
        return f"{s} {unit}".strip().replace(" %", "%").replace(" °", "°").replace("°C", " °C").replace("/ °C", "/°C")
    for p, f in (("G", 1e9), ("M", 1e6), ("k", 1e3), ("", 1), ("m", 1e-3), ("µ", 1e-6), ("n", 1e-9), ("p", 1e-12), ("f", 1e-15)):
        if abs(v) >= f * 0.9995:
            break
    s = f"{v / f:.3g}"
    return f"{s} {p}{unit}"


def analysis(lesson):
    f = lesson / "analysis.py"
    if not f.exists():
        return None
    spec = importlib.util.spec_from_file_location("analysis_" + re.sub(r"\W", "_", lesson.name), f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def measure(lesson, stage, name):
    lt.simulate(stage / name)
    m = lt.read_measures(stage / name)
    mod = analysis(lesson)
    if mod and hasattr(mod, "measure"):
        m.update({k.lower(): [v] for k, v in mod.measure(stage / name).items()})
    return m


def judge(c, m):
    """(value, passed) for one check."""
    vals = m.get(c["m"].lower())
    if not vals:
        return None, False
    pick = c.get("step", 0)
    if isinstance(pick, str):
        v = None if None in vals else {"max": max, "min": min, "mean": lambda x: sum(x) / len(x),
                                       "spread": lambda x: max(x) - min(x)}[pick](vals)
    else:
        v = vals[pick] if pick < len(vals) else None
    if v is None:
        return None, False
    v *= c.get("scale", 1)
    lo, hi = c.get("min", float("-inf")), c.get("max", float("inf"))
    if "tol" in c:
        d = abs(c["hand"]) * c["tol"] / 100
        lo, hi = max(lo, c["hand"] - d), min(hi, c["hand"] + d)
    return v, lo <= v <= hi


def limit(c):
    u = c.get("unit", "")
    if "tol" in c:
        return f"±{c['tol']}% of hand value"
    if "min" in c and "max" in c:
        return f"{eng(c['min'], u)} to {eng(c['max'], u)}"
    return f"at least {eng(c['min'], u)}" if "min" in c else f"at most {eng(c['max'], u)}"


def check(lesson, only=None):
    """[(file, check, value, passed)]"""
    info, stage = load(lesson), lt.stage(lesson)
    rows = []
    for name, sim in info["sims"].items():
        if only and name not in only:
            continue
        m = measure(lesson, stage, name)
        rows += [(name, c, *judge(c, m)) for c in sim["checks"]]
    return rows


def check_bug(lesson):
    """The bug file is judged by the good circuit's checks. The named ones must fail."""
    b = load(lesson).get("bug")
    if not b:
        return None
    checks = load(lesson)["sims"][b["same_as"]]["checks"]
    m = measure(lesson, lt.stage(lesson), b["file"])
    res = {}
    for c in checks:                                         # a quantity checked twice is caught if either check fails
        if c["m"] not in res or res[c["m"]][1]:
            res[c["m"]] = judge(c, m)
    return [(n, *res[n]) for n in b["caught_by"]]


def show(rows):
    for name, c, v, ok in rows:
        print(f"  {'PASS' if ok else 'FAIL'}  {name:<26} {c['what']:<46} {eng(v, c.get('unit', '')):>12}   ({limit(c)})")
    return all(r[3] for r in rows)


def table(rows):
    out = ["| Quantity | By hand | LTspice | Pass if | |", "|---|---:|---:|---|---|"]
    for _, c, v, ok in rows:
        u = c.get("unit", "")
        hand = eng(c["hand"], u) + (f" ({c['from']})" if "from" in c else "") if "hand" in c else "–"
        out.append(f"| {c['what']} | {hand} | **{eng(v, u)}** | {limit(c)} | {'✅' if ok else '❌'} |")
    return "\n".join(out)


def write_results(lesson, rows):
    f = lesson / "README.md"
    t = f.read_text(encoding="utf-8")
    block = f"<!-- results -->\n{table(rows)}\n<!-- /results -->"
    n = re.sub(r"<!-- results -->.*?<!-- /results -->", lambda _: block, t, flags=re.S)
    if n != t:
        f.write_text(n, encoding="utf-8", newline="\n")


def job(lesson, write=False):
    t, lines, ok = time.time(), [], True
    try:
        rows = check(lesson)
        ok = all(r[3] for r in rows)
        lines += [f"    FAIL {r[0]}: {r[1]['what']} = {eng(r[2], r[1].get('unit', ''))} ({limit(r[1])})" for r in rows if not r[3]]
        n = len(rows)
        if write and ok:
            write_results(lesson, rows)
        bug = check_bug(lesson)
        missed = [b[0] for b in bug or [] if b[2]]
        if missed:
            ok = False
            lines.append(f"    FAIL planted bug was not caught by: {', '.join(missed)}")
    except Exception as e:                                   # one broken lesson must not stop the rest
        ok, n, bug = False, 0, None
        lines.append("    " + str(e)[-1500:].replace("\n", "\n    "))
    note = "bug caught" if bug and ok else ""
    print("\n".join([f"{'PASS' if ok else 'FAIL'}  {lesson.name:<32} {n:>2} checks  {note:<11} {time.time()-t:5.1f} s", *lines]), flush=True)
    return ok


def main(a):
    if not a or a[0] in ("-h", "--help", "help"):
        return print(__doc__)
    if a[0] == "list":
        for l in lessons():
            print(f"{short(l):<24} {l.parent.name:<11} {load(l)['title']}")
        return
    if a[0] in ("test", "results", "figures"):
        picked = [l for l in lessons() if len(a) == 1 or l.parent.name.split("-")[0] in a[1:] or {l.name, short(l)} & set(a[1:])]
        if not picked:
            raise SystemExit(f"Nothing matches {' '.join(a[1:])}. Try: python scripts/run.py list")
        if a[0] == "figures":
            import plots
            for l in picked:
                plots.make(l)
            return
        # One at a time on purpose: LTspice already uses several cores, and two copies
        # running together can fight over them until neither makes progress.
        res = [job(l, a[0] == "results") for l in picked]
        print(f"\n{sum(res)} of {len(res)} lessons pass")
        sys.exit(0 if all(res) else 1)
    lesson, action = find(a[0]), a[1] if len(a) > 1 else "check"
    if action == "check":
        print(f"{lesson.name}: {load(lesson)['title']}")
        sys.exit(0 if show(check(lesson)) else 1)
    if action == "bug":
        res = check_bug(lesson)
        if res is None:
            raise SystemExit("This one has no planted bug.")
        for n, v, ok in res:
            print(f"  {'NOT CAUGHT' if ok else 'CAUGHT'}  {n} = {v if v is None else format(v, '.4g')}")
        sys.exit(1 if any(r[2] for r in res) else 0)
    if action == "figures":
        import plots
        return plots.make(lesson)
    raise SystemExit(f"Unknown action '{action}'")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
