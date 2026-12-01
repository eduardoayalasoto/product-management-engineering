#!/usr/bin/env python3
"""Command-line anticipator (same logic as the pm_diagnose MCP tool).

Usage: python -I scripts/pm_diagnose.py --root <project folder> [--today YYYY-MM-DD] [--json]
The project profile is <root>/.pm/profile.json. Read-only.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mcp" / "pm_registry"))
import core  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--today")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    root = Path(a.root).resolve()
    profile = core.load_profile(root)
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    out = core.diagnose(root, profile, today)
    print(json.dumps(out, ensure_ascii=False, indent=2) if a.json else core.render_diagnosis(out, profile, today))


if __name__ == "__main__":
    main()
