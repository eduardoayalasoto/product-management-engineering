#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Group users into behavioural archetypes from a JSON list and size each group.

    python -I segment_users.py USERS.json [--json]
    python -I segment_users.py --sample

Input: a JSON list of users, each with some of: usage_frequency (daily, weekly, monthly),
features_used (list), primary_device (desktop, mobile, tablet), usage_context (work, personal),
tech_proficiency (1-10), pain_points (list of short phrases).
Rules (first match wins): mobile-first when the main device is mobile; power user when daily use
and 10 or more features; business user when the context is work with 4 or more features or team
use; casual user otherwise. For each archetype: count, share, most common pain points with counts,
and a confidence label from the group size (under 11 low, 11-30 medium, over 30 high). A group
under 10% of users is a candidate to merge. This is a rough first cut to compare with interview
evidence, not a persona; a persona needs at least two data sources. Standard library only.
"""
import argparse
import json
import sys
from collections import Counter

SAMPLE = [
    {"usage_frequency": "daily", "features_used": list("abcdefghijk"), "primary_device": "desktop", "usage_context": "work", "tech_proficiency": 8, "pain_points": ["slow loading", "no shortcuts"]},
    {"usage_frequency": "daily", "features_used": list("abcdefghijkl"), "primary_device": "desktop", "usage_context": "work", "tech_proficiency": 9, "pain_points": ["slow loading"]},
    {"usage_frequency": "weekly", "features_used": ["a", "b", "c", "d", "e"], "primary_device": "desktop", "usage_context": "work", "tech_proficiency": 6, "pain_points": ["export is slow", "slow loading"]},
    {"usage_frequency": "weekly", "features_used": ["a", "b"], "primary_device": "desktop", "usage_context": "personal", "tech_proficiency": 4, "pain_points": ["confusing menu"]},
    {"usage_frequency": "monthly", "features_used": ["a"], "primary_device": "tablet", "usage_context": "personal", "tech_proficiency": 3, "pain_points": ["confusing menu"]},
    {"usage_frequency": "daily", "features_used": ["a", "b", "c"], "primary_device": "mobile", "usage_context": "personal", "tech_proficiency": 5, "pain_points": ["small buttons"]},
]


def classify(u):
    n = len(u.get("features_used", []))
    if u.get("primary_device") == "mobile":
        return "mobile-first"
    if u.get("usage_frequency") == "daily" and n >= 10:
        return "power user"
    if u.get("usage_context") == "work" and n >= 4:
        return "business user"
    return "casual user"


def analyze(users):
    groups = {}
    for u in users:
        groups.setdefault(classify(u), []).append(u)
    out = []
    for name, g in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        pains = Counter(p for u in g for p in u.get("pain_points", []))
        prof = [u["tech_proficiency"] for u in g if isinstance(u.get("tech_proficiency"), (int, float))]
        out.append({"archetype": name, "users": len(g), "share_pct": round(100 * len(g) / len(users), 1),
                    "confidence": "low" if len(g) <= 10 else "medium" if len(g) <= 30 else "high",
                    "avg_tech_proficiency": round(sum(prof) / len(prof), 1) if prof else None,
                    "top_pain_points": [{"pain": p, "users": c} for p, c in pains.most_common(3)],
                    "merge_candidate": len(g) / len(users) < 0.10})
    return out


def main():
    ap = argparse.ArgumentParser(description="Rough behavioural archetypes from user records.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        users = SAMPLE
    elif a.file:
        try:
            with open(a.file, encoding="utf-8") as fh:
                users = json.load(fh)
            assert isinstance(users, list) and users
        except (OSError, ValueError, AssertionError) as e:
            print("error: need a non-empty JSON list of users:", repr(e), file=sys.stderr)
            return 2
    else:
        ap.error("give a users file or --sample")
    res = analyze(users)
    if a.json:
        print(json.dumps({"total_users": len(users), "archetypes": res}, indent=2))
        return 0
    print(f"{len(users)} users")
    for r in res:
        pains = "; ".join(f"{p['pain']} ({p['users']})" for p in r["top_pain_points"]) or "none recorded"
        print(f"  {r['archetype']}: {r['users']} ({r['share_pct']}%), confidence {r['confidence']}, "
              f"proficiency {r['avg_tech_proficiency']}{', merge candidate' if r['merge_candidate'] else ''}")
        print(f"    pains: {pains}")
    print("Compare with interview evidence before naming any persona.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
