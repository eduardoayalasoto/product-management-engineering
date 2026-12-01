#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Retention, cohort tables and funnels from a plain event file.

    python -I metrics_calc.py retention EVENTS.csv [--max-day 30]
    python -I metrics_calc.py cohort EVENTS.csv [--grain week|month] [--max-age 8]
    python -I metrics_calc.py funnel EVENTS.csv --stages visit,signup,activate,pay [--strict]
    add --sample to any command to run on built-in data; add --json for JSON output.

Files (CSV with a header; ids should be pseudonymous, never names or e-mail addresses)
  retention and cohort: user_id, cohort_date, activity_date   (dates as YYYY-MM-DD; column names can be
                        changed with --user-col, --cohort-col, --activity-col)
  funnel:               user_id, stage                         (one row per stage a user reached)
Definitions: day-N retention is the share of the cohort active on exactly day N after its cohort date;
the cohort table uses the share active in each age period (week or month) after the cohort period;
funnel conversion is stage users over the previous stage and over the first, and with --strict a user
counts at a stage only if they reached every earlier stage. Groups smaller than 5 users are marked
"small" because their rates are noise. Read-only; standard library only; no network.
"""
import argparse
import csv
import datetime as dt
import io
import json
import sys
from collections import defaultdict

SMALL = 5


def sample_events():
    rows = ["user_id,cohort_date,activity_date"]
    for u in range(1, 41):
        start = dt.date(2026, 1, 5) + dt.timedelta(days=(u % 4) * 7)
        rows.append(f"u{u},{start},{start}")
        for d in (1, 3, 7, 14, 21, 30):
            if (u * d) % 5 != 0 and u % (1 + d // 10) == 0:
                rows.append(f"u{u},{start},{start + dt.timedelta(days=d)}")
    return "\n".join(rows)


def sample_funnel():
    rows = ["user_id,stage"]
    plan = {"visit": 100, "signup": 40, "activate": 22, "pay": 6}
    for i, (st, n) in enumerate(plan.items()):
        for u in range(n):
            rows.append(f"u{u},{st}")
    return "\n".join(rows)


def read(args, text_sample):
    if args.sample:
        return list(csv.DictReader(io.StringIO(text_sample)))
    with open(args.input, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def d(v):
    return dt.date.fromisoformat(v.strip()[:10])


def retention(a):
    rows = read(a, sample_events())
    cohort, active = {}, defaultdict(set)
    for r in rows:
        u = r[a.user_col]
        c = d(r[a.cohort_col])
        cohort[u] = min(cohort.get(u, c), c)
    for r in rows:
        u = r[a.user_col]
        n = (d(r[a.activity_col]) - cohort[u]).days
        if 0 <= n <= a.max_day:
            active[n].add(u)
    base = len(cohort)
    out = [{"day": n, "users": len(active[n]), "rate": round(len(active[n]) / base, 4)} for n in range(a.max_day + 1) if n in active or n == 0]
    if a.json:
        print(json.dumps({"base_users": base, "small_base": base < SMALL, "days": out}, indent=2))
    else:
        print(f"base {base} users" + ("  (small: rates are noise)" if base < SMALL else ""))
        print("day | users | retention")
        for o in out:
            print(f"{o['day']} | {o['users']} | {o['rate']:.1%}")
    return 0


def period(date, grain):
    if grain == "month":
        return date.year * 12 + date.month - 1
    mon = date - dt.timedelta(days=date.weekday())
    return mon.toordinal() // 7


def label(key, grain):
    if grain == "month":
        return f"{key // 12}-{key % 12 + 1:02d}"
    return (dt.date.fromordinal(key * 7 + 1) - dt.timedelta(days=dt.date.fromordinal(key * 7 + 1).weekday())).isoformat()


def cohort(a):
    rows = read(a, sample_events())
    first, act = {}, defaultdict(set)
    for r in rows:
        u = r[a.user_col]
        c = d(r[a.cohort_col])
        first[u] = min(first.get(u, c), c)
    for r in rows:
        u = r[a.user_col]
        age = period(d(r[a.activity_col]), a.grain) - period(first[u], a.grain)
        if 0 <= age <= a.max_age:
            act[(period(first[u], a.grain), age)].add(u)
    sizes = defaultdict(int)
    for u, c in first.items():
        sizes[period(c, a.grain)] += 1
    table = []
    for k in sorted(sizes):
        table.append({"cohort": label(k, a.grain), "size": sizes[k], "small": sizes[k] < SMALL,
                      "retention": [round(len(act[(k, g)]) / sizes[k], 3) for g in range(a.max_age + 1)]})
    if a.json:
        print(json.dumps({"grain": a.grain, "cohorts": table}, indent=2))
    else:
        print("cohort | size | " + " | ".join(f"{a.grain[0]}{g}" for g in range(a.max_age + 1)))
        for t in table:
            print(f"{t['cohort']} | {t['size']}{'*' if t['small'] else ''} | " + " | ".join(f"{x:.0%}" for x in t["retention"]))
        print("* small cohort (under 5): ignore its rates")
    return 0


def funnel(a):
    rows = read(a, sample_funnel())
    stages = [s.strip() for s in a.stages.split(",") if s.strip()] if a.stages else ["visit", "signup", "activate", "pay"]
    reached = {s: set() for s in stages}
    for r in rows:
        if r[a.stage_col] in reached:
            reached[r[a.stage_col]].add(r[a.user_col])
    counts, prev_set = [], None
    for s in stages:
        cur = reached[s] if not a.strict or prev_set is None else reached[s] & prev_set
        counts.append(cur)
        prev_set = cur
    out = []
    for i, s in enumerate(stages):
        n, first = len(counts[i]), len(counts[0])
        prev = len(counts[i - 1]) if i else n
        out.append({"stage": s, "users": n, "from_previous": round(n / prev, 4) if prev else None,
                    "from_first": round(n / first, 4) if first else None})
    if a.json:
        print(json.dumps({"strict": a.strict, "stages": out}, indent=2))
    else:
        print("stage | users | from previous | from first")
        for o in out:
            p = f"{o['from_previous']:.1%}" if o["from_previous"] is not None else "-"
            f = f"{o['from_first']:.1%}" if o["from_first"] is not None else "-"
            print(f"{o['stage']} | {o['users']} | {p} | {f}")
        worst = min(out[1:], key=lambda o: o["from_previous"] if o["from_previous"] is not None else 2, default=None)
        if worst:
            print(f"largest drop: into '{worst['stage']}' ({worst['from_previous']:.1%} of the previous stage); ask why before fixing")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Retention, cohort and funnel from event files.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("retention", retention), ("cohort", cohort), ("funnel", funnel)):
        p = sub.add_parser(name)
        p.add_argument("input", nargs="?")
        p.add_argument("--user-col", default="user_id")
        p.add_argument("--cohort-col", default="cohort_date")
        p.add_argument("--activity-col", default="activity_date")
        p.add_argument("--stage-col", default="stage")
        p.add_argument("--json", action="store_true")
        p.add_argument("--sample", action="store_true")
        if name == "retention":
            p.add_argument("--max-day", type=int, default=30)
        if name == "cohort":
            p.add_argument("--grain", choices=["week", "month"], default="week")
            p.add_argument("--max-age", type=int, default=8)
        if name == "funnel":
            p.add_argument("--stages", help="comma-separated, in order")
            p.add_argument("--strict", action="store_true")
        p.set_defaults(fn=fn)
    a = ap.parse_args()
    if not a.sample and not a.input:
        ap.error("give an input file or --sample")
    try:
        return a.fn(a)
    except (OSError, KeyError, ValueError) as e:
        print("error:", repr(e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
