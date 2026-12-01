"""Walks the six phases of the real-world scenario (an 8-week mobile feature launch) with the plugin's own tools.

No tracker, documentation tool or identity system is involved: everything runs on Markdown files.
Run: python -m unittest discover -s tests
"""
import datetime as dt
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp" / "pm_registry"))
sys.path.insert(0, str(REPO / "scripts"))
import core  # noqa: E402
import scaffold  # noqa: E402

D = dt.date


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


BUDGET_H = ["ID", "Item", "Category", "Phase", "Planned", "Committed", "Spent", "Forecast", "Variance", "Owner", "Status", "Notes"]
SPRINT_H = ["Sprint", "Goal", "Start", "End", "Capacity", "Committed", "Completed", "Carried over", "Health", "Notes"]
IMP_H = ["ID", "Impediment", "Raised on", "Raised by", "Impact", "Owner", "Escalated to", "Escalated on", "Resolved on", "Status", "Resolution"]


class ScenarioTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.root = scaffold.create("Social Login", str(cls.tmp)).resolve()
        prof_path = cls.root / ".pm" / "profile.json"
        prof = json.loads(prof_path.read_text(encoding="utf-8"))
        prof["timeline"] = {"start": "2026-03-02", "end": "2026-04-27", "currency": "USD"}
        prof["paths"]["progress_boards"] = ["boards/delivery.md"]
        prof["current_stage"] = "plan"
        prof_path.write_text(json.dumps(prof, indent=2), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def prof(self):
        return core.load_profile(self.root)

    def write(self, rel, text):
        (self.root / rel).write_text(text, encoding="utf-8")

    # ---- Phase 1: project initiation (charter, RACI, budget, scope) ----
    def test_1_initiation(self):
        self.assertTrue((self.root / ".pm" / "profile.json").exists())
        raci = core.raci_check(self.root, self.prof())
        self.assertTrue(raci["ok"], raci)
        who = core.raci_who(self.root, self.prof(), "scope change")["matches"][0]
        self.assertEqual(who["accountable"], ["Sponsor"])
        self.assertEqual(who["address_first"], "Sponsor")
        # budget of 50,000 entered through the registry tool, previewed first
        self.write("registers/budget.md", "# Budget\n\n" + table(BUDGET_H, []))
        items = [("Design", "Services", "Build", 5000), ("Backend", "People", "Build", 15000), ("Mobile", "People", "Build", 20000),
                 ("QA", "People", "Validate", 7000), ("Contingency", "Reserve", "All", 3000)]
        for name, cat, phase, amount in items:
            preview = core.registry_add(self.root, self.prof(), "budget", {"item": name, "category": cat, "phase": phase,
                                        "planned": amount, "committed": 0, "spent": 0, "forecast": amount, "owner": "Project lead", "status": "Planned"})
            self.assertFalse(preview["applied"])
            core.registry_add(self.root, self.prof(), "budget", {"item": name, "category": cat, "phase": phase, "planned": amount,
                              "committed": 0, "spent": 0, "forecast": amount, "owner": "Project lead", "status": "Planned"}, confirm=True)
        s = core.budget_summary(self.root, self.prof(), D(2026, 3, 2), percent_complete=0)
        self.assertEqual(s["totals"]["planned"], 50000)
        self.assertEqual(s["variance"], 0)

    # ---- Phase 2: system setup (templates, tracker/docs/access guidance exists) ----
    def test_2_system_setup(self):
        for tpl in ("user-story", "bug-report", "spike", "sprint-planning", "sprint-retrospective", "technical-design-doc",
                    "api-integration-guide", "meeting-notes", "handoff-package"):
            self.assertTrue((self.root / "templates" / f"{tpl}.md").exists(), tpl)
        for skill in ("work-system-setup", "access-control", "project-management", "scrum"):
            self.assertTrue((REPO / "skills" / skill / "SKILL.md").exists(), skill)

    # ---- Phase 3: sprint execution (capacity check, stand-ups, blocker escalated and solved the same day) ----
    def test_3_sprint_and_blocker(self):
        self.write("registers/sprints.md", "# Sprints\n\n" + table(SPRINT_H, []))
        self.write("registers/impediments.md", "# Impediments\n\n" + table(IMP_H, []))
        added = core.registry_add(self.root, self.prof(), "sprints", {"goal": "Complete the first integration", "start": "2026-03-02",
                                  "end": "2026-03-13", "capacity": 20, "committed": 21, "completed": 0, "carried_over": 0, "health": "Green"}, confirm=True)
        self.assertEqual(added["id"], "Sprint 1")
        diag = core.diagnose(self.root, self.prof(), D(2026, 3, 4))
        self.assertTrue(any("above capacity" in x for x in diag["delivery"]), diag["delivery"])
        # day 3: blocker raised; left unattended it is flagged the next day
        imp = core.registry_add(self.root, self.prof(), "impediments", {"impediment": "API keys needed from the provider", "raised_on": "2026-03-04",
                                "raised_by": "Backend", "impact": "Blocks 8 points", "owner": "Scrum lead", "status": "Open"}, confirm=True)
        self.assertEqual(imp["id"], "I-001")
        late = core.diagnose(self.root, self.prof(), D(2026, 3, 5))
        self.assertTrue(any("without escalation" in x for x in late["delivery"]), late["delivery"])
        # escalated to the project lead and resolved the same day
        core.registry_update(self.root, self.prof(), "impediments", "I-001", {"escalated_to": "Project lead", "escalated_on": "2026-03-04",
                             "status": "Escalated"}, confirm=True)
        core.registry_update(self.root, self.prof(), "impediments", "I-001", {"resolved_on": "2026-03-04", "status": "Resolved",
                             "resolution": "Keys provided the same day"}, confirm=True)
        clean = core.diagnose(self.root, self.prof(), D(2026, 3, 10))
        self.assertFalse([x for x in clean["delivery"] if "Impediment" in x])
        self.assertFalse([x for x in clean["defects"] if "I-001" in x])
        self.assertEqual(core.registry_list(self.root, self.prof(), "impediments", open_only=True)["count"], 0)

    # ---- Phase 4: sprint review and retrospective metrics ----
    def test_4_review_metrics(self):
        self.test_3_sprint_and_blocker()
        core.registry_update(self.root, self.prof(), "sprints", "Sprint 1", {"completed": 20, "carried_over": 1}, confirm=True)
        core.registry_add(self.root, self.prof(), "sprints", {"goal": "Second platform", "capacity": 21, "committed": 21, "completed": 22,
                          "carried_over": 0, "health": "Green"}, confirm=True)
        m = core.sprint_metrics(self.root, self.prof())
        self.assertEqual(m["velocity"], [20, 22])
        self.assertEqual(m["sprints"][0]["commitment_accuracy"], 95.2)
        self.assertEqual(m["trend"], "up")
        self.assertEqual(m["average_velocity"], 21.0)

    # ---- Phase 5: mid-project executive report (week 4: budget spent vs total, timeline, risk, delivery) ----
    def test_5_executive_report_data(self):
        self.test_4_review_metrics()
        self.write("boards/delivery.md", "# Delivery\n\n" + table(["Story", "Status"], [(f"S-{i}", "Done" if i <= 8 else "In progress") for i in range(1, 11)]))
        self.write("registers/budget.md", "# Budget\n\n" + table(BUDGET_H, [
            ("B-001", "Design", "Services", "Build", 5000, 5000, 5000, 5000, 0, "Project lead", "Spent", ""),
            ("B-002", "Backend", "People", "Build", 15000, 15000, 10000, 15000, 0, "Project lead", "Committed", ""),
            ("B-003", "Mobile", "People", "Build", 20000, 20000, 10000, 20000, 0, "Project lead", "Committed", ""),
            ("B-004", "QA", "People", "Validate", 7000, 0, 0, 7000, 0, "Project lead", "Planned", ""),
            ("B-005", "Contingency", "Reserve", "All", 3000, 0, 0, 3000, 0, "Project lead", "Planned", "")]))
        core.registry_add(self.root, self.prof(), "risks", {"risk": "Because the provider is slow to issue keys, delays could repeat, and the beta slips",
                          "category": "External dependency", "p": 4, "i": 4, "early_signal": "Keys not delivered by sprint start", "triggers_on": "2026-04-01",
                          "mitigation": "Request credentials before each sprint", "plan_b": "Use test credentials", "owner": "Project lead",
                          "next_review": "2026-04-06", "status": "Open"}, confirm=True)
        week = core.weekly_data(self.root, self.prof(), D(2026, 3, 30))
        b = week["budget_summary"]
        self.assertEqual((b["spent_percent"], b["elapsed_percent"]), (50.0, 50.0))
        self.assertEqual(b["percent_complete"], 80.0)
        self.assertEqual((b["cpi"], b["spi"]), (1.6, 1.6))
        self.assertFalse(week["budget_flags"])
        self.assertEqual(week["sprint_metrics"]["average_velocity"], 21.0)
        self.assertTrue(any("R-001" in x or "R-" in x for x in week["critical_risks"]))
        self.assertEqual(week["open_impediments"], [])

    # ---- Phase 6: closure (budget outcome) and post-launch tracking ----
    def test_6_closure(self):
        self.test_5_executive_report_data()
        self.write("registers/budget.md", "# Budget\n\n" + table(BUDGET_H, [
            ("B-001", "Design", "Services", "Build", 5000, 5000, 5000, 5000, 0, "Project lead", "Spent", ""),
            ("B-002", "Backend", "People", "Build", 15000, 15000, 15000, 15000, 0, "Project lead", "Spent", ""),
            ("B-003", "Mobile", "People", "Build", 20000, 20000, 19000, 19000, 1000, "Project lead", "Spent", ""),
            ("B-004", "QA", "People", "Validate", 7000, 7000, 7000, 7000, 0, "Project lead", "Spent", ""),
            ("B-005", "Contingency", "Reserve", "All", 3000, 0, 2000, 2000, 1000, "Project lead", "Spent", "")]))
        self.write("boards/delivery.md", "# Delivery\n\n" + table(["Story", "Status"], [(f"S-{i}", "Done") for i in range(1, 11)]))
        s = core.budget_summary(self.root, self.prof(), D(2026, 4, 27), percent_complete=100)
        self.assertEqual(s["spent_percent"], 96.0)
        self.assertEqual(s["variance"], 2000)
        self.assertTrue(core.diagnose(self.root, self.prof(), D(2026, 4, 27))["budget"] == [])
        for ref in ("measure-operate/references/project-closure.md", "measure-operate/references/benefits-tracking.md",
                    "stakeholders/references/executive-report.md", "definition/references/project-charter.md"):
            self.assertTrue((REPO / "skills" / ref).exists(), ref)

    def test_budget_overrun_is_flagged(self):
        self.write("registers/budget.md", "# Budget\n\n" + table(BUDGET_H, [
            ("B-001", "Build", "People", "Build", 10000, 10000, 9000, 14000, -4000, "Project lead", "Committed", "")]))
        diag = core.diagnose(self.root, self.prof(), D(2026, 3, 16))
        self.assertTrue(any("exceeds the planned budget" in x for x in diag["budget"]), diag["budget"])
        self.assertTrue(any("ahead of the schedule" in x for x in diag["budget"]), diag["budget"])

    def test_raci_rules(self):
        self.write("stakeholders/raci-matrix.md", "# RACI\n\n" + table(["Deliverable", "Sponsor", "Lead", "Dev"], [
            ("Charter", "A", "A", "C"), ("Plan", "I", "C", "C")]))
        r = core.raci_check(self.root, self.prof())
        problems = {(i.get("row"), i["problem"]) for i in r["issues"]}
        self.assertIn(("Charter", "accountable"), problems)
        self.assertIn(("Plan", "accountable"), problems)
        self.assertIn(("Plan", "no_responsible"), problems)

    # ---- the six roles of the scenario exist as agents ----
    def test_roles_exist_as_agents(self):
        for role in ("senior-pm", "scrum-master", "tracker-admin", "docs-curator", "access-admin", "template-librarian"):
            text = (REPO / "agents" / f"{role}.md").read_text(encoding="utf-8")
            self.assertIn(f"name: {role}", text, role)
            self.assertIn("## How you can tell it worked", text, role)


if __name__ == "__main__":
    unittest.main()
