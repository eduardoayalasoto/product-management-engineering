#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Compare team capacity with the work planned: utilization bands, effective hours, gaps and what-if.

    python -I capacity_plan.py INPUT.json [--format text|json]
    python -I capacity_plan.py --sample > capacity.json

Input: "people" (id, role, skills[], hours_per_week default 40, utilization 0-1, optional
skill_levels {skill: 0-1}), "work" (id, name, estimated_hours, complexity, start, end
YYYY-MM-DD, required_skills[], allocated_hours_per_week), optional "scenarios"
[{"name", "add_people": [...], "remove_people": [ids]}].

Effective hours = weekly hours x (1 - overhead); overhead is 47% in total (meetings 15%,
learning 5%, administration 10%, context switching 5%, time off 12%); override with
"overhead" in the input. Complexity multiplies the estimate: simple 1.0, moderate 1.2,
complex 1.5, very_complex 2.0. Utilization bands: below 60% under-used, 60-85% target,
85-95% over-used, above 95% critical. Gap = required hours per week - allocated hours per
week. Exit 1 when anyone is critical or any work has a positive gap. Standard library
only; no network.
"""
import argparse
import json
import sys
from datetime import date

OVERHEAD = {"meetings": 0.15, "learning": 0.05, "administration": 0.10, "context_switching": 0.05, "time_off": 0.12}
COMPLEXITY = {"simple": 1.0, "moderate": 1.2, "complex": 1.5, "very_complex": 2.0}

SAMPLE = {
    "people": [
        {"id": "a", "role": "engineer", "skills": ["backend", "data"], "hours_per_week": 40, "utilization": 0.55},
        {"id": "b", "role": "engineer", "skills": ["backend"], "hours_per_week": 40, "utilization": 0.97},
        {"id": "c", "role": "analyst", "skills": ["data"], "hours_per_week": 30, "utilization": 0.80},
    ],
    "work": [
        {"id": "W1", "name": "Pipeline", "estimated_hours": 400, "complexity": "moderate",
         "start": "2026-03-02", "end": "2026-05-29", "required_skills": ["backend", "data"],
         "allocated_hours_per_week": 20},
    ],
    "scenarios": [{"name": "add one engineer", "add_people": [
        {"id": "d", "role": "engineer", "skills": ["backend", "data"], "hours_per_week": 40, "utilization": 0.0}]}],
}


def band(u):
    return "under_used" if u < 0.60 else "target" if u <= 0.85 else "over_used" if u <= 0.95 else "critical"


def effective(p, overhead):
    eff = float(p.get("hours_per_week", 40)) * (1 - sum(overhead.values()))
    return round(eff, 1), round(eff * (1 - float(p.get("utilization", 0))), 1)


def people_report(people, overhead):
    rows = []
    for p in people:
        eff, free = effective(p, overhead)
        u = float(p.get("utilization", 0))
        rows.append({"id": p["id"], "role": p.get("role"), "utilization": u, "band": band(u),
                     "effective_hours_week": eff, "free_hours_week": free})
    return rows


def work_report(work):
    rows = []
    for w in work:
        try:
            weeks = (date.fromisoformat(w["end"]) - date.fromisoformat(w["start"])).days / 7
        except (KeyError, ValueError):
            weeks = 0
        adj = float(w.get("estimated_hours", 0)) * COMPLEXITY.get(w.get("complexity", "simple"), 1.0)
        need = adj / weeks if weeks > 0 else adj
        gap = need - float(w.get("allocated_hours_per_week", 0))
        rows.append({"id": w.get("id"), "name": w.get("name"), "adjusted_hours": round(adj, 1),
                     "required_hours_week": round(need, 1), "gap_hours_week": round(gap, 1)})
    return rows


def suggestions(people, work, overhead):
    out = []
    pool = [p for p in people if float(p.get("utilization", 0)) < 0.60]
    for w, wr in zip(work, work_report(work)):
        if wr["gap_hours_week"] > 0:
            need = set(w.get("required_skills", []))
            fit = []
            for p in pool:
                have = set(p.get("skills", []))
                if need and have & need:
                    fit.append((len(have & need) / len(need), effective(p, overhead)[1], p["id"]))
            fit.sort(reverse=True)
            out.append({"work": w["id"], "gap_hours_week": wr["gap_hours_week"],
                        "candidates": [{"id": f[2], "skill_match": round(f[0], 2), "free_hours_week": f[1]} for f in fit[:3]]})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("input", nargs="?")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not a.input:
        ap.error("INPUT.json is required (or use --sample)")
    try:
        with open(a.input, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        print(f"cannot read input: {exc}", file=sys.stderr)
        return 2
    overhead = data.get("overhead", OVERHEAD)
    people, work = data.get("people", []), data.get("work", [])
    pr, wr = people_report(people, overhead), work_report(work)
    out = {"people": pr, "work": wr, "suggestions": suggestions(people, work, overhead), "scenarios": []}
    for sc in data.get("scenarios", []):
        ppl = [p for p in people if p["id"] not in sc.get("remove_people", [])] + sc.get("add_people", [])
        free = sum(effective(p, overhead)[1] for p in ppl)
        need = sum(max(x["gap_hours_week"], 0) for x in wr)
        out["scenarios"].append({"name": sc.get("name"), "free_hours_week": round(free, 1),
                                 "open_gap_hours_week": round(need, 1), "covers_gap": free >= need})
    if a.format == "json":
        print(json.dumps(out, indent=2))
    else:
        for p in pr:
            print(f"{p['id']} ({p['role']}): {p['utilization']:.0%} {p['band']}, free {p['free_hours_week']} h/week")
        for w in wr:
            print(f"{w['id']} {w['name']}: needs {w['required_hours_week']} h/week, gap {w['gap_hours_week']}")
        for s in out["suggestions"]:
            print(f"Gap on {s['work']}: candidates {s['candidates']}")
        for s in out["scenarios"]:
            print(f"Scenario '{s['name']}': free {s['free_hours_week']} vs gap {s['open_gap_hours_week']} -> covers: {s['covers_gap']}")
    bad = any(p["band"] == "critical" for p in pr) or any(w["gap_hours_week"] > 0 for w in wr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
