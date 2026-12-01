#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Propose a documentation space tree, labels and permission suggestions.

Input: JSON {"name": str, "size": int, "type": "engineering|product|marketing|support|project|operations",
"projects": [str]}.
Output: a page tree (indented, or JSON with parent links), labels per page,
permission suggestions and sizing recommendations. With --create-plan the
tree is flattened into ordered "create page under parent" steps you can run
by hand, by script, or through any documentation tool.

Usage:
  python -I space_structure_generator.py team.json [--format json|text|plan]
  python -I space_structure_generator.py --sample > team.json
No network, standard library only.
"""
import argparse
import json
import sys
from typing import Any, Dict, List

SAMPLE = {"name": "Platform team", "size": 8, "type": "engineering", "projects": ["Billing rewrite", "Mobile app"]}

BASE = [
    {"title": "Home", "labels": ["home"], "children": []},
    {"title": "Getting started", "labels": ["onboarding"], "children": [
        {"title": "Team charter", "labels": ["charter"]},
        {"title": "Tools and access", "labels": ["tools", "access"]},
        {"title": "Communication guidelines", "labels": ["communication"]},
        {"title": "Key contacts", "labels": ["contacts"]}]},
    {"title": "Meeting notes", "labels": ["meetings"], "children": [
        {"title": "Weekly standups", "labels": ["standup", "recurring"]},
        {"title": "Team syncs", "labels": ["sync", "recurring"]},
        {"title": "Ad hoc meetings", "labels": ["ad-hoc"]}]},
    {"title": "Decisions", "labels": ["decision"], "children": []},
    {"title": "Templates", "labels": ["templates"], "children": []},
    {"title": "Archive", "labels": ["archive"], "children": []},
]


def _sec(title: str, labels: List[str], kids: List[str]) -> Dict[str, Any]:
    return {"title": title, "labels": labels, "children": [{"title": k, "labels": [k.lower().replace(" ", "-")]} for k in kids]}


BY_TYPE = {
    "engineering": [
        _sec("Architecture", ["architecture"], ["Decision records", "System design", "Interface documentation", "Technology stack"]),
        _sec("Development", ["development"], ["Coding standards", "Branch workflow", "Build and release pipeline", "Environment setup"]),
        _sec("Runbooks", ["runbooks", "operations"], ["Incident response", "Deployment procedures", "Troubleshooting guides"]),
    ],
    "product": [
        _sec("Strategy", ["strategy"], ["Product vision", "Roadmap", "Objectives and key results", "Competitive analysis"]),
        _sec("Research", ["research"], ["Personas", "Interview notes", "Survey results", "Usability testing"]),
        _sec("Requirements", ["requirements", "specs"], ["Feature specifications", "User stories", "Acceptance criteria"]),
    ],
    "marketing": [
        _sec("Campaigns", ["campaigns"], ["Campaign plans", "Results", "Calendar"]),
        _sec("Brand", ["brand"], ["Voice and tone", "Visual standards", "Approved messaging"]),
    ],
    "support": [
        _sec("Knowledge base", ["kb"], ["How-to guides", "Troubleshooting", "Frequently asked questions"]),
        _sec("Operations", ["operations"], ["Escalation paths", "Service levels", "Response macros"]),
    ],
    "operations": [
        _sec("Processes", ["processes"], ["Standard procedures", "Checklists", "Vendor information"]),
        _sec("Reporting", ["reporting"], ["Weekly reports", "Monthly reviews"]),
    ],
    "project": [
        _sec("Plan", ["plan"], ["Scope and objectives", "Milestones", "Risks and issues", "Stakeholders"]),
        _sec("Delivery", ["delivery"], ["Requirements", "Design", "Test results", "Release notes"]),
    ],
}

PERMS = {
    "default": {"admins": ["space owner"], "contributors": ["team members"], "viewers": ["stakeholders"],
                "restrictions": ["Page-level restrictions only for confidential pages; record each one."]},
    "project": {"admins": ["project lead"], "contributors": ["project team"], "viewers": ["stakeholders", "sponsor"],
                "restrictions": ["Contractors edit only assigned pages and have an end date."]},
    "support": {"admins": ["support lead"], "contributors": ["support agents"], "viewers": ["all employees"],
                "restrictions": ["Customer data never goes on pages."]},
}


def build(info: Dict[str, Any]) -> Dict[str, Any]:
    name = info.get("name", "Space")
    kind = str(info.get("type", "project")).lower()
    size = int(info.get("size", 5))
    projects = info.get("projects", []) or []
    tree = json.loads(json.dumps(BASE))
    tree[3:3] = json.loads(json.dumps(BY_TYPE.get(kind, BY_TYPE["project"])))
    if projects:
        branch = {"title": "Projects", "labels": ["projects"], "children": []}
        for p in projects:
            slug = p.lower().replace(" ", "-")
            branch["children"].append({"title": p, "labels": ["project-" + slug], "children": [
                {"title": "Overview", "labels": ["overview"]}, {"title": "Requirements", "labels": ["requirements"]},
                {"title": "Design", "labels": ["design"]}, {"title": "Meeting notes", "labels": ["meetings"]}]})
        tree.insert(2, branch)
    recs = ["Keep the tree at most four levels deep.", "Name an owner and a last-reviewed date on every page.",
            "Review permissions each quarter.", "Add the status labels draft, in-review, approved, deprecated, archived."]
    if size > 10:
        recs.append("With more than 10 people, name a content steward per section.")
    if size <= 3:
        recs.append("With three or fewer people, drop Decisions and Templates until needed; add them on first use.")
    if len(projects) > 3:
        recs.append("With more than three projects, consider one space per project and a shared hub space.")
    return {"space": name, "type": kind, "team_size": size, "tree": tree,
            "permissions": PERMS.get(kind, PERMS["default"]) if kind in PERMS else PERMS["default"],
            "recommendations": recs}


def count(nodes: List[Dict[str, Any]]) -> int:
    return sum(1 + count(n.get("children", [])) for n in nodes)


def render_tree(nodes: List[Dict[str, Any]], depth: int = 0) -> List[str]:
    lines = []
    for n in nodes:
        lines.append("%s- %s  [%s]" % ("  " * depth, n["title"], ", ".join(n.get("labels", []))))
        lines.extend(render_tree(n.get("children", []), depth + 1))
    return lines


def plan(nodes: List[Dict[str, Any]], parent: str = "(space root)", out: List[str] = None) -> List[str]:
    out = [] if out is None else out
    for n in nodes:
        out.append("create page '%s' under '%s' with labels %s" % (n["title"], parent, ", ".join(n.get("labels", [])) or "none"))
        plan(n.get("children", []), n["title"], out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Propose a documentation space tree.")
    ap.add_argument("team_file", nargs="?", help="JSON with name, size, type, projects")
    ap.add_argument("--format", choices=["text", "json", "plan"], default="text")
    ap.add_argument("--sample", action="store_true", help="print a sample input file and exit")
    args = ap.parse_args()
    if args.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not args.team_file:
        ap.error("team_file is required (or use --sample)")
    try:
        with open(args.team_file, "r", encoding="utf-8") as fh:
            info = json.load(fh)
    except (OSError, ValueError) as exc:
        print("Cannot read input: %s" % exc, file=sys.stderr)
        return 2
    res = build(info)
    if args.format == "json":
        print(json.dumps(res, indent=2))
    elif args.format == "plan":
        print("\n".join("%d. %s" % (i, s) for i, s in enumerate(plan(res["tree"]), 1)))
    else:
        print("Space: %s (%s, %d people, %d pages)" % (res["space"], res["type"], res["team_size"], count(res["tree"])))
        print("\n".join(render_tree(res["tree"])))
        p = res["permissions"]
        print("\nAdmins: %s\nContributors: %s\nViewers: %s" % (", ".join(p["admins"]), ", ".join(p["contributors"]), ", ".join(p["viewers"])))
        for r in p["restrictions"]:
            print("Restriction: " + r)
        print("\nRecommendations:")
        for r in res["recommendations"]:
            print("- " + r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
