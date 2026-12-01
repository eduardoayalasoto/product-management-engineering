#!/usr/bin/env python3
"""Sprint health score across six weighted dimensions.

Adapted from an MIT-licensed project; see NOTICE.md.

Dimensions and weights: commitment reliability 25, scope stability 20,
blocker resolution 15, ceremony engagement 15, story completion 15, velocity
predictability 10. Each scores 0-100 from thresholds; the overall score is the
weighted mean of the dimensions that could be scored (weights are renormalised
and the gaps are listed, never guessed). Grades: excellent 85+, good 70+,
fair 55+, poor 40+, critical below.

Needs at least 2 sprints. Also returns a per-sprint trend and an intervention
priority list (weight times distance from 100).

Standard library only, no network.

Usage:
  python -I sprint_health_scorer.py sprint_data.json [--format text|json]
Input: {"sprints": [{"sprint_number": 1, "planned_points": 23,
  "completed_points": 18, "added_points": 3, "removed_points": 2,
  "stories": [{"points": 5, "status": "done", "blocked_days": 0}],
  "blockers": [{"resolution_days": 2}],
  "ceremonies": {"daily": {"attendance_rate": 0.9, "engagement_score": 0.8}}}]}
"""
import argparse
import json
import statistics
import sys

WEIGHTS = {
    "commitment_reliability": 0.25,
    "scope_stability": 0.20,
    "blocker_resolution": 0.15,
    "ceremony_engagement": 0.15,
    "story_completion": 0.15,
    "velocity_predictability": 0.10,
}
DONE = {"done", "completed", "closed", "resolved"}
BLOCKED = {"blocked", "impediment", "waiting"}


def grade(score):
    if score >= 85:
        return "excellent"
    if score >= 70:
        return "good"
    if score >= 55:
        return "fair"
    if score >= 40:
        return "poor"
    return "critical"


def higher_is_better(value, excellent, good, poor):
    """95 at or above excellent, 80-95 up to good, 50-80 up to poor, then falls."""
    if value >= excellent:
        return 95.0
    if value >= good:
        return 80 + (value - good) / (excellent - good) * 15
    if value >= poor:
        return 50 + (value - poor) / (good - poor) * 30
    return max(20.0, 50 - (poor - value) * 100)


def mean_or_none(xs):
    return statistics.mean(xs) if xs else None


def score_commitment(sprints):
    ratios = [s["completed_points"] / s["planned_points"] for s in sprints if s.get("planned_points")]
    if not ratios:
        return None
    avg = statistics.mean(ratios)
    consistency = 1 - (statistics.stdev(ratios) if len(ratios) > 1 else 0.0)
    score = min(100.0, higher_is_better(avg, 0.95, 0.85, 0.70) + min(10.0, max(0.0, consistency) * 10))
    return score, "average accuracy %.1f%%, consistency %.1f%%" % (avg * 100, consistency * 100)


def score_scope(sprints):
    ratios = [(abs(s.get("added_points", 0)) + abs(s.get("removed_points", 0))) / s["planned_points"]
              for s in sprints if s.get("planned_points")]
    if not ratios:
        return None
    avg = statistics.mean(ratios)
    if avg <= 0.05:
        score = 90 + (0.05 - avg) * 200
    elif avg <= 0.15:
        score = 70 + (0.15 - avg) * 200
    elif avg <= 0.30:
        score = 40 + (0.30 - avg) * 200
    else:
        score = max(0.0, 40 - (avg - 0.30) * 100)
    return min(100.0, max(0.0, score)), "average scope change %.1f%% of planned" % (avg * 100)


def score_blockers(sprints):
    if not any("blockers" in s for s in sprints):
        return None
    days = [b["resolution_days"] for s in sprints for b in s.get("blockers", [])
            if b.get("resolution_days") is not None]
    total = sum(len(s.get("blockers", [])) for s in sprints)
    if total == 0:
        return 100.0, "no blockers reported"
    if not days:
        return None
    avg = statistics.mean(days)
    if avg <= 1:
        score = 95.0
    elif avg <= 3:
        score = 80 - (avg - 1) * 10
    elif avg <= 7:
        score = 60 - (avg - 3) * 5
    else:
        score = max(20.0, 40 - (avg - 7) * 3)
    return score, "average resolution %.1f days over %d blockers" % (avg, len(days))


def score_ceremonies(sprints):
    per_sprint = []
    for s in sprints:
        vals = []
        for c in (s.get("ceremonies") or {}).values():
            if isinstance(c, dict) and "attendance_rate" in c:
                vals.append(c["attendance_rate"] * 0.7 + c.get("engagement_score", c["attendance_rate"]) * 0.3)
        if vals:
            per_sprint.append(statistics.mean(vals))
    if not per_sprint:
        return None
    avg = statistics.mean(per_sprint)
    return higher_is_better(avg, 0.95, 0.85, 0.70), "attendance 70%% + engagement 30%%: %.1f%%" % (avg * 100)


def score_stories(sprints):
    ratios, total, blocked = [], 0, 0
    for s in sprints:
        st = s.get("stories") or []
        if not st:
            continue
        done = sum(1 for x in st if str(x.get("status", "")).lower() in DONE)
        ratios.append(done / len(st))
        total += len(st)
        blocked += sum(1 for x in st if str(x.get("status", "")).lower() in BLOCKED
                       or x.get("blocked_days", 0) > 0)
    if not ratios:
        return None
    avg = statistics.mean(ratios)
    score = higher_is_better(avg, 0.80, 0.65, 0.50)
    if total and blocked / total > 0.20:
        score = max(0.0, score - (blocked / total - 0.20) * 100)
    return score, "%.1f%% of stories fully done, %d of %d touched by blockers" % (avg * 100, blocked, total)


def score_predictability(sprints):
    vel = [s["completed_points"] for s in sprints if "completed_points" in s]
    if len(vel) < 3:
        return None
    mean = statistics.mean(vel)
    if mean == 0:
        return 0.0, "no velocity recorded"
    cv = statistics.stdev(vel) / mean
    if cv <= 0.10:
        score = 95.0
    elif cv <= 0.20:
        score = 80 - (cv - 0.10) * 150
    elif cv <= 0.35:
        score = 60 - (cv - 0.20) * 100
    else:
        score = max(20.0, 40 - (cv - 0.35) * 50)
    return score, "velocity CV %.1f%% (lower is more predictable)" % (cv * 100)


SCORERS = {
    "commitment_reliability": score_commitment,
    "scope_stability": score_scope,
    "blocker_resolution": score_blockers,
    "ceremony_engagement": score_ceremonies,
    "story_completion": score_stories,
    "velocity_predictability": score_predictability,
}


def overall(sprints):
    dims, missing, weighted, wsum = {}, [], 0.0, 0.0
    for name, fn in SCORERS.items():
        r = fn(sprints)
        if r is None:
            missing.append(name)
            continue
        dims[name] = {"score": round(r[0], 1), "grade": grade(r[0]), "weight": WEIGHTS[name], "detail": r[1]}
        weighted += r[0] * WEIGHTS[name]
        wsum += WEIGHTS[name]
    if not wsum:
        raise ValueError("No dimension could be scored; check the input fields.")
    return round(weighted / wsum, 1), dims, missing


def analyze(data):
    sprints = sorted(data.get("sprints", []), key=lambda s: s.get("sprint_number", 0))
    if len(sprints) < 2:
        raise ValueError("Health scoring needs at least 2 sprints; got %d." % len(sprints))
    score, dims, missing = overall(sprints)
    trend = []
    for s in sprints:
        try:
            sc, _, _ = overall([s])
            trend.append({"sprint": s.get("sprint_number"), "score": sc})
        except ValueError:
            pass
    direction = "n/a"
    if len(trend) >= 2:
        delta = trend[-1]["score"] - trend[0]["score"]
        direction = "improving" if delta > 5 else "declining" if delta < -5 else "stable"
    priorities = sorted(dims.items(), key=lambda kv: kv[1]["weight"] * (100 - kv[1]["score"]), reverse=True)
    recs = []
    texts = {
        "commitment_reliability": "Plan to the average of recent completed work and size to capacity.",
        "scope_stability": "Reduce mid-sprint change: agree a rule for additions and strengthen refinement.",
        "blocker_resolution": "Escalate blockers on a timer (one working day per rung).",
        "ceremony_engagement": "Rework facilitation: shorter, purposeful events, rotate the facilitator.",
        "story_completion": "Finish items before starting new ones; set a work-in-progress limit.",
        "velocity_predictability": "Stabilise sizing and the definition of done before trusting forecasts.",
    }
    for name, d in priorities[:3]:
        if d["score"] < 80:
            recs.append("%s (%.0f): %s" % (name, d["score"], texts[name]))
    if score < 40:
        recs.insert(0, "Critical: intervene on the top two dimensions this sprint.")
    elif score >= 85:
        recs.insert(0, "Excellent: keep the practices and write down what works.")
    return {"sprints": len(sprints), "overall_score": score, "grade": grade(score),
            "dimensions": dims, "not_scored": missing, "trend": trend,
            "trend_direction": direction,
            "intervention_priority": [n for n, _ in priorities],
            "recommendations": recs}


def text_report(a):
    L = ["SPRINT HEALTH", "=" * 40,
         "Overall: %.1f/100 (%s) over %d sprints, trend %s" % (a["overall_score"], a["grade"], a["sprints"], a["trend_direction"]), ""]
    for n, d in a["dimensions"].items():
        L.append("%-26s %5.1f  %-9s weight %2d%%  %s" % (n, d["score"], d["grade"], d["weight"] * 100, d["detail"]))
    if a["not_scored"]:
        L.append("")
        L.append("Not scored (missing data): " + ", ".join(a["not_scored"]))
    if a["trend"]:
        L.append("")
        L.append("Per sprint: " + ", ".join("S%s %.0f" % (t["sprint"], t["score"]) for t in a["trend"]))
    L.append("")
    L.append("Intervention priority: " + " > ".join(a["intervention_priority"]))
    for r in a["recommendations"]:
        L.append("  - " + r)
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser(description="Score sprint health across six weighted dimensions.")
    p.add_argument("data_file", help="JSON file with a 'sprints' list")
    p.add_argument("--format", choices=["text", "json"], default="text")
    args = p.parse_args()
    try:
        with open(args.data_file, "r", encoding="utf-8") as fh:
            res = analyze(json.load(fh))
    except (OSError, ValueError) as e:
        print("Error: %s" % e, file=sys.stderr)
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else text_report(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
