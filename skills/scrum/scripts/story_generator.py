#!/usr/bin/env python3
"""Draft user stories from an epic and load a sprint to a capacity.

Adapted from an MIT-licensed project; see NOTICE.md.

Takes an epic (JSON), writes one draft story per persona and scope item plus
one enabler per technical requirement, each with a Given-When-Then criterion,
extra criteria scaled to size, a points guess on the 1-2-3-5-8-13 scale, a
priority guess and an INVEST check. With --capacity it fills a sprint:
committed up to 85 percent of capacity, stretch up to 100 percent, anything
over 8 points listed as "split first".

These are DRAFTS from keyword heuristics. The team estimates, the product
owner orders, and a person rewrites every story before it is committed.
Standard library only, no network.

Usage:
  python -I story_generator.py --sample                  print a sample epic
  python -I story_generator.py epic.json [--capacity 30] [--format text|json]
Input: {"name": "Dashboard", "personas": ["End user"], "scope": ["View key
  metrics", "Export data"], "technical_requirements": ["Cache the data"]}
"""
import argparse
import json
import sys

SAMPLE = {
    "name": "Dashboard",
    "personas": ["End user", "Administrator"],
    "scope": ["View key metrics", "Customize the layout", "Export data to a file",
              "Share a view with the team", "Set up automated reports"],
    "technical_requirements": ["Cache query results for speed"],
}
PRIORITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}
EXTRA_CRITERIA = [
    "Should reject invalid or missing input with a clear message",
    "Must show a user-friendly message when the action fails",
    "Should complete the action within an agreed time limit",
    "Must be usable with the keyboard only",
    "Should not expose sensitive data in addresses or logs",
    "Can be repeated without losing earlier changes",
]


def estimate(text):
    t = text.lower()
    if any(w in t for w in ("redesign", "refactor", "architect")):
        return 13
    if any(w in t for w in ("complex", "advanced", "integrate", "migrate", "automated")):
        return 8
    if any(w in t for w in ("simple", "basic")):
        return 1
    if any(w in t for w in ("create", "edit", "update", "customize", "share", "export")):
        return 3
    if any(w in t for w in ("view", "display")):
        return 2
    return 5


def priority(text):
    t = text.lower()
    if any(w in t for w in ("security", "fix", "critical", "broken", "data loss")):
        return "critical"
    if any(w in t for w in ("core", "essential", "primary", "view")):
        return "high"
    if any(w in t for w in ("improve", "enhance", "optimize", "customize", "share")):
        return "medium"
    return "low"


def criteria_count(points):
    return 3 if points <= 2 else 5 if points <= 5 else 7


def invest(text, points):
    t = text.lower()
    return {
        "independent": not any(w in t for w in ("after", "depends", "requires")),
        "negotiable": True,
        "valuable": True,
        "estimable": len(text.split()) < 20,
        "small": points <= 8,
        "testable": not any(w in t for w in ("maybe", "possibly", "somehow")),
    }


def make_story(sid, persona, text, epic):
    pts = estimate(text)
    action = text[0].lower() + text[1:]
    ac = ["Given the %s has access, When they %s, Then the outcome is visible and correct" % (persona.lower(), action)]
    ac += EXTRA_CRITERIA[:criteria_count(pts) - 1]
    return {"id": sid, "epic": epic, "type": "story", "title": text,
            "story": "As a %s, I want to %s, so that [benefit to confirm with the %s]." % (persona.lower(), action, persona.lower()),
            "acceptance_criteria": ac, "points": pts, "priority": priority(text),
            "invest": invest(text, pts)}


def make_enabler(sid, req, epic):
    return {"id": sid, "epic": epic, "type": "enabler", "title": req,
            "story": "As a developer, I need to %s, to enable [user-facing capability to name]." % (req[0].lower() + req[1:]),
            "acceptance_criteria": ["The technical requirement is implemented and verified",
                                    "All tests pass and nothing regresses",
                                    "The change is documented where the team keeps decisions"],
            "points": 5, "priority": "high",
            "invest": dict(independent=True, negotiable=False, valuable=True, estimable=True, small=True, testable=True)}


def generate(epic):
    name = epic.get("name", "Epic")
    prefix = "".join(c for c in name.upper() if c.isalnum())[:3] or "EPC"
    stories, n = [], 0
    for persona in epic.get("personas", ["User"]):
        for item in epic.get("scope", []):
            n += 1
            stories.append(make_story("%s-%03d" % (prefix, n), persona, item, name))
    for req in epic.get("technical_requirements", []):
        n += 1
        stories.append(make_enabler("%s-%03d" % (prefix, n), req, name))
    return stories


def load_sprint(stories, capacity):
    ceiling = capacity * 0.85
    ordered = sorted(stories, key=lambda s: (PRIORITY_ORDER[s["priority"]], s["points"]))
    committed, stretch, split = [], [], []
    used = 0
    for s in ordered:
        if s["points"] > 8:
            split.append(s)
        elif used + s["points"] <= ceiling:
            committed.append(s)
            used += s["points"]
        elif used + s["points"] <= capacity:
            stretch.append(s)
    return {"capacity": capacity, "commit_ceiling": round(ceiling, 1), "committed_points": used,
            "committed": committed, "stretch": stretch, "split_first": split}


def story_text(s):
    L = ["%s  [%s, %s, %d pts]" % (s["id"], s["type"], s["priority"], s["points"]), "  " + s["story"]]
    for i, c in enumerate(s["acceptance_criteria"], 1):
        L.append("    %d. %s" % (i, c))
    failed = [k for k, v in s["invest"].items() if not v]
    L.append("  INVEST: " + ("all pass" if not failed else "check " + ", ".join(failed)))
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser(description="Draft INVEST stories from an epic and load a sprint.")
    p.add_argument("epic_file", nargs="?", help="JSON epic file")
    p.add_argument("--sample", action="store_true", help="print a sample epic and exit")
    p.add_argument("--capacity", type=float, default=None, help="sprint capacity in points")
    p.add_argument("--format", choices=["text", "json"], default="text")
    args = p.parse_args()
    if args.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not args.epic_file:
        p.error("give an epic file, or use --sample to print one")
    try:
        with open(args.epic_file, "r", encoding="utf-8") as fh:
            epic = json.load(fh)
    except (OSError, ValueError) as e:
        print("Error: %s" % e, file=sys.stderr)
        return 1
    stories = generate(epic)
    sprint = load_sprint(stories, args.capacity) if args.capacity else None
    if args.format == "json":
        print(json.dumps({"stories": stories, "sprint": sprint}, indent=2))
        return 0
    print("%d draft stories, %d points in total (drafts: the team re-estimates)" % (
        len(stories), sum(s["points"] for s in stories)))
    for s in stories:
        print(story_text(s))
    if sprint:
        print("\nSPRINT LOAD: capacity %s, commit ceiling %s, committed %s" % (
            sprint["capacity"], sprint["commit_ceiling"], sprint["committed_points"]))
        for key, label in (("committed", "COMMITTED"), ("stretch", "STRETCH"), ("split_first", "SPLIT FIRST")):
            print(label + ":")
            for s in sprint[key]:
                print("  %s %s (%d pts)" % (s["id"], s["title"], s["points"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
