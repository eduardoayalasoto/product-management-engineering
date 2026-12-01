#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Turn a plain phrase into a filter expression in the plugin's neutral syntax.

It first tries a library of named patterns, then builds a query from keywords
(type, state, priority, owner, dates, area, label, sprint). Output is pseudo-syntax
described in references/filter-expressions.md; translate field names and
functions once when you connect a tracker.

Usage:
  python -I filter_builder.py "high priority bugs assigned to me"
  python -I filter_builder.py "overdue stories in payments" --format json
  python -I filter_builder.py --patterns
No network, standard library only.
"""
import argparse
import json
import re
import sys
from typing import Any, Dict, List, Optional

PATTERNS = {
    "my_open_bugs": (["my open bugs", "my bugs", "bugs assigned to me"],
                     "owner = current_user() AND type = bug AND state != done", "Open bugs I own"),
    "high_priority_bugs": (["high priority bugs", "critical bugs", "urgent bugs"],
                           "type = bug AND priority in (highest, high) AND state != done ORDER BY priority DESC, created ASC",
                           "High and highest priority open bugs"),
    "my_open_work": (["my open tasks", "my tasks", "my work", "my open work"],
                     "owner = current_user() AND state != done ORDER BY priority DESC", "Everything open I own"),
    "unassigned": (["unassigned", "no owner", "no assignee"],
                   "owner is empty AND state != done ORDER BY priority DESC", "Items without an owner"),
    "recently_created": (["recently created", "new items", "created this week"],
                         "created >= -7d ORDER BY created DESC", "Created in the last 7 days"),
    "recently_updated": (["recently updated", "updated this week"],
                         "updated >= -7d ORDER BY updated DESC", "Updated in the last 7 days"),
    "overdue": (["overdue", "past due", "missed deadline"],
                "due < now() AND state != done ORDER BY due ASC", "Past their due date"),
    "due_this_week": (["due this week", "due soon", "upcoming deadlines"],
                      "due >= start_of_week() AND due <= end_of_week() AND state != done", "Due this week"),
    "blocked": (["blocked", "impediments"], "label = blocked AND state != done", "Flagged as blocked"),
    "in_progress": (["in progress", "being worked on", "active work"], 'state = "In progress"', "Currently in progress"),
    "current_sprint": (["current sprint", "this sprint", "active sprint"], "sprint in open_sprints() ORDER BY rank", "Current sprint"),
    "backlog": (["backlog", "not started"], "sprint is empty AND state = backlog ORDER BY priority DESC", "Backlog not in a sprint"),
    "unestimated": (["no estimates", "unestimated", "missing estimates"],
                    "type = story AND (estimate is empty OR estimate = 0) AND state != done", "Stories without estimate"),
    "open_groups": (["open epics", "active epics", "epics in progress"], "type = epic AND state != done ORDER BY priority DESC", "Unfinished groups"),
    "done_this_week": (["done this week", "completed this week", "resolved this week"],
                       "state changed to done during (start_of_week(), now())", "Finished this week"),
    "stale": (["stale", "not updated", "abandoned"], "updated <= -30d AND state != done ORDER BY updated ASC", "Untouched 30+ days"),
    "orphan_children": (["orphan subtasks", "loose subtasks"], "type = sub-task AND parent is empty", "Sub-items without parent"),
    "high_unassigned": (["high priority unassigned", "critical no owner"],
                        "priority in (highest, high) AND owner is empty AND state != done", "Urgent items nobody owns"),
    "resolved_recently": (["resolved recently", "recently resolved", "fixed this month"],
                          "resolved >= -30d ORDER BY resolved DESC", "Resolved in 30 days"),
    "reopened": (["reopened", "re-opened"], "state was done AND state != done ORDER BY updated DESC", "Came back from done"),
}

TYPES = {"bug": "bug", "bugs": "bug", "story": "story", "stories": "story", "task": "task", "tasks": "task",
         "epic": "epic", "epics": "epic", "spike": "spike", "spikes": "spike"}
PRIORITY = {"critical": "priority = highest", "highest": "priority = highest", "urgent": "priority in (highest, high)",
            "high": "priority in (highest, high)", "medium": "priority = medium", "low": "priority in (low, lowest)"}
STOP = {"in", "the", "a", "and", "of", "to", "for", "with", "that", "are", "is", "all", "show", "me", "items", "item", "work"}


def from_pattern(text: str) -> Optional[Dict[str, Any]]:
    t = text.lower().strip()
    for name, (phrases, expr, desc) in PATTERNS.items():
        # exact phrase only; longer requests go to the keyword builder so no detail is dropped
        if any(t == p or (len(t) >= 6 and t in p) for p in phrases):
            return {"match": "pattern", "pattern": name, "filter": expr, "description": desc}
    return None


def build(text: str) -> Dict[str, Any]:
    t = text.lower().strip()
    words = re.findall(r"[a-z0-9\-]+", t)
    parts: List[str] = []
    notes: List[str] = []
    for w in words:
        if w in TYPES:
            frag = "type = %s" % TYPES[w]
            if frag not in parts:
                parts.append(frag)
    for w in words:
        if w in PRIORITY and PRIORITY[w] not in parts:
            parts.append(PRIORITY[w])
            break
    if re.search(r"\b(assigned to me|mine|my|owned by me)\b", t):
        parts.append("owner = current_user()")
    if re.search(r"\bunassigned\b|\bno owner\b", t):
        parts.append("owner is empty")
    m = re.search(r"assigned to ([a-z0-9_\-]+)", t)
    if m and m.group(1) != "me":
        parts.append('owner = "%s"' % m.group(1))
    if "overdue" in words:
        parts.append("due < now()")
    if re.search(r"\bdue (this )?week\b", t):
        parts.append("due >= start_of_week() AND due <= end_of_week()")
    m = re.search(r"last (\d+) (day|week|month)s?", t)
    if m:
        days = int(m.group(1)) * {"day": 1, "week": 7, "month": 30}[m.group(2)]
        parts.append("created >= -%dd" % days)
    elif re.search(r"\btoday\b", t):
        parts.append("created >= start_of_day()")
    elif re.search(r"\bthis week\b", t) and "due" not in words:
        parts.append("created >= start_of_week()")
    elif re.search(r"\bthis month\b", t):
        parts.append("created >= start_of_month()")
    if re.search(r"\b(open|active|unfinished)\b", t) or not re.search(r"\b(done|closed|resolved|finished)\b", t):
        parts.append("state != done")
    else:
        parts.append("state = done")
    m = re.search(r"\blabel[s]? ?[=:]? ?([a-z0-9\-]+)", t)
    if m:
        parts.append("label = %s" % m.group(1))
    m = re.search(r"\b(?:component|area) ?[=:]? ?([a-z0-9\-]+)", t) or re.search(r"\bin ([a-z0-9\-]+)$", t)
    if m and m.group(1) not in STOP and m.group(1) not in TYPES and m.group(1) not in ("sprint", "progress", "review", "backlog"):
        parts.append('area = "%s"' % m.group(1))
        notes.append("Read '%s' as an area; edit if it is a project or something else." % m.group(1))
    if re.search(r"\b(current|this|active) sprint\b", t):
        parts.append("sprint in open_sprints()")
    if re.search(r"\bin progress\b", t):
        parts = [p for p in parts if p != "state != done"] + ['state = "In progress"']
    if re.search(r"\bblocked\b", t):
        parts.append("label = blocked")
    parts = list(dict.fromkeys(parts))
    order = " ORDER BY priority DESC, created ASC" if any(p.startswith("priority") for p in parts) else " ORDER BY created DESC"
    if len(parts) == 1 and parts[0] == "state != done":
        return {"match": "none", "filter": "", "description": "No keywords recognized",
                "notes": ["Rephrase with a type, priority, owner, date or state, or write the filter by hand."]}
    return {"match": "keywords", "filter": " AND ".join(parts) + order, "description": "Built from keywords", "notes": notes}


def main() -> int:
    ap = argparse.ArgumentParser(description="Phrase to neutral filter expression.")
    ap.add_argument("phrase", nargs="?", help="what you want to find, in plain words")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--patterns", action="store_true", help="list the known patterns")
    args = ap.parse_args()
    if args.patterns:
        for name, (phrases, expr, desc) in PATTERNS.items():
            print("%-18s %-34s %s" % (name, " | ".join(phrases[:2]), expr))
        return 0
    if not args.phrase:
        ap.error("phrase is required (or use --patterns)")
    res = from_pattern(args.phrase) or build(args.phrase)
    if args.format == "json":
        print(json.dumps(res, indent=2))
    else:
        print("Match: %s" % res["match"])
        print("Filter: %s" % (res["filter"] or "(none)"))
        for n in res.get("notes", []):
            print("Note: %s" % n)
    return 0 if res["filter"] else 1


if __name__ == "__main__":
    sys.exit(main())
