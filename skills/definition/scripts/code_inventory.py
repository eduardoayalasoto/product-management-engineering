#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Inventory a code folder as raw material for a requirements document written from existing code.

    python -I code_inventory.py PROJECT_DIR [--json] [--max-files 3000]
    python -I code_inventory.py --sample

Walks the folder (skipping dependency, build and version-control folders) and lists, by pattern:
screens and route definitions, API handlers, outgoing calls, enumerations and constant maps, data
models, signs that data is faked (delayed promises, mock folders), translation folders, and
unfinished markers. It reads files, never runs them, and never writes. Matching is by regular
expression, so the result is a map to check against the code, not a finished inventory: every
row needs a person to confirm its meaning and its business purpose. Standard library only.
"""
import argparse
import json
import re
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

SKIP = {"node_modules", ".git", "venv", ".venv", "dist", "build", "__pycache__", ".next", "target", "vendor", "coverage"}
EXT = {".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".py", ".java", ".kt", ".go", ".rb", ".php", ".cs", ".html", ".json"}
PATTERNS = {
    "route_definitions": re.compile(r"""(?:path\s*[:=]\s*|<Route[^>]*path=|\bpath\()\s*\{?['"](/?[\w\-/:.*\[\]{}]*)['"]"""),
    "api_handlers": re.compile(r"""(?:@(?:\w+\.)?(?:get|post|put|patch|delete|route)\s*\(\s*['"]([^'"]*)['"]|\b(?:app|router)\.(?:get|post|put|patch|delete)\s*\(\s*['"]([^'"]+)['"])""", re.I),
    "outgoing_calls": re.compile(r"""\b(?:fetch|axios(?:\.\w+)?|http\.\w+|requests\.\w+|client\.\w+)\s*\(\s*[`'"]([^`'"]*)[`'"]""", re.I),
    "enumerations": re.compile(r"""^\s*(?:export\s+)?(?:enum\s+(\w+)|class\s+(\w+)\((?:\w+\.)?(?:Enum|IntEnum|TextChoices|IntegerChoices)\)|const\s+([A-Z][A-Z0-9_]{2,})\s*=\s*[\[{])""", re.M),
    "data_models": re.compile(r"""^\s*(?:@Entity[^\n]*\n\s*)?(?:export\s+)?class\s+(\w+)\s*\((?:[\w.]*(?:Model|Base|BaseModel|Schema|Serializer)[\w.]*)\)|^\s*@Entity""", re.M),
    "unfinished": re.compile(r"\b(?:TODO|FIXME|TBD|lorem ipsum)\b", re.I),
}
MOCK = re.compile(r"setTimeout\s*\([^)]*\)|Promise\.resolve\s*\(|\bmock(?:s|ed)?\b|__mocks__|fixtures?\b", re.I)
VALIDATION = re.compile(r"\b(?:required|maxlength|minlength|max_length|min_length|pattern|validate\w*)\b", re.I)
SCREEN_DIRS = {"pages", "views", "routes", "screens", "app"}
SAMPLE_FILES = {
    "src/routes.ts": "const routes = [{ path: '/accounts', title: 'Accounts' }, { path: '/orders/:id' }];\n",
    "src/pages/accounts/index.tsx": "const STATUS = { ACTIVE: 1, BLOCKED: 2 };\nfetch('/api/accounts');\n// TODO empty state\n",
    "api/views.py": "@router.get('/api/accounts')\ndef accounts(): ...\nclass Status(Enum):\n    OPEN = 1\n",
    "api/models.py": "class Order(models.Model):\n    name = models.CharField(max_length=20)\n",
    "src/mock/data.ts": "export const rows = () => new Promise(r => setTimeout(() => r([]), 300));\n",
}


def scan(root, max_files):
    out = defaultdict(list)
    screens, mock_files, i18n, count = [], [], [], 0
    for p in sorted(root.rglob("*")):
        if any(part in SKIP for part in p.relative_to(root).parts):
            continue
        rel = p.relative_to(root).as_posix()
        if p.is_dir():
            if p.name in ("locales", "i18n", "translations"):
                i18n.append(rel)
            continue
        if p.suffix not in EXT:
            continue
        count += 1
        if count > max_files:
            out["notes"].append(f"stopped after {max_files} files")
            break
        parts = set(p.relative_to(root).parts[:-1])
        if parts & SCREEN_DIRS and p.suffix in {".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".html"}:
            screens.append(rel)
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for key, rx in PATTERNS.items():
            for m in rx.finditer(text):
                val = next((g for g in m.groups() if g), m.group(0).strip()[:40]) if m.groups() else m.group(0).strip()[:40]
                out[key].append({"file": rel, "value": val})
        if MOCK.search(text) and p.suffix != ".json":
            mock_files.append(rel)
        v = len(VALIDATION.findall(text))
        if v:
            out["validation_hints"].append({"file": rel, "count": v})
    out["screens_by_folder"] = [{"file": f} for f in screens]
    out["possible_fake_data"] = [{"file": f} for f in sorted(set(mock_files))]
    out["translation_folders"] = [{"folder": f} for f in i18n]
    out["files_scanned"] = count
    return dict(out)


def show(inv):
    print(f"files scanned: {inv.get('files_scanned', 0)}")
    for key in ["screens_by_folder", "route_definitions", "api_handlers", "outgoing_calls", "enumerations",
                "data_models", "possible_fake_data", "translation_folders", "validation_hints", "unfinished", "notes"]:
        rows = inv.get(key, [])
        print(f"\n## {key.replace('_', ' ')} ({len(rows)})")
        for r in rows[:25]:
            print("  - " + ", ".join(f"{k}: {v}" for k, v in r.items()) if isinstance(r, dict) else "  - " + str(r))
        if len(rows) > 25:
            print(f"  ... {len(rows) - 25} more (use --json for all)")
    print("\nNext: confirm each row in the code, name each screen or endpoint in business words, and mark anything "
          "uncertain as to be confirmed.")


def main():
    ap = argparse.ArgumentParser(description="Map a code folder for writing requirements from code.")
    ap.add_argument("dir", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-files", type=int, default=3000)
    ap.add_argument("--sample", action="store_true", help="scan a small built-in project in a temporary folder")
    a = ap.parse_args()
    if a.sample:
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        for rel, body in SAMPLE_FILES.items():
            f = root / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(body, encoding="utf-8")
    elif a.dir and Path(a.dir).is_dir():
        root = Path(a.dir)
    else:
        ap.error("give a project folder or --sample")
    inv = scan(root, a.max_files)
    print(json.dumps(inv, indent=2)) if a.json else show(inv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
