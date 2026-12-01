#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Rank assumptions by risk if wrong and certainty, and suggest the cheapest kind of test.

    python -I assumption_mapper.py ASSUMPTIONS.csv [--top N]
    python -I assumption_mapper.py --assumption "statement|category|risk|certainty" [...]
    python -I assumption_mapper.py --sample

CSV columns: assumption, category, risk, certainty (risk and certainty from 0 to 1).
Priority = risk x (1 - certainty). Quadrants: test first (high risk, low certainty),
validate quickly (high risk, high certainty), defer (low risk, low certainty), document
(low risk, high certainty). Categories: desirability, viability, feasibility, usability,
anything else gets a generic test. Standard library only; no network; writes nothing.
"""
import argparse
import csv
import sys

TESTS = {
    "desirability": "problem interviews or a fake-door test",
    "viability": "willingness-to-pay or pricing test",
    "feasibility": "technical spike or architecture prototype",
    "usability": "moderated usability test",
}
SAMPLE = [
    "Users check the report every week|desirability|0.9|0.3",
    "Finance will pay for the add-on|viability|0.8|0.2",
    "The export can run under 10 seconds|feasibility|0.6|0.7",
    "People find the filter menu without help|usability|0.4|0.3",
    "Admins read release notes|desirability|0.2|0.2",
]


def unit(v, name):
    x = float(v)
    if not 0 <= x <= 1:
        raise ValueError(f"{name} must be between 0 and 1, got {v}")
    return x


def quadrant(risk, certainty):
    hi_r, hi_c = risk >= 0.5, certainty >= 0.5
    return {(True, False): "test first", (True, True): "validate quickly",
            (False, False): "defer", (False, True): "document"}[(hi_r, hi_c)]


def main():
    ap = argparse.ArgumentParser(description="Prioritize assumptions and suggest tests.")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--assumption", action="append", default=[], help="statement|category|risk|certainty")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    rows = []
    try:
        if a.csv:
            with open(a.csv, encoding="utf-8", newline="") as fh:
                rd = csv.DictReader(fh)
                missing = {"assumption", "category", "risk", "certainty"} - set(rd.fieldnames or [])
                if missing:
                    raise ValueError("missing columns: " + ", ".join(sorted(missing)))
                rows += [(r["assumption"].strip(), r["category"].strip(), unit(r["risk"], "risk"),
                          unit(r["certainty"], "certainty")) for r in rd]
        items = SAMPLE if a.sample else a.assumption
        for it in items:
            p = [x.strip() for x in it.split("|")]
            if len(p) != 4:
                raise ValueError("inline form is statement|category|risk|certainty")
            rows.append((p[0], p[1], unit(p[2], "risk"), unit(p[3], "certainty")))
    except (OSError, ValueError) as e:
        print("error:", e, file=sys.stderr)
        return 2
    if not rows:
        ap.error("give a CSV, --assumption values or --sample")
    rows.sort(key=lambda r: r[2] * (1 - r[3]), reverse=True)
    print("rank | priority | quadrant | category | risk | certainty | suggested test | assumption")
    for i, (s, c, r, k) in enumerate(rows[:a.top], 1):
        t = TESTS.get(c.lower(), "smallest experiment with a stated success criterion")
        print(f"{i} | {r * (1 - k):.2f} | {quadrant(r, k)} | {c} | {r:.2f} | {k:.2f} | {t} | {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
