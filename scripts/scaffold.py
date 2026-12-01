#!/usr/bin/env python3
"""Create the folder structure and starter files for a new product.

Usage: python -I scripts/scaffold.py "<Product name>" --dest <folder>

Creates <dest>/<Product name>/ with a `.pm/profile.json` and `.pm/profile.md` to fill in,
the living registers (risks, dependencies, assumptions, changes, decisions), an SSOT,
folders for ceremonies, meetings and boards, and a deliverables matrix. Nothing is overwritten:
if the folder exists, the script stops.
"""
import argparse
import datetime as dt
import json
import shutil
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"

FILES = [  # (asset in skills/, destination)
    ("risks/assets/risk-register.md", "registers/risks.md"),
    ("dependencies/assets/dependency-register.md", "registers/dependencies.md"),
    ("records/assets/assumption-register.md", "registers/assumptions.md"),
    ("records/assets/change-register.md", "registers/changes.md"),
    ("records/assets/decision-log.md", "registers/decision-log.md"),
    ("records/assets/ssot.md", "SSOT.md"),
    ("profile-setup/assets/profile.md", ".pm/profile.md"),
    ("stakeholders/assets/stakeholder-map.md", "stakeholders/stakeholder-map.md"),
    ("stakeholders/assets/communication-plan.md", "stakeholders/communication-plan.md"),
    ("quality-launch/assets/qa-delivery-checklist.md", "quality/qa-delivery-checklist.md"),
    ("quality-launch/assets/approvals.md", "quality/approvals.md"),
    ("budget/assets/budget-register.md", "registers/budget.md"),
    ("work-system-setup/assets/sprint-register.md", "registers/sprints.md"),
    ("work-system-setup/assets/impediment-register.md", "registers/impediments.md"),
    ("stakeholders/assets/raci-matrix.md", "stakeholders/raci-matrix.md"),
    ("orchestration/assets/run-queue.md", "registers/queue.md"),
    ("writing/assets/voice-and-tone.md", ".pm/voice.md"),
]
REGISTERS = ("registers/",)
TEMPLATES = ["epic", "user-story", "bug-report", "spike", "sprint-planning", "sprint-retrospective", "technical-design-doc",
             "api-integration-guide", "meeting-notes", "handoff-package"]
DIRS = ["ceremonies/planning", "ceremonies/review", "meetings", "boards", "plan", "archive"]


def strip_table_rows(text):
    """Keep every table's header and separator, drop its example rows: a register must start empty, not with sample data."""
    out, in_table, seen_sep = [], False, False
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            if not in_table:
                in_table, seen_sep = True, False
                out.append(line)
            elif not seen_sep:
                seen_sep = True
                out.append(line)
            continue
        in_table = False
        out.append(line)
    return "\n".join(out)


def create(name, dest, today=None):
    """Create the structure and return the project root. `today` (YYYY-MM-DD) replaces {{DATE}}; default is the machine's date."""
    a = argparse.Namespace(name=name, dest=dest)
    root = Path(a.dest).expanduser().resolve() / a.name
    if root.exists():
        raise SystemExit(f"{root} already exists: choose another name or destination.")
    today = today or dt.date.today().isoformat()
    for d in DIRS:
        (root / d).mkdir(parents=True)
    for src, dst in FILES:
        text = (SKILLS / src).read_text(encoding="utf-8").replace("{{PROJECT_NAME}}", a.name).replace("{{DATE}}", today)
        if dst.startswith(REGISTERS):
            text = strip_table_rows(text)
        out = root / dst
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    (root / "templates").mkdir(exist_ok=True)
    for tpl in TEMPLATES:
        text = (SKILLS / "work-system-setup" / "assets" / f"{tpl}.md").read_text(encoding="utf-8")
        (root / "templates" / f"{tpl}.md").write_text(text, encoding="utf-8")
    (root / "plan" / "deliverables-matrix.md").write_text(
        f"# Deliverables matrix · {a.name}\n\n| Deliverable | Stage | Status | Approver |\n|---|---|---|---|\n", encoding="utf-8")
    (root / "plan" / "work-plan.md").write_text(f"# Work plan · {a.name}\n\nCreated {today}. Milestones, phases and the critical path go here (see `/pm:project-management`).\n", encoding="utf-8")
    (root / "ceremonies" / "index.md").write_text("# Ceremonies index\n\n- Current planning: —\n", encoding="utf-8")
    profile = json.loads((SKILLS / "profile-setup/assets/profile.example.json").read_text(encoding="utf-8"))
    profile.update({"name": a.name, "product": "[describe the product and who it is for]", "current_stage": "discover", "parallel_stages": []})
    profile["paths"] = {
        "risks": "registers/risks.md", "dependencies": "registers/dependencies.md", "assumptions": "registers/assumptions.md",
        "changes": "registers/changes.md", "decisions": "registers/decision-log.md", "plan": "plan/work-plan.md", "ssot": "SSOT.md",
        "meetings_dir": "meetings", "progress_boards": [], "deliverables_matrix": "plan/deliverables-matrix.md",
        "budget": "registers/budget.md", "sprints": "registers/sprints.md", "impediments": "registers/impediments.md",
        "raci": "stakeholders/raci-matrix.md", "queue": "registers/queue.md", "voice": ".pm/voice.md"}
    profile["orchestration"] = {"wip_limit": 3, "stale_days": 3}
    profile["languages"] = {"internal": "en-US", "product": "en-US", "stakeholders": "en-US"}
    profile["timeline"] = {"start": None, "end": None, "currency": None}
    profile["calendar"] = {"holidays": [], "breaks": []}
    profile["milestones"] = []
    profile["limits"] = {"writable_paths": ["."]}
    (root / ".pm" / "profile.json").write_text(json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Created {root}\nNext: run /pm:profile-setup to fill .pm/profile.json and .pm/profile.md, then /pm:start.")
    return root


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("--dest", default=".")
    ap.add_argument("--today", help="YYYY-MM-DD used for dates in the templates (default: today)")
    a = ap.parse_args()
    create(a.name, a.dest, a.today)


if __name__ == "__main__":
    main()
