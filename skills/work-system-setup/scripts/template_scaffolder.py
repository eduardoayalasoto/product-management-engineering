#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Generate a Markdown template with a standard header, placeholders and change history.

Built-in types: meeting-notes, decision-record, runbook, project-kickoff,
retrospective, how-to-guide, status-report. A custom template takes a list of
section names. Placeholders use double braces ({{PROJECT_NAME}}, {{DATE}}).
Every template gets a metadata header (owner, version, status, last reviewed)
and a change history, as required by references/template-governance.md.

Usage:
  python -I template_scaffolder.py --list
  python -I template_scaffolder.py meeting-notes [--out templates/meeting-notes.md]
  python -I template_scaffolder.py custom --sections "Overview,Goals,Action items" --title "Workshop"
  python -I template_scaffolder.py runbook --format json
No network, standard library only.
"""
import argparse
import json
import sys
from typing import Dict, List, Tuple

Sec = Tuple[str, str]

TYPES: Dict[str, Dict[str, object]] = {
    "meeting-notes": {"title": "Meeting notes", "sections": [
        ("Details", "Date, time, place or link, facilitator, note taker, attendees by role."),
        ("Agenda", "1. Topic\n2. Topic"),
        ("Discussion", "Per topic: summary, decisions, actions."),
        ("Decisions", "- Decision, who decided, why."),
        ("Action items", "- [ ] Action, owner, due date, item id once created"),
        ("Parking lot", "- Topic for later"),
        ("Next meeting", "Date and proposed topics.")]},
    "decision-record": {"title": "Decision record", "sections": [
        ("Status", "Proposed, accepted or deprecated; date; deciders; related decisions."),
        ("Context", "What situation forces a choice; constraints."),
        ("Decision", "One or two sentences."),
        ("Options considered", "Each option with pros, cons, why not."),
        ("Consequences", "Benefits, trade-offs, risks with mitigation."),
        ("Follow-up", "Actions, success measures, review date.")]},
    "runbook": {"title": "Runbook", "sections": [
        ("Purpose and scope", "When to use this runbook."),
        ("Prerequisites", "Access, tools, approvals."),
        ("Steps", "1. Command or action; expected result.\n2. Next step."),
        ("Verification", "How to confirm success."),
        ("Rollback", "How to undo."),
        ("Troubleshooting", "Symptom, cause, fix."),
        ("Contacts", "Roles and escalation path.")]},
    "project-kickoff": {"title": "Project kickoff", "sections": [
        ("Goal and scope", "Outcome, in scope, out of scope."),
        ("Team and roles", "Role, responsibility, backup."),
        ("Timeline", "Milestones with dates."),
        ("Risks and assumptions", "Cause first, then impact, owner."),
        ("Communication", "Cadence, channels, audiences."),
        ("Next steps", "- [ ] Action, owner, due date")]},
    "retrospective": {"title": "Retrospective", "sections": [
        ("Metrics", "Committed, delivered, carry-over, defects."),
        ("What went well", "- "),
        ("What did not go well", "- "),
        ("Previous actions", "- [ ] Action, owner, status"),
        ("New actions", "- [ ] Action, owner, due date (max three)")]},
    "how-to-guide": {"title": "How-to guide", "sections": [
        ("Overview", "What this achieves and who it is for."),
        ("Prerequisites", "- Access, tools, knowledge"),
        ("Summary", "Three lines."),
        ("Steps", "1. Do this; you should see that.\n2. Next."),
        ("Verification", "How to check it worked."),
        ("Troubleshooting", "Symptom, fix."),
        ("Related guides", "- Link")]},
    "status-report": {"title": "Status report", "sections": [
        ("Summary", "Three sentences."),
        ("Health", "Overall, scope, schedule, risk; each with a one-line reason."),
        ("Accomplishments", "- "),
        ("Milestones", "Milestone, date, status."),
        ("Risks and issues", "Cause first, impact, owner, next step."),
        ("Next period", "- "),
        ("Decisions needed", "Decision, who, by when.")]},
}


def render(title: str, sections: List[Sec], owner: str = "{{OWNER}}") -> str:
    out = ["# {{PROJECT_NAME}} · %s" % title, "",
           "| Field | Value |", "|---|---|",
           "| Owner | %s |" % owner, "| Version | 1.0 |", "| Status | draft |",
           "| Created | {{DATE}} |", "| Last reviewed | {{DATE}} |", ""]
    if len(sections) >= 4:
        out += ["## Contents", ""] + ["- " + s for s, _ in sections] + [""]
    for name, hint in sections:
        out += ["## " + name, "", hint, ""]
    out += ["## Change history", "", "| Version | Date | Author | Change |", "|---|---|---|---|",
            "| 1.0 | {{DATE}} | {{OWNER}} | Initial version |", ""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate a Markdown template.")
    ap.add_argument("kind", nargs="?", help="template type, or 'custom'")
    ap.add_argument("--list", action="store_true", help="list built-in types")
    ap.add_argument("--sections", help="comma-separated section names (custom)")
    ap.add_argument("--title", default="Custom template", help="title (custom)")
    ap.add_argument("--format", choices=["markdown", "json"], default="markdown")
    ap.add_argument("--out", help="write to this file instead of printing")
    args = ap.parse_args()
    if args.list:
        for k, v in TYPES.items():
            print("%-16s %s" % (k, ", ".join(s for s, _ in v["sections"])))  # type: ignore
        return 0
    if not args.kind:
        ap.error("kind is required (or use --list)")
    if args.kind == "custom":
        names = [s.strip() for s in (args.sections or "").split(",") if s.strip()]
        if not names:
            ap.error("--sections is required for custom")
        title, secs = args.title, [(n, "Describe %s." % n.lower()) for n in names]
    elif args.kind in TYPES:
        title, secs = str(TYPES[args.kind]["title"]), list(TYPES[args.kind]["sections"])  # type: ignore
    else:
        print("Unknown type '%s'. Use --list." % args.kind, file=sys.stderr)
        return 2
    body = render(title, secs)
    text = json.dumps({"title": title, "sections": [s for s, _ in secs], "markdown": body}, indent=2) if args.format == "json" else body
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("Wrote %s" % args.out)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
