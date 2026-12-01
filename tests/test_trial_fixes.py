"""Regression tests for the friction found when a real assistant ran the plugin (scaffold samples, in-progress sprints,
sprint rhythm, dependency dates, RACI overload)."""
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


class TrialFixes(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = scaffold.create("Trial", str(self.tmp), today="2026-03-02").resolve()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def prof(self, **patch):
        pj = self.root / ".pm" / "profile.json"
        d = json.loads(pj.read_text(encoding="utf-8"))
        for k, v in patch.items():
            if isinstance(v, dict) and isinstance(d.get(k), dict):
                d[k].update(v)
            else:
                d[k] = v
        pj.write_text(json.dumps(d), encoding="utf-8")
        return core.load_profile(self.root)

    # 1. registers start empty, dates come from --today, the plan file exists
    def test_scaffold_registers_start_empty_and_dated(self):
        prof = core.load_profile(self.root)
        for kind in ("risks", "dependencies", "assumptions", "changes", "budget", "sprints", "impediments", "queue"):
            self.assertEqual(core.registry_list(self.root, prof, kind)["count"], 0, kind)
        self.assertIn("2026-03-02", (self.root / "registers" / "risks.md").read_text(encoding="utf-8"))
        self.assertNotIn(dt.date.today().isoformat() if dt.date.today() != D(2026, 3, 2) else "never", (self.root / "registers" / "risks.md").read_text(encoding="utf-8"))
        self.assertTrue((self.root / "plan" / "work-plan.md").exists())
        self.assertTrue((self.root / "templates" / "epic.md").exists())
        diag = core.diagnose(self.root, prof, D(2026, 3, 2))
        self.assertFalse([x for x in diag["delivery"] if "Impediment" in x or "above capacity" in x], diag["delivery"])

    # 2. a sprint in progress is unknown, never zero
    def test_sprint_in_progress_is_not_zero(self):
        prof = self.prof()
        H = ["Sprint", "Goal", "Start", "End", "Capacity", "Committed", "Completed", "Carried over", "Health", "Notes"]
        (self.root / "registers" / "sprints.md").write_text("# S\n\n" + table(H, [
            ("Sprint 1", "g", "2026-03-02", "2026-03-13", 20, 20, 19, 1, "Green", ""),
            ("Sprint 2", "g", "2026-03-16", "2026-03-27", 20, 21, "—", "—", "—", "running")]), encoding="utf-8")
        m = core.sprint_metrics(self.root, prof)
        self.assertEqual(m["velocity"], [19])
        self.assertTrue(m["sprints"][1]["in_progress"])
        self.assertIsNone(m["sprints"][1]["commitment_accuracy"])
        self.assertEqual(m["sprints"][0]["commitment_accuracy"], 95.0)
        diag = core.diagnose(self.root, prof, D(2026, 3, 18))
        self.assertFalse([x for x in diag["delivery"] if "Sprint 2" in x and "delivered" in x])

    # 3. two-week sprints: planning only in the first week, review only in the last; nothing before the start
    def test_sprint_rhythm_and_project_start(self):
        prof = self.prof(timeline={"start": "2026-03-02", "end": "2026-04-27"}, ceremonies={"sprint_weeks": 2})
        (self.root / "ceremonies" / "planning" / "planning_2026-03-02.md").write_text("# p\n", encoding="utf-8")
        (self.root / "ceremonies" / "index.md").write_text("planning_2026-03-02.md\n", encoding="utf-8")
        off_week = core.diagnose(self.root, prof, D(2026, 3, 9))
        self.assertFalse([x for x in off_week["overdue"] if "planning for the week" in x], off_week["overdue"])
        next_sprint = core.diagnose(self.root, prof, D(2026, 3, 16))
        self.assertTrue([x for x in next_sprint["overdue"] if "planning for the week" in x], next_sprint["overdue"])
        before_start = core.diagnose(self.root, prof, D(2026, 3, 3))
        self.assertFalse([x for x in before_start["overdue"] if "review for the week" in x], before_start["overdue"])
        first_week = core.diagnose(self.root, prof, D(2026, 3, 10))
        self.assertFalse([x for x in first_week["overdue"] if "review for the week of 2026-03-02" in x], first_week["overdue"])

    # 4. the original date is the first committed date, never the delivery date
    def test_received_dependency_keeps_original_date_empty(self):
        prof = self.prof()
        core.registry_add(self.root, prof, "dependencies", {"need": "keys", "from": "Provider", "unblocks": "backend", "critical": "Yes",
                          "status": "Requested", "escalate_on": "2026-03-04"}, confirm=True)
        res = core.registry_update(self.root, prof, "dependencies", "D-001", {"status": "Received", "committed_for": "2026-03-04"}, confirm=True)
        self.assertNotIn("original_date", res["changes"])
        res2 = core.registry_add(self.root, prof, "dependencies", {"need": "legal", "from": "Legal", "unblocks": "beta", "status": "Requested"}, confirm=True)
        up = core.registry_update(self.root, prof, "dependencies", res2["id"], {"committed_for": "2026-03-20", "status": "Confirmed"}, confirm=True)
        self.assertEqual(up["changes"]["original_date"], "2026-03-20")

    # 5. a sponsor accountable for many rows is normal; for nearly all rows it is overload
    def test_raci_overload_is_relative(self):
        prof = self.prof()
        rows6 = [(f"Item {i}", "A" if i <= 6 else "I", "R", "C") for i in range(1, 11)]
        (self.root / "stakeholders" / "raci-matrix.md").write_text(table(["Deliverable", "Sponsor", "Lead", "Dev"], rows6), encoding="utf-8")
        self.assertFalse([i for i in core.raci_check(self.root, prof)["issues"] if i.get("problem") == "overloaded"])
        # every row accountable to the sponsor but the lead is also marked A on none: sponsor in 10 of 10 rows
        rows10 = [(f"Item {i}", "A", "R", "C") for i in range(1, 11)]
        (self.root / "stakeholders" / "raci-matrix.md").write_text(table(["Deliverable", "Sponsor", "Lead", "Dev"], rows10), encoding="utf-8")
        self.assertTrue([i for i in core.raci_check(self.root, prof)["issues"] if i.get("problem") == "overloaded"])


if __name__ == "__main__":
    unittest.main()
