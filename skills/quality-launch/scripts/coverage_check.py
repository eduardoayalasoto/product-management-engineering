#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Check a coverage map without rewriting it: every cited test path must exist.

    python -I coverage_check.py MAP.md [--root DIR] [--require-evidence-line]

Reads a Markdown coverage map, collects each backticked path that looks like a test file
(contains test, spec or an e2e folder and ends in a file extension), and reports the
ones missing under --root (default: the map's folder). Also reports table rows whose
status says "existing" but cite no test path, and, when asked, a missing first line
beginning "Evidence as of". Writes nothing. Exit 1 when anything is reported.
Standard library only; no network.
"""
import argparse
import re
import sys
from pathlib import Path

PATH = re.compile(r"`([\w./\\-]+\.\w{1,5})(?::\d+)?`")


def looks_like_test(p):
    low = p.lower().replace("\\", "/")
    return any(k in low for k in ("test", "spec", "e2e/"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("map")
    ap.add_argument("--root", help="folder the cited paths are relative to")
    ap.add_argument("--require-evidence-line", action="store_true")
    a = ap.parse_args()
    mp = Path(a.map)
    root = Path(a.root) if a.root else mp.parent
    lines = mp.read_text(encoding="utf-8").splitlines()
    problems = []
    if a.require_evidence_line and not any(l.strip().lower().startswith("evidence as of") for l in lines[:12]):
        problems.append("no 'Evidence as of <date>' line near the top")
    cited = 0
    for no, line in enumerate(lines, 1):
        paths = [p for p in PATH.findall(line) if looks_like_test(p)]
        for p in paths:
            cited += 1
            if not (root / p).exists():
                problems.append(f"line {no}: cited test does not exist: {p}")
        if line.startswith("|") and re.search(r"\|\s*existing\s*\|", line, re.I) and not paths:
            problems.append(f"line {no}: row marked existing cites no test path")
    for p in problems:
        print(p)
    print(f"{cited} test paths read, {len(problems)} problems. Nothing was written or run.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
