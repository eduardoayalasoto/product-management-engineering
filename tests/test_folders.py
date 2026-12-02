"""Tests for the folder standard script (plan, audit, next-id)."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "skills" / "folders" / "scripts" / "folder_standard.py"


def run(*args):
    return subprocess.run([sys.executable, "-I", str(SCRIPT), *args], capture_output=True, text=True, encoding="utf-8")


class FolderStandard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dest = Path(self.tmp.name)
        r = run("plan", "--product", "Acme Orders", "--initiative", "Launch v2", "--lang", "es",
                "--dest", str(self.dest), "--apply", "--confirm")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.root = self.dest / "acme-orders"

    def tearDown(self):
        self.tmp.cleanup()

    def test_plan_preview_creates_nothing(self):
        out = Path(self.tmp.name) / "preview"
        out.mkdir()
        r = run("plan", "--product", "X", "--initiative", "A", "--dest", str(out))
        self.assertEqual(r.returncode, 0)
        self.assertIn("11.04-risks-and-dependencies", r.stdout)
        self.assertEqual(list(out.iterdir()), [])

    def test_apply_without_confirm_is_refused(self):
        out = Path(self.tmp.name) / "noconfirm"
        out.mkdir()
        r = run("plan", "--product", "X", "--dest", str(out), "--apply")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(list(out.iterdir()), [])

    def test_apply_refuses_non_empty_target(self):
        r = run("plan", "--product", "Acme Orders", "--dest", str(self.dest), "--apply", "--confirm")
        self.assertEqual(r.returncode, 2)

    def test_fresh_tree_audits_clean(self):
        r = run("audit", str(self.root))
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("0 error(s)", r.stdout)
        self.assertTrue((self.root / "10-proyectos" / "11-launch-v2" / "11.04-riesgos-y-dependencias").is_dir())

    def test_audit_flags_bad_names_and_unknown_top_folder(self):
        (self.root / "Misc Stuff").mkdir()
        (self.root / "00-inbox" / "Notas Finales.md").write_text("x", encoding="utf-8")
        r = run("audit", str(self.root))
        self.assertEqual(r.returncode, 1)
        self.assertIn("Misc Stuff", r.stdout)
        self.assertIn("Notas Finales.md", r.stdout)

    def test_audit_flags_duplicate_id_and_missing_index_row(self):
        init = self.root / "10-proyectos" / "11-launch-v2"
        (init / "11.04-otra-cosa").mkdir()
        r = run("audit", str(self.root))
        self.assertEqual(r.returncode, 1)
        self.assertIn("ID 11.04 is also used by", r.stdout)

    def test_audit_requires_index(self):
        (self.root / "INDEX.md").unlink()
        r = run("audit", str(self.root))
        self.assertEqual(r.returncode, 1)
        self.assertIn("INDEX.md is missing", r.stdout)

    def test_audit_flags_depth(self):
        deep = self.root / "10-proyectos" / "11-launch-v2" / "11.01-descubrimiento" / "a" / "b"
        deep.mkdir(parents=True)
        (deep / "x.md").write_text("x", encoding="utf-8")
        r = run("audit", str(self.root))
        self.assertEqual(r.returncode, 1)
        self.assertIn("nested deeper", r.stdout)

    def test_stale_initiative_is_an_archive_candidate_not_an_error(self):
        old = time.time() - 200 * 86400
        for p in [self.root / "10-proyectos" / "11-launch-v2", *(self.root / "10-proyectos" / "11-launch-v2").rglob("*")]:
            os.utime(p, (old, old))
        r = run("audit", str(self.root), "--json")
        data = json.loads(r.stdout)
        self.assertTrue(any("archive candidate" in w for w in data["warnings"]))
        self.assertEqual(data["errors"], [])

    def test_next_id(self):
        self.assertEqual(run("next-id", str(self.root), "--parent", "11").stdout.strip(), "11.09")
        self.assertEqual(run("next-id", str(self.root), "--area", "10").stdout.strip(), "12")


if __name__ == "__main__":
    unittest.main()
