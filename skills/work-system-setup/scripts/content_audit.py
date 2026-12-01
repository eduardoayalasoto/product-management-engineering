#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Score the health of a documentation inventory and list pages to act on.

Input: JSON list (or {"pages": [...]}) of pages with: title, last_modified
(YYYY-MM-DD), view_count, author (owner), labels (list), word_count.
Scores: freshness 30%, engagement 25%, organization 20%, size balance 15%,
completeness 10%. Use --today to make runs reproducible.

Usage:
  python -I content_audit.py pages.json [--format json] [--today 2026-06-01]
  python -I content_audit.py --sample > pages.json
No network, standard library only.
"""
import argparse
import json
import sys
from datetime import date, datetime
from typing import Any, Dict, List, Optional

STALE_DAYS = 90
OUTDATED_DAYS = 180
LOW_VIEWS = 5
OVERSIZED_WORDS = 5000
UNDERSIZED_WORDS = 50
WEIGHTS = {"freshness": 0.30, "engagement": 0.25, "organization": 0.20, "size_balance": 0.15, "completeness": 0.10}

SAMPLE = [
    {"title": "Onboarding guide", "last_modified": "2026-05-10", "view_count": 120, "author": "project lead", "labels": ["onboarding"], "word_count": 900},
    {"title": "Old release process", "last_modified": "2025-09-01", "view_count": 3, "author": "release owner", "labels": [], "word_count": 400},
    {"title": "Giant everything page", "last_modified": "2026-03-01", "view_count": 60, "author": "", "labels": ["reference"], "word_count": 9000},
    {"title": "Stub", "last_modified": "2026-05-20", "view_count": 2, "author": "team member", "labels": ["draft"], "word_count": 20},
]


def parse(v: str) -> Optional[date]:
    try:
        return datetime.strptime(v[:10], "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def pct(good: int, total: int) -> float:
    return 100.0 if total == 0 else round(100.0 * good / total, 1)


def audit(pages: List[Dict[str, Any]], today: date) -> Dict[str, Any]:
    n = len(pages)
    stale, outdated, low, unlabeled, big, small, noowner = [], [], [], [], [], [], []
    for p in pages:
        t = p.get("title", "Untitled")
        d = parse(p.get("last_modified", ""))
        if d:
            age = (today - d).days
            if age > OUTDATED_DAYS:
                outdated.append({"title": t, "days": age})
            elif age > STALE_DAYS:
                stale.append({"title": t, "days": age})
        if int(p.get("view_count", 0)) < LOW_VIEWS:
            low.append({"title": t, "views": int(p.get("view_count", 0))})
        if not p.get("labels"):
            unlabeled.append({"title": t})
        w = int(p.get("word_count", 0))
        if w > OVERSIZED_WORDS:
            big.append({"title": t, "words": w, "action": "split into focused pages"})
        elif 0 < w < UNDERSIZED_WORDS:
            small.append({"title": t, "words": w, "action": "expand or merge"})
        if not str(p.get("author", "")).strip():
            noowner.append({"title": t})
    scores = {
        "freshness": pct(n - len(stale) - len(outdated), n),
        "engagement": pct(n - len(low), n),
        "organization": pct(n - len(unlabeled), n),
        "size_balance": pct(n - len(big) - len(small), n),
        "completeness": pct(n - len(noowner), n),
    }
    overall = round(sum(scores[k] * WEIGHTS[k] for k in WEIGHTS), 1)
    grade = "excellent" if overall >= 85 else "good" if overall >= 70 else "fair" if overall >= 50 else "poor"
    archive = sorted({x["title"] for x in outdated} & {x["title"] for x in low})
    recs = []
    if outdated:
        recs.append("Review or archive %d page(s) not updated in %d+ days." % (len(outdated), OUTDATED_DAYS))
    if stale:
        recs.append("Schedule review for %d page(s) older than %d days." % (len(stale), STALE_DAYS))
    if low:
        recs.append("Merge, improve or archive %d page(s) with fewer than %d views." % (len(low), LOW_VIEWS))
    if unlabeled:
        recs.append("Label %d page(s) so they can be found." % len(unlabeled))
    if noowner:
        recs.append("Assign an owner to %d page(s); unowned pages go to the project lead." % len(noowner))
    if big or small:
        recs.append("Fix size: %d oversized, %d undersized." % (len(big), len(small)))
    return {"pages": n, "overall": overall, "grade": grade, "scores": scores, "archive_candidates": archive,
            "stale": stale, "outdated": outdated, "low_engagement": low, "unlabeled": unlabeled,
            "oversized": big, "undersized": small, "no_owner": noowner, "recommendations": recs}


def render(r: Dict[str, Any]) -> str:
    L = ["CONTENT AUDIT", "=" * 40, "Pages: %d   Overall: %s/100 (%s)" % (r["pages"], r["overall"], r["grade"])]
    for k, v in r["scores"].items():
        L.append("  %-13s %5.1f" % (k, v))
    if r["archive_candidates"]:
        L.append("\nArchive candidates (outdated and rarely viewed):")
        L += ["  - " + t for t in r["archive_candidates"]]
    for key, label in (("outdated", "Outdated"), ("stale", "Stale"), ("low_engagement", "Low engagement"),
                       ("unlabeled", "Unlabeled"), ("no_owner", "No owner"), ("oversized", "Oversized"), ("undersized", "Undersized")):
        if r[key]:
            L.append("\n%s:" % label)
            L += ["  - %s" % x["title"] + (" (%s)" % ", ".join("%s=%s" % (a, b) for a, b in x.items() if a != "title") if len(x) > 1 else "") for x in r[key]]
    L.append("\nRecommendations:")
    L += ["- " + x for x in r["recommendations"]] or ["- None."]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="Documentation inventory health audit.")
    ap.add_argument("pages_file", nargs="?", help="JSON inventory")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--today", help="reference date YYYY-MM-DD (default: today)")
    ap.add_argument("--sample", action="store_true", help="print a sample input file and exit")
    args = ap.parse_args()
    if args.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not args.pages_file:
        ap.error("pages_file is required (or use --sample)")
    try:
        with open(args.pages_file, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        print("Cannot read input: %s" % exc, file=sys.stderr)
        return 2
    pages = data.get("pages", []) if isinstance(data, dict) else data
    today = parse(args.today) if args.today else date.today()
    if today is None:
        print("--today must be YYYY-MM-DD", file=sys.stderr)
        return 2
    res = audit(pages, today)
    print(json.dumps(res, indent=2) if args.format == "json" else render(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
