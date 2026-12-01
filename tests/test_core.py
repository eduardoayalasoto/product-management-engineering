"""Tests for pm-registry core and the MCP server. Run: python -m unittest discover -s tests"""
import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "mcp" / "pm_registry"))
import core  # noqa: E402

TODAY = dt.date(2026, 3, 4)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "proj"
        shutil.copytree(REPO / "examples" / "acme-orders", self.root, ignore=shutil.ignore_patterns("desktop.ini", "__pycache__"))
        self.profile = core.load_profile(self.root)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class DiagnoseTests(Base):
    def test_overdue_and_escalation(self):
        out = core.diagnose(self.root, self.profile, TODAY)
        self.assertTrue(any("D-001" in x for x in out["overdue"]))
        self.assertTrue(any("D-001" in x for x in out["escalate"]))
        self.assertTrue(any("R-001" in x for x in out["overdue"]))  # review overdue
        self.assertTrue(any("D-001" in x for x in out["recurring"]))
        self.assertEqual(out["counts"], {"risks": 3, "dependencies": 3})

    def test_defects_flag_incomplete_rows(self):
        out = core.diagnose(self.root, self.profile, TODAY)
        self.assertTrue(any("R-003: no owner" in x for x in out["defects"]))
        self.assertTrue(any("D-002" in x and "no committed date" in x for x in out["defects"]))

    def test_calendar_and_milestones(self):
        out = core.diagnose(self.root, self.profile, TODAY)
        self.assertTrue(any("2026-03-16" in x for x in out["calendar"]))
        self.assertTrue(any("Beta with ten pilot users" in x for x in out["milestones"]))

    def test_missing_planning_is_reported(self):
        out = core.diagnose(self.root, self.profile, dt.date(2026, 3, 11))
        self.assertTrue(any("planning for the week" in x for x in out["overdue"]))

    def test_index_must_mention_current_planning(self):
        (self.root / "ceremonies" / "index.md").write_text("# empty\n", encoding="utf-8")
        out = core.diagnose(self.root, self.profile, TODAY)
        self.assertTrue(any("does not mention" in x for x in out["defects"]))

    def test_spanish_headers_and_messages(self):
        reg = self.root / "registers" / "risk-register.md"
        reg.write_text(
            "| ID | Riesgo (causa → evento → efecto) | Categoría | P | I | Puntaje | Señal temprana | Se dispara el | Mitigación | Plan B | Dueño | Próxima revisión | Estado |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
            "| R-001 | Porque falta X, pasa Y | Cronograma | 4 | 4 | 16 | s | 2026-03-05 | m | b | Producto | 2026-03-01 | Abierto |\n",
            encoding="utf-8")
        self.profile["language"] = "es"
        out = core.diagnose(self.root, self.profile, TODAY)
        self.assertTrue(any("revisión vencida" in x for x in out["overdue"]))


class RegistryTests(Base):
    def test_add_previews_without_writing(self):
        before = (self.root / "registers" / "risk-register.md").read_text(encoding="utf-8")
        res = core.registry_add(self.root, self.profile, "risks", {"risk": "Because A, B, C", "p": 3, "i": 3, "owner": "Product"})
        self.assertFalse(res["applied"])
        self.assertEqual(res["id"], "R-004")
        self.assertEqual(before, (self.root / "registers" / "risk-register.md").read_text(encoding="utf-8"))

    def test_add_confirm_writes_and_computes_score(self):
        res = core.registry_add(self.root, self.profile, "risks", {"risk": "Because A, B, C", "p": 3, "i": 5, "owner": "Product"}, confirm=True)
        self.assertTrue(res["applied"])
        rows = core.read_rows(self.root / "registers" / "risk-register.md", "risks")
        new = [r for r in rows if r["id"] == "R-004"][0]
        self.assertEqual(new["score"], "15")
        self.assertIn("high/critical risk without plan_b", res["warnings"])

    def test_closed_table_rows_are_not_mixed(self):
        core.registry_add(self.root, self.profile, "risks", {"risk": "x", "p": 1, "i": 1}, confirm=True)
        text = (self.root / "registers" / "risk-register.md").read_text(encoding="utf-8")
        self.assertLess(text.index("R-004"), text.index("## Closed"))

    def test_update_dependency_date_counts_a_move(self):
        res = core.registry_update(self.root, self.profile, "dependencies", "D-003", {"committed_for": "2026-03-20"}, confirm=True)
        self.assertEqual(res["changes"]["moves"], "1")
        row = [r for r in core.read_rows(self.root / "registers" / "dependency-register.md", "dependencies") if r["id"] == "D-003"][0]
        self.assertEqual(row["committed_for"], "2026-03-20")
        self.assertEqual(row["original_date"], "2026-03-12")

    def test_update_risk_recomputes_score(self):
        res = core.registry_update(self.root, self.profile, "risks", "R-002", {"p": 4}, confirm=True)
        self.assertEqual(res["changes"]["score"], "16")

    def test_update_unknown_id(self):
        self.assertIn("error", core.registry_update(self.root, self.profile, "risks", "R-999", {"p": 1}))

    def test_list_filters(self):
        r = core.registry_list(self.root, self.profile, "dependencies", critical_only=True)
        self.assertEqual({x["id"] for x in r["rows"]}, {"D-001", "D-003"})

    def test_log_append_is_append_only(self):
        path = self.root / "registers" / "decision-log.md"
        before = path.read_text(encoding="utf-8")
        core.log_append(self.root, self.profile, "decisions", "Chose X over Y.", TODAY, confirm=True)
        after = path.read_text(encoding="utf-8")
        self.assertTrue(after.startswith(before))
        self.assertIn("### 2026-03-04", after)

    def test_path_escape_is_blocked(self):
        with self.assertRaises(ValueError):
            core.safe_path(self.root, "../outside.md")


class MeetingsAndBoardsTests(Base):
    def test_scan_read_log(self):
        scan = core.meetings_scan(self.root, self.profile, since_days=30, today=TODAY)
        self.assertEqual((scan["count"], scan["unprocessed"]), (1, 1))
        rel = scan["meetings"][0]["path"]
        self.assertIn("sandbox", core.meetings_read(self.root, rel)["text"])
        core.meetings_log(self.root, rel, "3 items", {"actions": 1}, today=TODAY, confirm=True)
        self.assertEqual(core.meetings_scan(self.root, self.profile, 30, TODAY)["unprocessed"], 0)

    def test_progress_and_matrix(self):
        b = core.progress_read(self.root, self.profile)["boards"][0]
        self.assertEqual((b["rows"], b["done"], b["percent_done"]), (4, 1, 25.0))
        m = core.matrix_read(self.root, self.profile)
        self.assertEqual(m["returned"], 3)
        self.assertEqual(len(m["rows"]), 3)

    def test_weekly_bundle(self):
        w = core.weekly_data(self.root, self.profile, TODAY)
        self.assertEqual(w["week"]["monday"], "2026-03-02")
        self.assertTrue(w["critical_risks"])


class McpProtocolTests(Base):
    def rpc(self, *messages):
        p = subprocess.run([sys.executable, "-I", str(REPO / "mcp" / "pm_registry" / "server.py")],
                           input="\n".join(json.dumps(m) for m in messages) + "\n", capture_output=True, text=True, encoding="utf-8",
                           env={"PM_PROJECT_ROOT": str(self.root), "SYSTEMROOT": "C:\\Windows", "PATH": ""}, timeout=30)
        return [json.loads(l) for l in p.stdout.splitlines() if l.strip()]

    def test_handshake_list_and_call(self):
        out = self.rpc(
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "pm_diagnose", "arguments": {"today": "2026-03-04", "format": "json"}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "registry_add", "arguments": {"kind": "risks", "fields": {"risk": "x", "p": 1, "i": 1}}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "nope", "arguments": {}}},
        )
        by_id = {m["id"]: m for m in out}
        self.assertEqual(by_id[1]["result"]["serverInfo"]["name"], "pm-registry")
        names = {t["name"] for t in by_id[2]["result"]["tools"]}
        self.assertTrue({"pm_diagnose", "registry_list", "registry_add", "registry_update", "log_append", "meetings_scan",
                         "meetings_read", "meetings_log", "progress_read", "matrix_read", "weekly_data"} <= names)
        diag = json.loads(by_id[3]["result"]["content"][0]["text"])
        self.assertTrue(any("D-001" in x for x in diag["overdue"]))
        self.assertIn('"applied": false', by_id[4]["result"]["content"][0]["text"])
        self.assertTrue(by_id[5]["result"]["isError"])
        self.assertEqual(len(out), 5)  # the notification gets no reply


if __name__ == "__main__":
    unittest.main()
