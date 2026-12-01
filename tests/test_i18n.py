"""Tests for the localization framework: runtime.json loading and scripts/i18n.py."""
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
sys.path.insert(0, str(REPO / "scripts"))
import core  # noqa: E402
import i18n  # noqa: E402


def run(*args):
    return subprocess.run([sys.executable, "-I", str(REPO / "scripts" / "i18n.py"), *args], capture_output=True, text=True, encoding="utf-8")


class RuntimeLocaleTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        loc = self.tmp / "locales" / "fr"
        loc.mkdir(parents=True)
        (loc / "runtime.json").write_text(json.dumps({
            "messages": {"overdue": "En retard ou à traiter aujourd'hui", "title": "Anticipateur", "risk_coming": "Risque {id} ({lvl}) se déclenche le {d} (dans {n} j) · {t}"},
            "aliases": {"risks": {"risk": ["risque (cause → événement → effet)"], "score": ["score"], "status": ["statut"], "triggers_on": ["se déclenche le"],
                                   "next_review": ["prochaine revue"], "owner": ["responsable"], "mitigation": ["atténuation"], "early_signal": ["signal précoce"], "plan_b": ["plan b"]}},
            "level_names": {"critical": "critique"},
            "closed_statuses": {"risks": ["fermé"]},
        }, ensure_ascii=False), encoding="utf-8")
        self.root = self.tmp / "proj"
        (self.root / ".pm").mkdir(parents=True)
        (self.root / "r.md").write_text(
            "| ID | Risque (cause → événement → effet) | Catégorie | P | I | Score | Signal précoce | Se déclenche le | Atténuation | Plan B | Responsable | Prochaine revue | Statut |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
            "| R-001 | Parce que X, Y | Calendrier | 4 | 4 | 16 | s | 2026-03-09 | m | b | Chef | 2026-03-01 | Ouvert |\n"
            "| R-002 | Parce que Z | Calendrier | 2 | 2 | 4 | s | — | m | b | Chef | 2026-03-20 | Fermé |\n", encoding="utf-8")
        (self.root / ".pm" / "profile.json").write_text(json.dumps({"name": "x", "language": "fr-CA", "paths": {"risks": "r.md"}}), encoding="utf-8")
        core.load_locales(self.tmp / "locales")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_new_language_needs_no_code(self):
        prof = core.load_profile(self.root)
        self.assertEqual(core.lang_of(prof), "fr")  # fr-CA falls back to its base language
        rows = core.read_rows(self.root / "r.md", "risks")
        self.assertEqual(len(rows), 2)
        out = core.diagnose(self.root, prof, dt.date(2026, 3, 4))
        self.assertTrue(any("se déclenche le 2026-03-09" in x and "critique" in x for x in out["coming"]), out["coming"])
        self.assertTrue(any("R-001" in x for x in out["overdue"]))
        self.assertFalse(any("R-002" in x for x in out["coming"] + out["overdue"]))  # closed in French
        text = core.render_diagnosis(out, prof, dt.date(2026, 3, 4))
        self.assertIn("Anticipateur", text)
        self.assertIn("En retard ou à traiter aujourd'hui", text)

    def test_missing_messages_fall_back_to_english(self):
        self.assertEqual(core.MSG["fr"]["nothing"], core.MSG["en"]["nothing"])

    def test_unknown_language_is_english(self):
        self.assertEqual(core.lang_of({"language": "xx-YY"}), "en")


class ScriptTest(unittest.TestCase):
    def test_list_and_status(self):
        self.assertIn("es", run("list").stdout)
        out = run("status", "es").stdout
        self.assertIn("source files", out)

    def test_tasks_is_valid_json_with_rules(self):
        data = json.loads(run("tasks", "es", "--batch-kb", "40").stdout)
        self.assertEqual(data["locale"], "es")
        self.assertTrue(data["rules"])
        self.assertEqual(data["files"], sum(len(b["files"]) for b in data["batches"]))

    def test_install_overlays_translations_on_english(self):
        dest = Path(tempfile.mkdtemp()) / "skills"
        try:
            r = run("install", "es", "--dest", str(dest))
            self.assertEqual(r.returncode, 0, r.stderr)
            risks = (dest / "risks" / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("Cómo saber que funcionó", risks)
            self.assertTrue((dest / "start" / "SKILL.md").exists())
            self.assertTrue(list((dest / "scrum" / "scripts").glob("*.py")))  # scripts always come from the source
        finally:
            shutil.rmtree(dest.parent, ignore_errors=True)

    def test_init_creates_a_complete_skeleton(self):
        tmp = Path(tempfile.mkdtemp())
        old = i18n.REPO
        try:
            i18n.REPO = tmp
            class A:  # noqa: D401
                lang, name, closing = "pt", "Português", "Como saber que funcionou"
            i18n.cmd_init(A)
            loc = tmp / "locales" / "pt"
            for f in ("runtime.json", "glossary.json", "meta.json", "manifest.json"):
                self.assertTrue((loc / f).exists(), f)
            rt = json.loads((loc / "runtime.json").read_text(encoding="utf-8"))
            self.assertIn("risks", rt["aliases"])
            self.assertIn("overdue", rt["messages"])
            self.assertEqual(json.loads((loc / "meta.json").read_text(encoding="utf-8"))["closing_heading"], "Como saber que funcionou")
        finally:
            i18n.REPO = old
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
