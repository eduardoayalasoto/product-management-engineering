#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Compute flow measures from a task export and, optionally, forecast completion as a range.

    python -I flow_metrics.py ITEMS.json [--as-of YYYY-MM-DD] [--sle-days N] [--forecast N] [--seed N]
    python -I flow_metrics.py --sample > items.json

Input: a JSON list (or {"items": [...]}) of tasks with id, title, status, created,
optional started, optional resolved (dates, YYYY-MM-DD or ISO timestamps). A task is done
when its status is done, closed, resolved or released; it is in progress when it is not
done and its status is not to do, todo, open, backlog or new.

Output: counts (total, done, in progress); cycle time p50, p85, p95 in days (from started
when present, otherwise from created, and the basis is printed); throughput per week;
service level expectation (default p85 cycle time) with the share of finished items inside
it; age of every unfinished started item, with an alert when older than p85; and with
--forecast N a seeded Monte Carlo of how many weeks N items need (p50, p70, p85, p95).
The forecast is refused with fewer than 10 finished items across fewer than 4 observed
weeks. As-of defaults to the newest date in the data, never the clock. Exit 3 when the
forecast was refused. Standard library only; no network.
"""
import argparse
import json
import math
import random
import sys
from datetime import date

DONE = {"done", "closed", "resolved", "released"}
IDLE = {"to do", "todo", "open", "backlog", "new", "created"}

SAMPLE = [
    {"id": "T1", "title": "Data model", "status": "Done", "created": "2026-03-02", "started": "2026-03-03", "resolved": "2026-03-09"},
    {"id": "T2", "title": "Import job", "status": "Done", "created": "2026-03-02", "started": "2026-03-10", "resolved": "2026-03-20"},
    {"id": "T3", "title": "Report page", "status": "Done", "created": "2026-03-09", "started": "2026-03-16", "resolved": "2026-03-27"},
    {"id": "T4", "title": "Access rules", "status": "Done", "created": "2026-03-09", "started": "2026-03-23", "resolved": "2026-04-03"},
    {"id": "T5", "title": "Audit log", "status": "Done", "created": "2026-03-16", "started": "2026-03-30", "resolved": "2026-04-08"},
    {"id": "T6", "title": "Export", "status": "Done", "created": "2026-03-16", "started": "2026-04-06", "resolved": "2026-04-17"},
    {"id": "T7", "title": "Alerts", "status": "Done", "created": "2026-03-23", "started": "2026-04-06", "resolved": "2026-04-22"},
    {"id": "T8", "title": "Search", "status": "Done", "created": "2026-03-23", "started": "2026-04-13", "resolved": "2026-04-24"},
    {"id": "T9", "title": "Help pages", "status": "Done", "created": "2026-03-30", "started": "2026-04-20", "resolved": "2026-05-01"},
    {"id": "T10", "title": "Backups", "status": "Done", "created": "2026-03-30", "started": "2026-04-27", "resolved": "2026-05-06"},
    {"id": "T11", "title": "Dashboards", "status": "Done", "created": "2026-04-06", "started": "2026-04-27", "resolved": "2026-05-13"},
    {"id": "T12", "title": "Migration", "status": "In Progress", "created": "2026-04-13", "started": "2026-04-20"},
    {"id": "T13", "title": "Training", "status": "In Progress", "created": "2026-05-04", "started": "2026-05-11"},
    {"id": "T14", "title": "Cutover plan", "status": "To Do", "created": "2026-05-04"},
]


def parse_date(v):
    if not v:
        return None
    try:
        return date.fromisoformat(str(v)[:10])
    except ValueError:
        return None


def pct(sorted_vals, q):
    if not sorted_vals:
        return None
    return sorted_vals[max(1, math.ceil(q / 100 * len(sorted_vals))) - 1]


def normalise(raw):
    rows = raw.get("items", []) if isinstance(raw, dict) else raw
    out = []
    for r in rows:
        st = str(r.get("status", "")).strip().lower()
        created = parse_date(r.get("created"))
        if not created:
            continue
        out.append({"id": r.get("id", "?"), "title": str(r.get("title", ""))[:60], "done": st in DONE,
                    "active": st not in DONE and st not in IDLE, "created": created,
                    "started": parse_date(r.get("started")), "resolved": parse_date(r.get("resolved"))})
    return out


def report(items, as_of, sle_days, forecast, seed):
    done = [i for i in items if i["done"] and i["resolved"]]
    wip = [i for i in items if i["active"]]
    cycles = sorted(max((i["resolved"] - (i["started"] or i["created"])).days, 0) for i in done)
    p50, p85, p95 = (pct(cycles, q) for q in (50, 85, 95))
    weekly = []
    if done:
        first = min(i["resolved"] for i in done)
        n = max((as_of - first).days // 7 + 1, 1)
        weekly = [0] * n
        for i in done:
            weekly[min((i["resolved"] - first).days // 7, n - 1)] += 1
    span = max((as_of - min(i["created"] for i in items)).days, 7) if items else 7
    sle = sle_days or p85
    conf = round(100 * sum(c <= sle for c in cycles) / len(cycles), 1) if cycles and sle is not None else None
    ages = sorted(({"id": i["id"], "title": i["title"], "age_days": (as_of - (i["started"] or i["created"])).days}
                   for i in wip), key=lambda a: -a["age_days"])
    out = {"as_of": str(as_of), "counts": {"total": len(items), "done": len(done), "in_progress": len(wip)},
           "cycle_time_days": {"p50": p50, "p85": p85, "p95": p95,
                               "basis": "started to resolved when started exists, otherwise created to resolved"},
           "throughput_per_week": round(len(done) / max(span / 7.0, 1.0), 2),
           "sle": {"days": sle, "inside_pct": conf},
           "work_item_age": ages, "aging_alerts": [x for x in ages if p85 is not None and x["age_days"] > p85],
           "warnings": []}
    if len(done) < 10:
        out["warnings"].append(f"only {len(done)} finished items: percentiles are low confidence below 10")
    if forecast:
        if len(weekly) < 4 or len(done) < 10:
            out["warnings"].append("forecast refused: needs at least 10 finished items over at least 4 observed weeks")
        else:
            rng, trials = random.Random(seed), []
            for _ in range(10000):
                left, wk = forecast, 0
                while left > 0 and wk < 520:
                    left -= rng.choice(weekly)
                    wk += 1
                trials.append(wk)
            trials.sort()
            out["forecast"] = {"items": forecast, "weeks": {f"p{q}": pct(trials, q) for q in (50, 70, 85, 95)},
                               "method": "Monte Carlo over weekly throughput history, 10000 trials, seeded"}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("input", nargs="?")
    ap.add_argument("--as-of")
    ap.add_argument("--sle-days", type=int)
    ap.add_argument("--forecast", type=int, metavar="N")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not a.input:
        ap.error("ITEMS.json is required (or use --sample)")
    try:
        with open(a.input, encoding="utf-8") as fh:
            items = normalise(json.load(fh))
    except (OSError, ValueError, AttributeError) as exc:
        print(f"cannot read input: {exc}", file=sys.stderr)
        return 2
    if not items:
        print("no usable items", file=sys.stderr)
        return 2
    newest = max(d for i in items for d in (i["created"], i["started"], i["resolved"]) if d)
    as_of = parse_date(a.as_of) or newest
    out = report(items, as_of, a.sle_days, a.forecast, a.seed)
    print(json.dumps(out, indent=2))
    return 3 if a.forecast and "forecast" not in out else 0


if __name__ == "__main__":
    sys.exit(main())
