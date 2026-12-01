#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Score how steadily a team talks to customers and tests assumptions.

    python -I discovery_cadence.py LOG.json [--as-of YYYY-MM-DD]
    python -I discovery_cadence.py --sample

Input: {"outcome": "...",
        "interviews": [{"date": "YYYY-MM-DD", "participant": "P1", "outcome_linked": true,
                        "assumptions_tested": ["..."]}],
        "assumption_tests": [{"date": "YYYY-MM-DD", "assumption": "...",
                              "result": "validated|invalidated|inconclusive"}]}
Score 0-100 = weekly streak (30, full at 4 weeks) + week coverage (30) + outcome linkage (20)
+ resolved assumption tests against a target of one per two weeks (20).
Verdicts: HEALTHY 70 and over, AT-RISK 40-69, DORMANT under 40. The analysis date defaults to
the newest date in the log, not the clock. Exit codes: 0 scored, 2 unreadable input,
5 fewer than 2 interviews (start the habit before measuring it).
Standard library only; no network; writes nothing.
"""
import argparse
import json
import sys
from datetime import date, timedelta

SAMPLE = {
    "outcome": "raise paid conversion from 9% to 12% by the end of the quarter",
    "interviews": [
        {"date": "2026-05-05", "participant": "P1", "outcome_linked": True, "assumptions_tested": ["users understand trial limits"]},
        {"date": "2026-05-12", "participant": "P2", "outcome_linked": True, "assumptions_tested": []},
        {"date": "2026-05-26", "participant": "P3", "outcome_linked": False, "assumptions_tested": ["pricing page is the drop-off"]},
        {"date": "2026-06-02", "participant": "P4", "outcome_linked": True, "assumptions_tested": ["annual framing lifts upgrades"]}],
    "assumption_tests": [
        {"date": "2026-05-15", "assumption": "users understand trial limits", "result": "invalidated"},
        {"date": "2026-06-05", "assumption": "annual framing lifts upgrades", "result": "inconclusive"}],
}


def d(v):
    try:
        return date.fromisoformat(str(v)[:10])
    except ValueError:
        return None


def wk(x):
    return x.isocalendar()[:2]


def analyze(log, as_of=None):
    iv = [(d(i.get("date")), i) for i in log.get("interviews", [])]
    iv = [(x, i) for x, i in iv if x]
    if as_of is None and iv:
        as_of = max(x for x, _ in iv)
    iv = [(x, i) for x, i in iv if x <= as_of]
    if len(iv) < 2:
        return None
    tests = [t for t in log.get("assumption_tests", []) if d(t.get("date")) and d(t["date"]) <= as_of]
    weeks = {wk(x) for x, _ in iv}
    total = max((as_of - min(x for x, _ in iv)).days // 7 + 1, 1)
    streak, cur = 0, as_of
    while wk(cur) in weeks:
        streak += 1
        cur -= timedelta(days=7)
    cov = len(weeks) / total
    linked = sum(1 for _, i in iv if i.get("outcome_linked"))
    resolved = sum(1 for t in tests if t.get("result") in ("validated", "invalidated"))
    target = max(total / 2, 1)
    score = round(min(streak / 4, 1) * 30 + cov * 30 + linked / len(iv) * 20 + min(resolved / target, 1) * 20, 1)
    verdict = "HEALTHY" if score >= 70 else "AT-RISK" if score >= 40 else "DORMANT"
    gaps = []
    if streak == 0:
        gaps.append("no interview this week; the weekly habit is broken")
    if cov < 0.75:
        gaps.append(f"{total - len(weeks)} of {total} weeks had no customer contact")
    if linked / len(iv) < 0.8:
        gaps.append(f"only {linked}/{len(iv)} interviews tie to the outcome; re-anchor the guide")
    if resolved < target:
        gaps.append(f"{resolved} resolved tests against a target of {int(target)}")
    backlog = sorted({a for _, i in iv for a in i.get("assumptions_tested", [])} - {t.get("assumption") for t in tests})
    if backlog:
        gaps.append("assumptions raised but never tested: " + "; ".join(backlog[:3]))
    return {"as_of": as_of.isoformat(), "weeks": total, "interviews": len(iv),
            "participants": len({i.get("participant") for _, i in iv}), "streak_weeks": streak,
            "coverage_pct": round(cov * 100, 1), "linkage_pct": round(linked / len(iv) * 100, 1),
            "resolved_tests": resolved, "score": score, "verdict": verdict, "gaps": gaps,
            "next_action": gaps[0] if gaps else "healthy: book next week's conversation before this one ends"}


def main():
    ap = argparse.ArgumentParser(description="Score a discovery cadence log.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--as-of")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        log = SAMPLE
    elif a.file:
        try:
            with open(a.file, encoding="utf-8") as fh:
                log = json.load(fh)
        except (OSError, ValueError) as e:
            print("error:", e, file=sys.stderr)
            return 2
    else:
        ap.error("give a log file or --sample")
    r = analyze(log, d(a.as_of) if a.as_of else None)
    if r is None:
        print("fewer than 2 interviews: book the first two weekly conversations and write the outcome, then measure")
        return 5
    print(f"Discovery health {r['score']}/100 ({r['verdict']}) as of {r['as_of']}")
    print(f"  {r['interviews']} interviews, {r['participants']} participants, {r['weeks']} weeks, streak {r['streak_weeks']}")
    print(f"  coverage {r['coverage_pct']}%, outcome linkage {r['linkage_pct']}%, resolved tests {r['resolved_tests']}")
    for g in r["gaps"]:
        print("  gap:", g)
    print("  next:", r["next_action"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
