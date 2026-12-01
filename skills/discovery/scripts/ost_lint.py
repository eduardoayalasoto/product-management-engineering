#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Check the structure of an opportunity tree kept as JSON.

    python -I ost_lint.py TREE.json
    python -I ost_lint.py --sample

Rules
  O1  exactly one outcome, stated measurably (a number or a metric field)
  O2  opportunities are needs or pains, not features (flags build verbs at the start)
  O3  every opportunity marked "target": true has at least 2 candidate solutions
  O4  every solution carries at least 1 assumption test
  O5  no solution hangs directly from the outcome without an opportunity

Input: {"outcome": {"statement": "...", "metric": "..."},
        "opportunities": [{"statement": "...", "target": true, "children": [...],
                           "solutions": [{"statement": "...", "tests": [{"assumption": "...", "type": "..."}]}]}],
        "solutions": []}
Exit codes: 0 clean (--sample always 0), 2 violations, 3 unreadable input.
Standard library only; no network; writes nothing.
"""
import argparse
import json
import re
import sys

BUILD = re.compile(r"^\s*(add|build|implement|create|integrate|launch|ship|develop|make)\b", re.I)
SAMPLE = {
    "outcome": {"statement": "Raise week-4 retention from 22% to 30%", "metric": "week-4 retention"},
    "opportunities": [
        {"statement": "New users cannot tell whether setup worked", "target": True, "solutions": [
            {"statement": "Post-setup checklist", "tests": [{"assumption": "doubt causes drop-off", "type": "interview"}]},
            {"statement": "Live preview after connect", "tests": [{"assumption": "preview reduces drop-off", "type": "prototype"}]}]},
        {"statement": "Add an onboarding wizard", "solutions": [{"statement": "Wizard v2", "tests": []}]}],
    "solutions": [],
}


def walk(nodes, path="opportunities"):
    for i, n in enumerate(nodes or []):
        here = f"{path}[{i}]"
        yield here, n
        yield from walk(n.get("children"), here + ".children")


def lint(tree):
    v = []
    o = tree.get("outcome")
    if not isinstance(o, dict) or not str(o.get("statement", "")).strip():
        v.append(("O1", "outcome", "missing outcome; a tree hangs from exactly one"))
    elif not (re.search(r"\d", o["statement"]) or str(o.get("metric", "")).strip()):
        v.append(("O1", "outcome", "outcome is not measurable; add a metric and a target number"))
    count = 0
    for where, opp in walk(tree.get("opportunities")):
        count += 1
        st = str(opp.get("statement", ""))
        if BUILD.match(st):
            v.append(("O2", where, f"opportunity reads as a feature: '{st[:70]}'; state the need behind it"))
        sols = opp.get("solutions") or []
        if opp.get("target") and len(sols) < 2:
            v.append(("O3", where, f"targeted opportunity has {len(sols)} solution(s); compare at least 2"))
        for j, s in enumerate(sols):
            if not (s.get("tests") or []):
                v.append(("O4", f"{where}.solutions[{j}]", f"'{str(s.get('statement', ''))[:60]}' has no assumption test"))
    for j, s in enumerate(tree.get("solutions") or []):
        v.append(("O5", f"solutions[{j}]", f"'{str(s.get('statement', ''))[:60]}' hangs from no opportunity"))
    return v, count


def main():
    ap = argparse.ArgumentParser(description="Lint an opportunity tree (JSON).")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--sample", action="store_true", help="lint a built-in tree with one O2 and one O4 problem")
    a = ap.parse_args()
    if a.sample:
        tree = SAMPLE
    elif a.file:
        try:
            with open(a.file, encoding="utf-8") as fh:
                tree = json.load(fh)
        except (OSError, ValueError) as e:
            print("error:", e, file=sys.stderr)
            return 3
    else:
        ap.error("give a tree file or --sample")
    v, n = lint(tree)
    print(f"{n} opportunities checked, {len(v)} violation(s)")
    for rule, where, msg in v:
        print(f"  {rule} {where}: {msg}")
    if n == 0:
        print("  note: no opportunities yet; map the opportunity space before solutions")
    return 0 if (a.sample or not v) else 2


if __name__ == "__main__":
    sys.exit(main())
