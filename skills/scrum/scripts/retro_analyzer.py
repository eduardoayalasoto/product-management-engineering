#!/usr/bin/env python3
"""Retrospective analysis: action-item follow-through, recurring themes, maturity.

Adapted from an MIT-licensed project; see NOTICE.md.

Reads retrospective records (JSON) and reports: action-item completion overall,
by priority and by owner; how many sprints a completed item took; recurring
themes (a theme present in at least half of the retros) and the ones that
persist or grow; a rough sentiment balance from keywords; and a maturity stage
(forming, storming, norming, performing) from five indicators. Also advises how
many new actions the team can absorb.

Keyword themes and sentiment are heuristics: use them as prompts for a
conversation, never as a verdict on people. Needs 3+ retros for trends; with
fewer, only counts and themes are given. Standard library only, no network.

Usage:
  python -I retro_analyzer.py sprint_data.json [--format text|json]
Input: {"team_info": {"size": 5}, "retrospectives": [{"sprint_number": 1,
  "attendees": 5, "went_well": ["..."], "to_improve": ["..."],
  "action_items": [{"description": "...", "owner": "role", "priority": "high",
  "status": "done", "completed_sprint": 2}]}]}
"""
import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict

POSITIVE = ["good", "great", "excellent", "improved", "better", "success", "effective",
            "smooth", "helped", "strong", "worked well", "best", "useful", "focused"]
NEGATIVE = ["bad", "problem", "issue", "blocker", "blocked", "concern", "difficult", "slow",
            "delayed", "confusing", "unclear", "stress", "weak", "late", "too many", "again",
            "inconsistent", "fell behind", "too long"]
THEMES = {
    "communication": ["communication", "meeting", "feedback", "clarity", "alignment", "visibility", "contact"],
    "process": ["process", "estimation", "refinement", "planning", "scope", "ceremony", "definition of done"],
    "technical": ["testing", "test", "deployment", "automation", "code", "documentation", "quality", "bug"],
    "team": ["collaboration", "pairing", "morale", "workload", "capacity", "stress", "trust", "conflict"],
    "external": ["external", "provider", "dependency", "stakeholder", "requirement", "deadline", "vendor"],
}
DONE = ("done", "complete", "finished", "resolved", "closed")
CANCELLED = ("cancel", "dropped", "abandoned")
BLOCKED = ("blocked", "stuck", "waiting")
STARTED = ("progress", "ongoing", "started", "partial")


def status_of(raw):
    s = str(raw or "").lower()
    for label, keys in (("done", DONE), ("cancelled", CANCELLED), ("blocked", BLOCKED), ("in_progress", STARTED)):
        if any(k in s for k in keys):
            return label
    return "not_started"


def attendee_count(r):
    a = r.get("attendees", 0)
    return len(a) if isinstance(a, list) else int(a or 0)


def text_of(r):
    return " ".join(r.get("went_well", []) + r.get("to_improve", [])).lower()


def themes_of(r):
    t = text_of(r)
    out = {}
    for name, keys in THEMES.items():
        n = sum(t.count(k) for k in keys)
        if n:
            out[name] = n
    return out


def sentiment_of(r):
    t = text_of(r)
    pos = sum(t.count(k) for k in POSITIVE)
    neg = sum(t.count(k) for k in NEGATIVE)
    tot = pos + neg
    return (pos / tot, neg / tot) if tot else (0.0, 0.0)


def slope(values):
    n = len(values)
    if n < 2:
        return 0.0
    xs = range(n)
    mx, my = (n - 1) / 2, sum(values) / n
    den = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, values)) / den if den else 0.0


def direction(values, eps=0.02):
    s = slope(values)
    return "stable" if abs(s) < eps else "increasing" if s > 0 else "decreasing"


def action_analysis(retros):
    items = []
    for r in retros:
        for a in r.get("action_items", []):
            items.append({"sprint": r.get("sprint_number", 0), "status": status_of(a.get("status")),
                          "priority": str(a.get("priority", "medium")).lower(),
                          "owner": a.get("owner", "unassigned"),
                          "completed_sprint": a.get("completed_sprint")})
    if not items:
        return {"total": 0}
    done = [i for i in items if i["status"] == "done"]
    lags = [i["completed_sprint"] - i["sprint"] for i in done
            if i["completed_sprint"] is not None and i["completed_sprint"] >= i["sprint"]]
    by_pri = {}
    for p in ("high", "medium", "low"):
        sub = [i for i in items if i["priority"] == p]
        if sub:
            by_pri[p] = {"total": len(sub), "done": sum(1 for i in sub if i["status"] == "done"),
                         "rate": round(sum(1 for i in sub if i["status"] == "done") / len(sub), 3)}
    owners = defaultdict(lambda: [0, 0])
    for i in items:
        owners[i["owner"]][0] += 1
        owners[i["owner"]][1] += i["status"] == "done"
    return {"total": len(items), "done": len(done), "completion_rate": round(len(done) / len(items), 3),
            "avg_sprints_to_complete": round(statistics.mean(lags), 2) if lags else None,
            "status": dict(Counter(i["status"] for i in items)),
            "by_priority": by_pri,
            "by_owner": {o: {"total": t, "done": d} for o, (t, d) in owners.items()}}


def theme_analysis(retros):
    seen = defaultdict(list)
    for r in retros:
        for name, n in themes_of(r).items():
            seen[name].append((r.get("sprint_number", 0), n))
    recurring, persistent = {}, []
    for name, occ in seen.items():
        freq = len(occ) / len(retros)
        if freq >= 0.5:
            counts = [n for _, n in occ]
            d = direction([float(c) for c in counts], eps=0.2)
            recurring[name] = {"frequency": round(freq, 2), "mentions": sum(counts), "direction": d,
                               "first": min(s for s, _ in occ), "last": max(s for s, _ in occ)}
            if freq > 0.6 and d in ("stable", "increasing") and name in ("process", "technical", "external", "communication"):
                persistent.append(name)
    return {"recurring": recurring, "persistent_issues": persistent}


def maturity(retros, team_size, actions):
    n = len(retros)
    avg_actions = sum(len(r.get("action_items", [])) for r in retros) / n
    focus = 100 if 2 <= avg_actions <= 5 else 70 if avg_actions <= 8 and avg_actions >= 1 else 30
    pos = statistics.mean(sentiment_of(r)[0] for r in retros)
    neg = statistics.mean(sentiment_of(r)[1] for r in retros)
    balance = 100 if (0.3 <= pos <= 0.6 and 0.2 <= neg <= 0.5) else 50
    size = team_size or max(attendee_count(r) for r in retros) or 1
    participation = min(100.0, statistics.mean(attendee_count(r) for r in retros) / size * 100)
    avg_themes = statistics.mean(len(themes_of(r)) for r in retros)
    consistency = 100 if 2 <= avg_themes <= 4 else 60
    follow = (actions.get("completion_rate", 0.5)) * 100
    ind = {"action_focus": focus, "sentiment_balance": balance, "participation": round(participation),
           "theme_consistency": consistency, "follow_through": round(follow)}
    score = statistics.mean(ind.values())
    level = "forming" if score < 40 else "storming" if score < 60 else "norming" if score < 80 else "performing"
    return {"score": round(score, 1), "level": level, "indicators": ind}


def analyze(data):
    retros = sorted(data.get("retrospectives", []), key=lambda r: r.get("sprint_number", 0))
    if not retros:
        raise ValueError("No retrospectives found in the input.")
    team_size = (data.get("team_info") or {}).get("size")
    actions = action_analysis(retros)
    out = {"retrospectives": len(retros), "actions": actions, "themes": theme_analysis(retros), "advice": []}
    rate = actions.get("completion_rate")
    if rate is not None:
        out["advice"].append("Take at most 3 new actions: completion is %.0f%%." % (rate * 100)
                             if rate < 0.60 else
                             "Completion is %.0f%%: the team can absorb 3 to 5 actions." % (rate * 100))
    if actions.get("total") == 0:
        out["advice"].append("No actions recorded: the retro is not changing anything.")
    if out["themes"]["persistent_issues"]:
        out["advice"].append("Persistent themes (%s): treat the cause, not another action on the symptom."
                             % ", ".join(out["themes"]["persistent_issues"]))
    if len(retros) < 3:
        out["advice"].append("Fewer than 3 retros: maturity and trends are not computed.")
        return out
    out["maturity"] = maturity(retros, team_size, actions)
    pos = [sentiment_of(r)[0] for r in retros]
    neg = [sentiment_of(r)[1] for r in retros]
    out["sentiment"] = {"positive_share": [round(x, 2) for x in pos], "negative_share": [round(x, 2) for x in neg],
                        "negative_direction": direction(neg, eps=0.02)}
    if out["sentiment"]["negative_direction"] == "increasing":
        out["advice"].append("Negative sentiment is rising: check safety and workload before process.")
    if out["maturity"]["level"] in ("forming", "storming"):
        out["advice"].append("Stage is %s: prioritise safety and conflict facilitation over process tuning."
                             % out["maturity"]["level"])
    return out


def text_report(a):
    L = ["RETROSPECTIVE ANALYSIS", "=" * 40, "Retrospectives: %d" % a["retrospectives"]]
    ac = a["actions"]
    if ac.get("total"):
        L.append("Actions: %d total, %d done (%.0f%%), avg sprints to finish: %s" % (
            ac["total"], ac["done"], ac["completion_rate"] * 100, ac["avg_sprints_to_complete"]))
        for p, d in ac["by_priority"].items():
            L.append("  %-7s %d of %d done" % (p, d["done"], d["total"]))
        for o, d in ac["by_owner"].items():
            L.append("  owner %-14s %d of %d done" % (o, d["done"], d["total"]))
    L.append("")
    L.append("RECURRING THEMES (present in at least half of the retros)")
    for name, d in a["themes"]["recurring"].items():
        L.append("  %-14s freq %.0f%%, mentions %d, %s" % (name, d["frequency"] * 100, d["mentions"], d["direction"]))
    if "maturity" in a:
        m = a["maturity"]
        L.append("")
        L.append("MATURITY: %s (%.0f/100)" % (m["level"], m["score"]))
        L.append("  " + ", ".join("%s %s" % (k, v) for k, v in m["indicators"].items()))
        L.append("  negative sentiment share by retro: " + ", ".join(str(x) for x in a["sentiment"]["negative_share"]))
    L.append("")
    L.append("ADVICE")
    for x in a["advice"]:
        L.append("  - " + x)
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser(description="Analyse retrospectives: action follow-through, themes, maturity.")
    p.add_argument("data_file", help="JSON file with a 'retrospectives' list")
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
