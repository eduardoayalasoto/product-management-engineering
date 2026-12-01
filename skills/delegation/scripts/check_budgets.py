#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Word budgets and review dates for an agent's instruction files.

Reads budgets.json at the repository root, for example:
    {"AGENTS.md": 3000, "docs/payments.md": 1000}
A key is a path or a glob relative to the root; a file matched by several keys
takes the first. For each file the script

  a. counts words (like `wc -w`) and fails when the count is over the budget,
     or when a key matches no file;
  b. lists every "(review YYYY-MM)" whose month has passed, so the rule is
     earned again or deleted.

Exit codes: 0 when every file is within its budget; 1 when a file is over
budget, a key matches nothing, or budgets.json is missing. Past review dates
are listed but do not fail, so one run can read them all.
Standard library only; reads files, writes nothing, needs no network.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

REVIEW = re.compile(r"\(review (\d{4})-(\d{2})\)")


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Check word budgets and review dates for instruction files.",
        epilog="Exit 0 when all files are within budget, 1 otherwise.",
    )
    ap.add_argument("--root", default=".", help="repository root holding budgets.json (default: .)")
    ap.add_argument("--today", help="YYYY-MM to check review dates against (default: this month)")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    cfg = root / "budgets.json"
    if not cfg.exists():
        print(f"no budgets.json in {root}", file=sys.stderr)
        return 1
    try:
        budgets = json.loads(cfg.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"cannot read budgets.json: {exc}", file=sys.stderr)
        return 1
    month = args.today or dt.date.today().strftime("%Y-%m")

    seen, over = {}, 0
    for key, limit in budgets.items():
        matched = [p for p in sorted(root.glob(key)) if p.is_file()]
        if not matched:
            print(f"NONE  no file matches {key}")
            over += 1
        for path in matched:
            if path not in seen:
                seen[path] = (key, int(limit))
    if not seen:
        print("budgets.json matches no file", file=sys.stderr)
        return 1

    for path, (key, limit) in seen.items():
        text = path.read_text(encoding="utf-8")
        words = len(text.split())
        rel = path.relative_to(root).as_posix()
        mark = "OVER" if words > limit else "ok"
        over += words > limit
        print(f"{mark:4}  {words:6} / {limit:<6} {rel}")
        for n, line in enumerate(text.splitlines(), 1):
            for y, m in REVIEW.findall(line):
                if f"{y}-{m}" < month:
                    print(f"      past review {y}-{m}: {rel}:{n}")
    print(f"result: {'ok' if not over else f'{over} file(s) over budget or unmatched'}")
    return 1 if over else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
