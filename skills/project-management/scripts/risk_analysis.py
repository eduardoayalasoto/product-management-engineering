#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Quantify a risk list: weighted scores, matrix, expected monetary value, correlation and schedule percentiles.

    python -I risk_analysis.py INPUT.json [--format text|json] [--seed N] [--trials N]
    python -I risk_analysis.py --sample > risks.json

Input keys: "risks" (id, title, category, probability 1-5, impact 1-5, status, owner,
mitigation, financial_impact or scenarios [{"probability": 0-1, "cost": n}],
next_review YYYY-MM-DD), optional "correlations" [[id_a, id_b, coefficient]], optional
"schedule_tasks" [{"name", "optimistic", "likely", "pessimistic"}] (a chain of tasks).

Outputs: weighted score = P x I x category weight (technical 1.2, resource 1.1,
schedule 1.0, business 1.3, financial 1.4, regulatory 1.5, external 1.0); level
(<= 8 low, <= 15 medium, <= 20 high, above critical); response band (above 18 avoid,
12-18 mitigate, 8-12 transfer, below 8 accept); EMV per risk and in total; portfolio
exposure sqrt(sum r^2 + 2 sum c*ri*rj); three-point expected value and deviation per
task; seeded Monte Carlo P50, P80, P95 of the chain. Exit 1 when an open risk has no
owner or mitigation, or an open risk is above 18. Standard library only; no network.
"""
import argparse
import json
import math
import random
import sys
from datetime import date

WEIGHT = {"technical": 1.2, "resource": 1.1, "schedule": 1.0, "business": 1.3,
          "financial": 1.4, "regulatory": 1.5, "external": 1.0}
OPEN = {"open", "identified", "monitoring", "mitigating"}

SAMPLE = {
    "risks": [
        {"id": "R1", "title": "Vendor interface fails", "category": "technical", "probability": 4, "impact": 5,
         "status": "open", "owner": "tech lead", "mitigation": "build a stub and test early",
         "scenarios": [{"probability": 0.6, "cost": 50}, {"probability": 0.3, "cost": 200}, {"probability": 0.1, "cost": 500}],
         "next_review": "2026-01-15"},
        {"id": "R2", "title": "Key person leaves", "category": "resource", "probability": 2, "impact": 4,
         "status": "open", "owner": "", "mitigation": "", "financial_impact": 80},
        {"id": "R3", "title": "Budget cut", "category": "financial", "probability": 3, "impact": 3,
         "status": "mitigating", "owner": "sponsor", "mitigation": "phase the scope", "financial_impact": 120},
    ],
    "correlations": [["R1", "R3", 0.4]],
    "schedule_tasks": [
        {"name": "Design", "optimistic": 10, "likely": 15, "pessimistic": 30},
        {"name": "Build", "optimistic": 30, "likely": 45, "pessimistic": 90},
        {"name": "Test", "optimistic": 10, "likely": 15, "pessimistic": 35},
    ],
}


def level(score):
    return "low" if score <= 8 else "medium" if score <= 15 else "high" if score <= 20 else "critical"


def band(score):
    return "avoid" if score > 18 else "mitigate" if score >= 12 else "transfer" if score >= 8 else "accept"


def emv(r):
    if r.get("scenarios"):
        return sum(float(s["probability"]) * float(s["cost"]) for s in r["scenarios"])
    prob = {1: 0.05, 2: 0.2, 3: 0.45, 4: 0.75, 5: 0.93}[max(1, min(5, int(r.get("probability", 3))))]
    return prob * float(r.get("financial_impact", 0))


def analyse_risks(data, today):
    rows, problems = [], []
    for r in data.get("risks", []):
        p = max(1, min(5, int(r.get("probability", 3))))
        i = max(1, min(5, int(r.get("impact", 3))))
        score = p * i * WEIGHT.get(str(r.get("category", "technical")).lower(), 1.0)
        is_open = str(r.get("status", "open")).lower() in OPEN
        row = {"id": r.get("id"), "title": r.get("title"), "score": round(score, 1), "level": level(score),
               "response": band(score), "emv": round(emv(r), 1), "open": is_open}
        if is_open:
            if not str(r.get("owner", "")).strip():
                problems.append(f"{row['id']}: open risk without an owner")
            if not str(r.get("mitigation", "")).strip():
                problems.append(f"{row['id']}: open risk without a mitigation")
            nr = r.get("next_review")
            try:
                if nr and date.fromisoformat(nr) < today:
                    problems.append(f"{row['id']}: review date {nr} is in the past")
            except ValueError:
                problems.append(f"{row['id']}: bad review date {nr}")
            if score > 18:
                problems.append(f"{row['id']}: score {score:.1f} is above 18 (avoid band): escalate to the sponsor")
        rows.append(row)
    matrix = {}
    for r in data.get("risks", []):
        if str(r.get("status", "open")).lower() in OPEN:
            matrix.setdefault((r.get("probability", 3), r.get("impact", 3)), []).append(r.get("id"))
    return rows, matrix, problems


def portfolio_exposure(rows, corr):
    vals = {r["id"]: r["emv"] for r in rows if r["open"]}
    sq = sum(v * v for v in vals.values())
    cross = sum(2 * float(c) * vals[a] * vals[b] for a, b, c in corr if a in vals and b in vals)
    return math.sqrt(max(sq + cross, 0.0))


def schedule(tasks, seed, trials):
    per_task = []
    for t in tasks:
        o, m, p = float(t["optimistic"]), float(t["likely"]), float(t["pessimistic"])
        per_task.append({"name": t.get("name"), "expected": round((o + 4 * m + p) / 6, 1),
                         "std_dev": round((p - o) / 6, 1)})
    rng = random.Random(seed)
    totals = sorted(sum(rng.triangular(float(t["optimistic"]), float(t["pessimistic"]), float(t["likely"]))
                        for t in tasks) for _ in range(trials))
    pick = lambda q: round(totals[min(trials - 1, int(q * trials))], 1)
    p50, p80, p95 = pick(0.5), pick(0.8), pick(0.95)
    return {"tasks": per_task, "p50": p50, "p80": p80, "p95": p95,
            "buffer_p80_over_p50_pct": round(100 * (p80 - p50) / p50, 1) if p50 else None,
            "note": "commit at P80, plan at P50, treat P95 as the tail"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("input", nargs="?")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--trials", type=int, default=10000)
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
    rows, matrix, problems = analyse_risks(data, date.today())
    out = {"risks": rows, "total_emv": round(sum(r["emv"] for r in rows if r["open"]), 1),
           "portfolio_exposure": round(portfolio_exposure(rows, data.get("correlations", [])), 1),
           "matrix_cells": {f"P{k[0]}xI{k[1]}": v for k, v in sorted(matrix.items())},
           "problems": problems}
    if data.get("schedule_tasks"):
        out["schedule"] = schedule(data["schedule_tasks"], a.seed, a.trials)
    if a.format == "json":
        print(json.dumps(out, indent=2))
    else:
        for r in sorted(rows, key=lambda x: -x["score"]):
            print(f"{r['id']} score={r['score']} {r['level']} -> {r['response']} EMV={r['emv']} {'open' if r['open'] else 'closed'}")
        print(f"Total EMV (open): {out['total_emv']} | correlated exposure: {out['portfolio_exposure']}")
        if "schedule" in out:
            s = out["schedule"]
            print(f"Schedule P50={s['p50']} P80={s['p80']} P95={s['p95']} (buffer {s['buffer_p80_over_p50_pct']}%)")
        for pr in problems:
            print("PROBLEM:", pr)
    return 1 if problems and any(("owner" in x or "mitigation" in x or "above 18" in x) for x in problems) else 0


if __name__ == "__main__":
    sys.exit(main())
