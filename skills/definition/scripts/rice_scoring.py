#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Score a backlog with RICE, check how fragile the ranking is, and fill a capacity plan.

    python -I rice_scoring.py ITEMS.csv [--capacity 10] [--buffer 0.2] [--format text|json|csv]
    python -I rice_scoring.py --sample

CSV columns: name, reach, impact, confidence, effort (description is optional).
  reach       people or accounts affected per period (a number)
  impact      massive 3, high 2, medium 1, low 0.5, minimal 0.25 (or a number)
  confidence  high 100%, medium 80%, low 50% (or a number: 0-1 or 0-100)
  effort      xs 1, s 3, m 5, l 8, xl 13 person-months (or a number of person-months)
RICE = reach x impact x confidence / effort. Output: ranked list; value-versus-effort class
(quick win, big bet, fill-in, time sink); fragile items (rank moves 2 or more places when one
input moves one step); and periods filled in rank order up to capacity minus the buffer.
Treat scores as input to a conversation. Standard library only; no network; writes nothing.
"""
import argparse
import csv
import json
import sys

IMPACT = {"massive": 3, "high": 2, "medium": 1, "low": 0.5, "minimal": 0.25}
CONF = {"high": 1.0, "medium": 0.8, "low": 0.5}
EFFORT = {"xs": 1, "s": 3, "m": 5, "l": 8, "xl": 13}
SAMPLE = """name,reach,impact,confidence,effort
Guided first run,20000,massive,high,s
Better search,15000,high,high,m
Sign in with existing account,12000,high,medium,m
Reminders,10000,massive,medium,m
Theme option,8000,medium,high,s
Shared workspaces,4000,massive,low,xl
Report export,3000,medium,low,s
Rate limit notice,2000,low,high,xs
"""


def num(v, table, default, name):
    s = str(v).strip().lower()
    if s in table:
        return float(table[s])
    try:
        return float(s)
    except ValueError:
        print(f"warning: unknown {name} '{v}', using {default}", file=sys.stderr)
        return float(default)


def conf(v):
    x = num(v, CONF, 0.5, "confidence")
    return x / 100 if x > 1 else x


def score(it, **over):
    r, i, c, e = (over.get(k, it[k]) for k in ("reach", "impact", "conf", "effort"))
    return r * i * c / e if e else 0


def ladder(value, table):
    """Neighbours of a value on a named scale, used for one-step sensitivity."""
    vals = sorted(set(table.values()))
    k = min(range(len(vals)), key=lambda j: abs(vals[j] - value))
    return [vals[j] for j in (k - 1, k + 1) if 0 <= j < len(vals)]


def rank(items, **perturb):
    sc = {it["name"]: score(it, **perturb.get(it["name"], {})) for it in items}
    order = sorted(sc, key=sc.get, reverse=True)
    return {n: i + 1 for i, n in enumerate(order)}


def main():
    ap = argparse.ArgumentParser(description="RICE scoring with sensitivity and a capacity plan.")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--capacity", type=float, default=10, help="person-months per period (default 10)")
    ap.add_argument("--buffer", type=float, default=0.2, help="share of capacity kept free (default 0.2)")
    ap.add_argument("--format", choices=["text", "json", "csv"], default="text")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        rows = list(csv.DictReader(SAMPLE.splitlines()))
    elif a.csv:
        try:
            with open(a.csv, encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
        except OSError as e:
            print("error:", e, file=sys.stderr)
            return 2
    else:
        ap.error("give a CSV or --sample")
    need = {"name", "reach", "impact", "confidence", "effort"}
    if not rows or need - set(rows[0]):
        print("error: columns needed:", ", ".join(sorted(need)), file=sys.stderr)
        return 2
    items = [{"name": r["name"].strip(), "reach": num(r["reach"], {}, 0, "reach"),
              "impact": num(r["impact"], IMPACT, 1, "impact"), "conf": conf(r["confidence"]),
              "effort": num(r["effort"], EFFORT, 5, "effort")} for r in rows]
    for it in items:
        it["rice"] = round(score(it), 2)
    items.sort(key=lambda x: x["rice"], reverse=True)
    base = rank(items)
    med_rice = sorted(i["rice"] for i in items)[len(items) // 2]
    for it in items:
        high_value = it["rice"] >= med_rice
        low_effort = it["effort"] <= 3
        it["class"] = ("quick win" if high_value and low_effort else "big bet" if high_value else
                       "fill-in" if low_effort else "time sink")
        worst = 0
        for key, table in (("impact", IMPACT), ("conf", CONF), ("effort", EFFORT)):
            for alt in ladder(it[key], table):
                moved = abs(rank(items, **{it["name"]: {key: alt}})[it["name"]] - base[it["name"]])
                worst = max(worst, moved)
        it["fragile"] = worst >= 2
    usable = a.capacity * (1 - a.buffer)
    periods, cur, used = [], [], 0.0
    for it in items:
        if used + it["effort"] > usable and cur:
            periods.append((cur, used))
            cur, used = [], 0.0
        cur.append(it)
        used += it["effort"]
    if cur:
        periods.append((cur, used))
    if a.format == "json":
        print(json.dumps({"items": items, "periods": [{"items": [i["name"] for i in p], "effort": u} for p, u in periods]}, indent=2))
        return 0
    if a.format == "csv":
        w = csv.writer(sys.stdout)
        w.writerow(["rank", "name", "rice", "class", "fragile"])
        for i, it in enumerate(items, 1):
            w.writerow([i, it["name"], it["rice"], it["class"], it["fragile"]])
        return 0
    print("rank | RICE | class | fragile | name (reach x impact x confidence / effort)")
    for i, it in enumerate(items, 1):
        print(f"{i} | {it['rice']} | {it['class']} | {'yes' if it['fragile'] else 'no'} | {it['name']} "
              f"({it['reach']:g} x {it['impact']:g} x {it['conf']:.2f} / {it['effort']:g})")
    print(f"\nCapacity {a.capacity:g} person-months, {a.buffer:.0%} buffer, usable {usable:g}")
    for n, (p, u) in enumerate(periods, 1):
        print(f"  period {n} ({u:g}): " + ", ".join(i["name"] for i in p))
    print("\nFragile items change rank by 2 or more places if one input moves one step: confirm those estimates first.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
