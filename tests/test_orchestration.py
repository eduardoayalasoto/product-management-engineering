"""Tests for the run queue, skill criteria and the compliance audit (the orchestrator's tools)."""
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
H = ["ID", "Skill", "Purpose", "Depends on", "Inputs", "Expected output", "Closing evidence", "Status", "Queued on", "Started on", "Closed on", "Owner"]


def queue_md(rows):
    out = ["# Run queue", "", "| " + " | ".join(H) + " |", "|" + "---|" * len(H)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


class OrchestrationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = scaffold.create("Orchestrated", str(self.tmp)).resolve()
        pj = self.root / ".pm" / "profile.json"
        prof = json.loads(pj.read_text(encoding="utf-8"))
        prof["paths"]["queue"] = "registers/queue.md"
        prof["current_stage"] = "plan"
        pj.write_text(json.dumps(prof), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def prof(self):
        return core.load_profile(self.root)

    def write(self, rows):
        (self.root / "registers" / "queue.md").write_text(queue_md(rows), encoding="utf-8")

    def row(self, i, skill, status, deps="—", evidence="—", started="—", closed="—"):
        return (f"Q-{i:03d}", skill, "purpose", deps, "—", "output", evidence, status, "2026-03-02", started, closed, "Project lead")

    def test_skill_criteria_come_from_the_skill(self):
        c = core.skill_criteria("risks")
        self.assertTrue(c["criteria"], c)
        self.assertTrue(all(isinstance(x, str) and x for x in c["criteria"]))
        self.assertIn("error", core.skill_criteria("../etc"))
        self.assertIn("error", core.skill_criteria("no-such-skill"))

    def test_every_skill_has_closing_criteria(self):
        for skill in core.known_skills():
            self.assertTrue(core.skill_criteria(skill)["criteria"], skill)

    def test_queue_next_respects_dependencies_and_returns_criteria(self):
        self.write([self.row(1, "risks", "Queued", deps="Q-002"), self.row(2, "dependencies", "Queued")])
        n = core.queue_next(self.root, self.prof())
        self.assertEqual(n["next"]["id"], "Q-002")
        self.assertTrue(n["criteria"]["criteria"])
        self.write([self.row(1, "risks", "Queued", deps="Q-002"),
                    self.row(2, "dependencies", "Closed", evidence="registers/dependencies.md", closed="2026-03-03")])
        self.assertEqual(core.queue_next(self.root, self.prof())["next"]["id"], "Q-001")

    def test_wip_limit_blocks_new_work(self):
        rows = [self.row(i, s, "Running", started="2026-03-03") for i, s in ((1, "risks"), (2, "dependencies"), (3, "budget"))]
        self.write(rows + [self.row(4, "records", "Queued")])
        n = core.queue_next(self.root, self.prof())
        self.assertIsNone(n["next"])
        self.assertIn("WIP", n["reason"])

    def test_audit_flags_the_defects_an_auditor_must_catch(self):
        self.write([
            self.row(1, "risks", "Closed", evidence="—", closed="2026-03-03"),
            self.row(2, "budget", "Running", started="2026-02-20"),
            self.row(3, "dependencies", "Closed", deps="Q-004", evidence="file", closed="2026-03-03"),
            self.row(4, "records", "Queued"),
            self.row(5, "capacity-changes", "Skipped"),
            self.row(6, "scrum", "Blocked"),
            self.row(7, "not-a-skill", "Queued"),
        ])
        a = core.audit_queue(self.root, self.prof(), D(2026, 3, 10))
        text = " | ".join(f["text"] for f in a["findings"])
        self.assertIn("Closed without closing evidence", text)
        self.assertIn("Running since 2026-02-20", text)
        self.assertIn("Closed while Q-004 is not closed", text)
        self.assertIn("Skipped without a reason", text)
        self.assertIn("Blocked with no blocker named", text)
        self.assertIn("does not exist in the plugin", text)
        self.assertEqual(a["findings"][0]["severity"], "high")
        self.assertFalse(a["ok"])

    def test_stage_coverage_asks_for_missing_skills(self):
        self.write([self.row(1, "risks", "Queued")])
        a = core.audit_queue(self.root, self.prof(), D(2026, 3, 10))
        text = " | ".join(f["text"] for f in a["findings"])
        self.assertIn("Stage «plan» normally needs /pm:budget", text)
        self.assertNotIn("needs /pm:risks", text)

    def test_clean_queue_passes(self):
        self.write([self.row(i, s, "Closed", evidence="evidence", closed="2026-03-03")
                    for i, s in enumerate(["project-management", "risks", "dependencies", "budget", "capacity-changes", "work-system-setup"], 1)])
        a = core.audit_queue(self.root, self.prof(), D(2026, 3, 10))
        self.assertTrue(a["ok"], a["findings"])

    def test_registry_tools_work_with_the_queue_kind(self):
        self.write([])
        res = core.registry_add(self.root, self.prof(), "queue", {"skill": "risks", "purpose": "log the risks", "expected": "register updated",
                                "status": "Queued", "queued_on": "2026-03-02", "owner": "Project lead"}, confirm=True)
        self.assertEqual(res["id"], "Q-001")
        core.registry_update(self.root, self.prof(), "queue", "Q-001", {"status": "Running", "started_on": "2026-03-03"}, confirm=True)
        row = core.registry_list(self.root, self.prof(), "queue")["rows"][0]
        self.assertEqual((row["status"], row["started_on"]), ("Running", "2026-03-03"))

    def test_diagnosis_includes_the_queue_section(self):
        self.write([self.row(1, "risks", "Queued")])
        out = core.diagnose(self.root, self.prof(), D(2026, 3, 10))
        self.assertTrue(any("Next runnable: Q-001" in x for x in out["queue"]), out["queue"])


if __name__ == "__main__":
    unittest.main()
