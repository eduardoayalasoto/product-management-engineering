#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Check an objectives-and-key-results cascade for alignment and writing quality.

    python -I okr_alignment.py CASCADE.json [--json]
    python -I okr_alignment.py --sample

Input: {"levels": [ {"name": "company", "objectives": [OBJ, ...]}, {"name": "product", ...}, {"name": "team", ...} ]}
  OBJ = {"id": "CO-1", "title": "...", "owner": "role", "parent": "CO-1" (levels below the first),
         "team": "name" (lowest level), "krs": [{"title": "...", "baseline": 70, "target": 85}]}
Scores (0-100, weights in brackets): vertical [40] share of lower-level objectives whose parent exists
one level up; horizontal [20] share of lowest-level objectives not duplicating another team's objective;
coverage [20] share of top-level objectives with at least one child; balance [20] evenness of objective
counts across teams. Overall 80 and above is good; below 60 needs restructuring.
Lint: 3-5 objectives per level, 3-5 key results per objective, baseline and target present, an owner on
every objective, no key result phrased as a task. Exit 0 when overall >= 60 and no lint, else 2; 3 unreadable.
Standard library only; no network; writes nothing.
"""
import argparse
import json
import re
import sys
from statistics import mean, pstdev

TASK = re.compile(r"^\s*(launch|build|ship|deliver|implement|create|complete|finish|write|set up)\b", re.I)
SAMPLE = {"levels": [
    {"name": "company", "objectives": [
        {"id": "CO-1", "title": "Create lasting value for customers", "owner": "leadership", "krs": [
            {"title": "Retention", "baseline": 70, "target": 85}, {"title": "Satisfaction score", "baseline": 40, "target": 55},
            {"title": "Churn rate", "baseline": 6, "target": 4}]},
        {"id": "CO-2", "title": "Grow in new segments", "owner": "leadership", "krs": [
            {"title": "Active accounts", "baseline": 100, "target": 150}, {"title": "Launch the partner program", "baseline": 0, "target": 1},
            {"title": "Activation rate", "baseline": 30, "target": 45}]},
        {"id": "CO-3", "title": "Improve delivery efficiency", "owner": "leadership", "krs": [
            {"title": "Cycle time (days)", "baseline": 12, "target": 8}, {"title": "On-time delivery", "baseline": 80, "target": 95},
            {"title": "Team satisfaction", "baseline": 35, "target": 50}]}]},
    {"name": "product", "objectives": [
        {"id": "PO-1", "parent": "CO-1", "title": "Build habits that keep people coming back", "owner": "product", "krs": [
            {"title": "Week-4 retention", "baseline": 22, "target": 30}, {"title": "Weekly return rate", "baseline": 40, "target": 50},
            {"title": "Feature adoption", "baseline": 20, "target": 35}]},
        {"id": "PO-2", "parent": "CO-2", "title": "Make the first week effortless", "owner": "product", "krs": [
            {"title": "Activation rate", "baseline": 30, "target": 45}, {"title": "Time to first value (min)", "baseline": 60, "target": 20},
            {"title": "Onboarding completion", "baseline": 50, "target": 70}]},
        {"id": "PO-3", "parent": "CO-9", "title": "Speed up releases", "owner": "product", "krs": [
            {"title": "Cycle time (days)", "baseline": 12, "target": 8}, {"title": "Release frequency", "baseline": 2, "target": 4},
            {"title": "Change failure rate", "baseline": 15, "target": 8}]}]},
    {"name": "team", "objectives": [
        {"id": "T-1", "parent": "PO-1", "team": "Growth", "title": "Lift week-4 retention", "owner": "growth lead", "krs": [
            {"title": "Week-4 retention", "baseline": 22, "target": 26}, {"title": "Reminder opt-in", "baseline": 10, "target": 30},
            {"title": "Digest open rate", "baseline": 15, "target": 25}]},
        {"id": "T-2", "parent": "PO-2", "team": "Data", "title": "Measure the first week", "owner": "data lead", "krs": [
            {"title": "Funnel coverage of events", "baseline": 40, "target": 95}, {"title": "Dashboard freshness (h)", "baseline": 48, "target": 6},
            {"title": "Metric definitions agreed", "baseline": 3, "target": 12}]},
        {"id": "T-3", "parent": "PO-3", "team": "Platform", "title": "Speed up releases", "owner": "platform lead", "krs": [
            {"title": "Pipeline duration (min)", "baseline": 45, "target": 20}, {"title": "Failed deploys", "baseline": 15, "target": 8},
            {"title": "Manual steps", "baseline": 9, "target": 2}]}]}]}


def norm(t):
    return re.sub(r"\W+", " ", t.lower()).strip()


def analyze(data):
    levels = data["levels"]
    lint = []
    for lv in levels:
        n = len(lv["objectives"])
        if not 3 <= n <= 5:
            lint.append(f"{lv['name']}: {n} objectives (aim for 3-5)")
        for o in lv["objectives"]:
            krs = o.get("krs", [])
            if not o.get("owner"):
                lint.append(f"{o['id']}: no owner")
            if not 3 <= len(krs) <= 5:
                lint.append(f"{o['id']}: {len(krs)} key results (aim for 3-5)")
            for k in krs:
                if k.get("baseline") is None or k.get("target") is None:
                    lint.append(f"{o['id']}: key result '{k.get('title', '?')}' lacks baseline or target")
                if TASK.match(k.get("title", "")):
                    lint.append(f"{o['id']}: key result '{k['title']}' reads as a task, not an outcome")
    linked = total = 0
    for up, lv in zip(levels, levels[1:]):
        ids = {o["id"] for o in up["objectives"]}
        for o in lv["objectives"]:
            total += 1
            if o.get("parent") in ids:
                linked += 1
            else:
                lint.append(f"{o['id']}: parent '{o.get('parent')}' not found in {up['name']}")
    vertical = linked / total if total else 1.0
    low = levels[-1]["objectives"]
    titles = [norm(o["title"]) for o in low]
    dup = sum(1 for t in titles if titles.count(t) > 1)
    horizontal = 1 - dup / len(low) if low else 1.0
    top = levels[0]["objectives"]
    children = {o.get("parent") for o in levels[1]["objectives"]} if len(levels) > 1 else set()
    coverage = sum(1 for o in top if o["id"] in children) / len(top) if top else 1.0
    teams = {}
    for o in low:
        teams[o.get("team", "?")] = teams.get(o.get("team", "?"), 0) + 1
    counts = list(teams.values())
    balance = max(0.0, 1 - (pstdev(counts) / mean(counts))) if len(counts) > 1 else 1.0
    overall = vertical * 40 + horizontal * 20 + coverage * 20 + balance * 20
    grade = "A" if overall >= 90 else "B" if overall >= 80 else "C" if overall >= 70 else "D" if overall >= 60 else "F"
    return {"vertical": round(vertical * 100), "horizontal": round(horizontal * 100), "coverage": round(coverage * 100),
            "balance": round(balance * 100), "overall": round(overall, 1), "grade": grade, "lint": lint}


def main():
    ap = argparse.ArgumentParser(description="Alignment and quality check for an OKR cascade.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sample", action="store_true", help="check a built-in cascade with one broken parent link")
    a = ap.parse_args()
    if a.sample:
        data = SAMPLE
    elif a.file:
        try:
            with open(a.file, encoding="utf-8") as fh:
                data = json.load(fh)
            analyze(data)
        except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
            print("error:", repr(e), file=sys.stderr)
            return 3
    else:
        ap.error("give a cascade file or --sample")
    r = analyze(data)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        print(f"vertical {r['vertical']}%  horizontal {r['horizontal']}%  coverage {r['coverage']}%  balance {r['balance']}%")
        print(f"overall {r['overall']} (grade {r['grade']}); target 80 or more, under 60 means restructure")
        for l in r["lint"]:
            print("  lint:", l)
    return 0 if r["overall"] >= 60 and not r["lint"] else 2


if __name__ == "__main__":
    sys.exit(main())
