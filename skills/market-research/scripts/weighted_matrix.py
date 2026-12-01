#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Weighted scoring matrix for competitors, strategic options or any set of alternatives.

    python -I weighted_matrix.py SCORES.csv [--weights "ux=20,features=25"] [--self NAME] [--max-score 10]
    python -I weighted_matrix.py --sample

CSV: first column is the name; every other numeric column is a dimension, scored 1 to --max-score
(default 10). An optional `scorer` column allows several people to score the same name: scores are
averaged and any dimension where scorers differ by more than 2 points is flagged for reconciliation.
Weights default to equal; give percentages with --weights (they are rescaled to sum to 100).
Output: ranked weighted scores, band per cell (advantage upper third, parity middle, gap lower
third), and, with --self, where that row leads or trails the best alternative by 2 or more points.
Bands and weights are conventions to argue about, not facts. Standard library only; no network.
"""
import argparse
import csv
import sys
from collections import defaultdict

SAMPLE = """name,scorer,ux,features,pricing,integrations,support,performance,security
Our product,a,8,7,7,8,7,9,8
Our product,b,7,7,6,8,7,8,8
Alternative A,a,7,8,6,9,6,7,7
Alternative A,b,7,8,6,8,6,7,7
Alternative B,a,9,6,8,5,8,6,6
Alternative B,b,6,6,8,5,8,6,6
Alternative C,a,5,9,5,7,5,8,9
Alternative C,b,5,9,5,7,5,8,9
"""
DEFAULT_WEIGHTS = "ux=20,features=25,pricing=15,integrations=10,support=10,performance=10,security=10"


def band(v, top):
    return "advantage" if v >= top * 2 / 3 else "parity" if v >= top / 3 else "gap"


def main():
    ap = argparse.ArgumentParser(description="Weighted scoring matrix.")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--weights", help="dimension=percent pairs, comma-separated")
    ap.add_argument("--self", dest="me", help="name of your own row, for lead and gap analysis")
    ap.add_argument("--max-score", type=float, default=10)
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        rows = list(csv.DictReader(SAMPLE.splitlines()))
        a.weights = a.weights or DEFAULT_WEIGHTS
        a.me = a.me or "Our product"
    elif a.csv:
        try:
            with open(a.csv, encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
        except OSError as e:
            print("error:", e, file=sys.stderr)
            return 2
    else:
        ap.error("give a CSV or --sample")
    if not rows:
        print("error: no rows", file=sys.stderr)
        return 2
    cols = list(rows[0])
    name_col = cols[0]
    dims = [c for c in cols[1:] if c != "scorer"]
    scores = defaultdict(lambda: defaultdict(list))
    try:
        for r in rows:
            for d in dims:
                v = float(r[d])
                if not 0 <= v <= a.max_score:
                    raise ValueError(f"{r[name_col]} / {d}: {v} outside 0-{a.max_score:g}")
                scores[r[name_col]][d].append(v)
        w = {d: 1.0 for d in dims}
        if a.weights:
            w = {d: 0.0 for d in dims}
            for pair in a.weights.split(","):
                k, v = pair.split("=")
                if k.strip() not in w:
                    raise ValueError(f"unknown dimension in weights: {k.strip()}")
                w[k.strip()] = float(v)
        tot = sum(w.values())
        if tot <= 0:
            raise ValueError("weights sum to zero")
        w = {d: v / tot * 100 for d, v in w.items()}
    except (ValueError, KeyError) as e:
        print("error:", e, file=sys.stderr)
        return 2
    avg = {n: {d: sum(v) / len(v) for d, v in dd.items()} for n, dd in scores.items()}
    total = {n: sum(avg[n][d] * w[d] / 100 for d in dims) for n in avg}
    print(f"dimension weights: " + ", ".join(f"{d} {w[d]:.0f}%" for d in dims))
    print(f"\nrank | name | weighted score (out of {a.max_score:g}) | cells (band)")
    for i, n in enumerate(sorted(total, key=total.get, reverse=True), 1):
        cells = ", ".join(f"{d} {avg[n][d]:.1f} {band(avg[n][d], a.max_score)[0].upper()}" for d in dims)
        print(f"{i} | {n} | {total[n]:.2f} | {cells}")
    print("(A advantage, P parity, G gap)")
    spread = [(n, d, max(v) - min(v)) for n, dd in scores.items() for d, v in dd.items() if len(v) > 1 and max(v) - min(v) > 2]
    for n, d, s in spread:
        print(f"reconcile: scorers differ by {s:g} on {n} / {d}")
    if a.me:
        if a.me not in avg:
            print("error: --self name not found", file=sys.stderr)
            return 2
        others = [n for n in avg if n != a.me]
        print(f"\n{a.me} against the best alternative per dimension:")
        for d in dims:
            best = max(others, key=lambda n: avg[n][d])
            diff = avg[a.me][d] - avg[best][d]
            tag = "leads" if diff >= 2 else "trails" if diff <= -2 else "close"
            print(f"  {d}: {avg[a.me][d]:.1f} vs {avg[best][d]:.1f} ({best}) {tag}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
