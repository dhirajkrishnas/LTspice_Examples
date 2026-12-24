"""Checks the files of the repository without LTspice: links, schematics, lesson.json.

    python scripts/lint.py

It does not simulate, so it takes seconds and runs on any system.
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"build", ".git", ".venv"}
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"")
problems = []


def files(pattern):
    return [p for p in sorted(ROOT.rglob(pattern)) if not SKIP & set(p.relative_to(ROOT).parts)]


def problem(path, text):
    problems.append(f"{path.relative_to(ROOT).as_posix()}: {text}")


def anchors(path):
    """The names GitHub gives to the headings of a page."""
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    heads = re.findall(r"^#+ +(.+?)\s*$", text, flags=re.M)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in heads}


def exists(path):
    """Like Path.exists, but upper and lower case must match, as on GitHub."""
    if not path.exists():
        return False
    path = path.resolve()
    while path != ROOT and path != path.parent:
        if path.name not in {c.name for c in path.parent.iterdir()}:
            return False
        path = path.parent
    return True


def check_links():
    for page in files("*.md"):
        text = re.sub(r"```.*?```|`[^`\n]*`", "", page.read_text(encoding="utf-8"), flags=re.S)
        for m in LINK.finditer(text):
            url = unquote(m[1] or m[2])
            if re.match(r"[a-z]+:", url):
                continue
            target, _, anchor = url.partition("#")
            goal = (page.parent / target) if target else page
            if not exists(goal):
                problem(page, f"broken link {url}")
            elif anchor and goal.suffix == ".md" and anchor not in anchors(goal):
                problem(page, f"no heading #{anchor} in {goal.name}")


def check_lessons():
    for f in files("lesson.json"):
        lesson, info = f.parent, json.loads(f.read_text(encoding="utf-8"))
        text = (lesson / "README.md").read_text(encoding="utf-8")
        for name in [*info["sims"], *[p["file"] for p in info.get("plots", [])]]:
            if not (lesson / name).exists():
                problem(f, f"{name} does not exist")
        for name, sim in info["sims"].items():
            for c in sim["checks"]:
                if not {"tol", "min", "max"} & set(c):
                    problem(f, f"'{c['what']}' has no limit, so it can never fail")
        if "bug" in info and not (lesson / info["bug"]["file"]).exists():
            problem(f, "the bug file does not exist")
        block = re.search(r"<!-- results -->(.*?)<!-- /results -->", text, flags=re.S)
        if not block or "|" not in block[1]:
            problem(lesson / "README.md", "no results table. Run: python scripts/run.py results " + lesson.name)
        elif "❌" in block[1]:
            problem(lesson / "README.md", "a result failed")
        for a in lesson.glob("*.asc"):
            if not a.name.startswith("bug") and not (lesson / "img" / f"{a.stem}.svg").exists():
                problem(a, "its picture is missing. Run: python scripts/run.py figures " + lesson.name)


def check_text():
    """Part names in the text must exist in a schematic beside it, and questions need answers."""
    for f in files("lesson.json"):
        used = "\n".join(a.read_text(encoding="utf-8", errors="replace") for a in f.parent.glob("*.asc"))
        known = set(re.findall(r"^SYMATTR InstName (\S+)", used, flags=re.M))
        for line in re.findall(r"^(?:TEXT .*?!|FLAG |SYMATTR Value).*", used, flags=re.M):
            known |= set(re.findall(r"\w+", line))           # coils in a K line, nets
        for page in f.parent.glob("*.md"):
            text = page.read_text(encoding="utf-8")
            for n in sorted(set(re.findall(r"`([A-Z]\d{1,3})`", text)) - known):
                problem(page, f"there is no part {n} in this folder. Write the name of a new part without backticks")
            ask = re.search(r"^## Try it\s*$(.*?)(?=^## |\Z)", text, flags=re.S | re.M)
            if ask and "<details>" not in ask[1]:
                problem(page, "the questions under 'Try it' have no answers")


def check_count():
    """The front page says how many results are checked."""
    page = ROOT / "README.md"
    total = sum(len(s["checks"]) for f in files("lesson.json") for s in json.loads(f.read_text(encoding="utf-8"))["sims"].values())
    if f"{total} results" not in page.read_text(encoding="utf-8"):
        problem(page, f"the number of checked results is now {total}")


def check_schematics():
    for f in files("*.asc"):
        raw = f.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            problem(f, "is not UTF-8. In LTspice, save it again")
            continue
        lines = text.splitlines()
        if not lines or not lines[0].startswith("Version 4"):
            problem(f, "does not start with 'Version 4'")
        for line in lines:
            w = line.split()
            if w[:1] in (["WIRE"], ["FLAG"], ["SYMBOL"]):
                xy = w[1:5] if w[0] == "WIRE" else w[1:3] if w[0] == "FLAG" else w[2:4]
                if any(int(v) % 8 for v in xy):
                    problem(f, f"off the grid: {line}")
        if re.search(r"[A-Za-z]:[\\/]|/Users/|/home/", text):
            problem(f, "contains a path from someone's computer")
        for lib in re.findall(r"\.(?:lib|include|inc)\s+(\S+)", text, flags=re.I):
            lib = lib.split("\\n")[0].strip('"')
            if ("/" in lib or "\\" in lib) and not (f.parent / lib).exists():
                problem(f, f"library {lib} does not exist")
        names = re.findall(r"^SYMATTR InstName (\S+)", text, flags=re.M)
        for n in {n for n in names if names.count(n) > 1}:
            problem(f, f"two parts are called {n}")


for step in (check_links, check_lessons, check_text, check_count, check_schematics):
    step()
print("\n".join(problems) or "No problems found.")
sys.exit(1 if problems else 0)
