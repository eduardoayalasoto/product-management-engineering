#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Score project health across five weighted dimensions and compare it with the reported status.

    python -I project_health.py INPUT.json [--as-of YYYY-MM-DD] [--format text|json]
    python -I project_health.py --sample > projects.json

Dimensions and weights: timeline 25%, budget 25%, scope 20%, quality 20%, risk 10%.
Each dimension scores 0-100 (green zone 90-100, amber 60-89, red below 60).
RAG rule: green when composite > 80 and every dimension > 60; red when composite < 60
or any dimension < 40; amber otherwise. Intervention level from the composite:
<= 30 immediate, <= 50 urgent, <= 70 monitor. When a project carries a reported_rag,
the script flags "watermelon" projects (reported green, derived amber or red).
Exit 1 when any project is red or a watermelon. Writes nothing.
Standard library only; no network.
"""
import argparse
import json
import sys
from datetime import date

WEIGHTS = {"timeline": 0.25, "budget": 0.25, "scope": 0.20, "quality": 0.20, "risk": 0.10}
PRIORITY = {"critical": 1.5, "high": 1.2, "medium": 1.0, "low": 0.8}
# lower-is-better: (green_max, amber_max, red_max); higher-is-better: (green_min, amber_min)
LOWER = {"timeline": (0.05, 0.15, 1.0), "budget": (0.05, 0.15, 1.0), "risk": (15.0, 25.0, 100.0)}
HIGHER = {"scope": (0.90, 0.75), "quality": (0.95, 0.85)}

SAMPLE = {"projects": [
    {"id": "P1", "name": "Alpha", "priority": "high", "status": "active",
     "planned_start": "2026-01-05", "planned_end": "2026-06-30", "forecast_end": "2026-07-20",
     "budget_planned": 100000, "budget_forecast": 104000,
     "features_planned": 20, "features_added": 2, "features_descoped": 1, "features_completed": 14,
     "defects_total": 20, "defects_resolved": 17, "defects_critical": 1, "test_coverage": 0.82,
     "risk_score": 14, "reported_rag": "green"},
    {"id": "P2", "name": "Beta", "priority": "critical", "status": "active",
     "planned_start": "2026-02-02", "planned_end": "2026-05-29", "forecast_end": "2026-08-14",
     "budget_planned": 80000, "budget_forecast": 101000,
     "features_planned": 12, "features_added": 3, "features_descoped": 0, "features_completed": 5,
     "defects_total": 15, "defects_resolved": 8, "defects_critical": 3, "test_coverage": 0.55,
     "risk_score": 32, "reported_rag": "green"},
]}


def parse_date(value):
    try:
        return date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def timeline_variance(p, as_of):
    start, end = parse_date(p.get("planned_start")), parse_date(p.get("planned_end"))
    if not start or not end or (end - start).days <= 0:
        return 0.0
    if str(p.get("status", "")).lower() in ("completed", "closed", "cancelled"):
        return 0.0
    ref = parse_date(p.get("forecast_end")) or as_of
    planned = (end - start).days
    return min(max(0, (ref - start).days - planned) / planned, 1.0)


def budget_variance(p):
    plan = float(p.get("budget_planned") or 0)
    if plan <= 0:
        return 0.0
    cost = float(p.get("budget_forecast") or p.get("budget_spent") or 0)
    return min(max(0.0, cost - plan) / plan, 1.0)


def scope_completion(p):
    planned = p.get("features_planned", 0)
    if planned <= 0:
        return 1.0
    effective = planned + p.get("features_added", 0) - p.get("features_descoped", 0)
    return 1.0 if effective <= 0 else min(p.get("features_completed", 0) / effective, 1.0)


def quality_score(p):
    total = p.get("defects_total", 0)
    if total == 0:
        defect = 1.0
    else:
        resolved = p.get("defects_resolved", 0) / total
        defect = resolved * (1 - 0.5 * p.get("defects_critical", 0) / total)
    cov = max(0.0, min(1.0, float(p.get("test_coverage", 0))))
    return max(0.0, min(1.0, defect * 0.7 + cov * 0.3))


def score_lower(v, g, a, r):
    if v <= g:
        return 90 + int((1 - v / g) * 10)
    if v <= a:
        return 60 + int((1 - (v - g) / (a - g)) * 30)
    return max(10, 60 - int(min((v - a) / (r - a), 1.0) * 50))


def score_higher(v, g, a):
    if v >= g:
        return 90 + int((v - g) / (1 - g) * 10)
    if v >= a:
        return 60 + int((v - a) / (g - a) * 30)
    return max(10, int(v / a * 60))


def assess(p, as_of):
    raw = {"timeline": timeline_variance(p, as_of), "budget": budget_variance(p),
           "scope": scope_completion(p), "quality": quality_score(p),
           "risk": min(float(p.get("risk_score", 0)), 100.0)}
    dims = {}
    for k, v in raw.items():
        s = score_lower(v, *LOWER[k]) if k in LOWER else score_higher(v, *HIGHER[k])
        dims[k] = {"raw": round(v, 3), "score": s}
    comp = sum(dims[k]["score"] * w for k, w in WEIGHTS.items())
    low = min(x["score"] for x in dims.values())
    if comp > 80 and low > 60:
        rag = "green"
    elif comp < 60 or low < 40:
        rag = "red"
    else:
        rag = "amber"
    level = "immediate" if comp <= 30 else "urgent" if comp <= 50 else "monitor" if comp <= 70 else "none"
    reported = str(p.get("reported_rag", "")).lower()
    order = {"green": 0, "amber": 1, "red": 2}
    prio = PRIORITY.get(str(p.get("priority", "medium")).lower(), 1.0)
    return {"id": p.get("id", "?"), "name": p.get("name", ""), "priority": p.get("priority", "medium"),
            "composite": round(comp, 1), "priority_adjusted": round(comp * prio, 1),
            "rag": rag, "intervention": level, "reported_rag": reported or None,
            "watermelon": bool(reported in order and order[rag] > order[reported]),
            "dimensions": dims,
            "weak_dimensions": [k for k, x in dims.items() if x["score"] < 60]}


def portfolio(results):
    n = max(len(results), 1)
    pct = {c: 100.0 * sum(r["rag"] == c for r in results) / n for c in ("green", "amber", "red")}
    if pct["red"] > 30:
        grade = "critical"
    elif pct["red"] > 15 or pct["amber"] > 50:
        grade = "concerning"
    elif pct["green"] > 60:
        grade = "healthy"
    else:
        grade = "moderate"
    return {"rag_percent": {k: round(v, 1) for k, v in pct.items()}, "grade": grade}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("input", nargs="?")
    ap.add_argument("--as-of", help="date used when a project has no forecast_end (default: today)")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--sample", action="store_true", help="print a sample input and exit")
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
    as_of = (parse_date(a.as_of) if a.as_of else None) or date.today()
    results = sorted((assess(p, as_of) for p in data.get("projects", [])), key=lambda r: r["composite"])
    out = {"as_of": str(as_of), "portfolio": portfolio(results), "projects": results}
    if a.format == "json":
        print(json.dumps(out, indent=2))
    else:
        print(f"As of {as_of} | portfolio grade: {out['portfolio']['grade']} | RAG %: {out['portfolio']['rag_percent']}")
        for r in results:
            flag = f"  WATERMELON (reported {r['reported_rag']})" if r["watermelon"] else ""
            print(f"- {r['id']} {r['name']}: {r['composite']} {r['rag'].upper()} intervention={r['intervention']}{flag}")
            print("    " + ", ".join(f"{k}={v['score']}" for k, v in r["dimensions"].items()))
    return 1 if any(r["rag"] == "red" or r["watermelon"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
