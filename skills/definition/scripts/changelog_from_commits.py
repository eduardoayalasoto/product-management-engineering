#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Group commit subjects into changelog sections by their conventional prefix.

    python -I changelog_from_commits.py --stdin [--format markdown|text]
    git log --pretty=format:%s v1.0..HEAD | python -I changelog_from_commits.py --stdin
    python -I changelog_from_commits.py --range v1.0..HEAD       (needs git on the path)
    python -I changelog_from_commits.py --sample

Prefixes recognised: feat, fix, perf, docs, refactor, test, build, ci, style, chore, revert; an optional
scope in parentheses and a breaking-change mark ("!") are accepted. Subjects with no prefix go under
Other. Output is a draft for the maintainer to rewrite in user language; commit subjects are not
release notes. Standard library only; the only external call is the read-only git log you ask for.
"""
import argparse
import re
import shutil
import subprocess
import sys
from collections import defaultdict

SECTIONS = [("feat", "Features"), ("fix", "Fixes"), ("perf", "Performance"), ("docs", "Documentation"),
            ("refactor", "Refactors"), ("test", "Tests"), ("build", "Build"), ("ci", "Continuous integration"),
            ("style", "Style"), ("chore", "Chores"), ("revert", "Reverts")]
SAMPLE = ["feat: add saved filters to the list view", "feat(export)!: change the default file format",
          "fix: stop the page crashing on an empty import", "fix(calendar): correct the time zone offset",
          "docs: update the interface reference", "perf: speed up the user list query",
          "chore: update dependencies", "tidy the readme"]
PREFIX = re.compile(r"^(" + "|".join(k for k, _ in SECTIONS) + r")(\([^)]*\))?(!)?:\s*(.*)$", re.I)


def group(subjects):
    out, breaking = defaultdict(list), []
    for s in subjects:
        m = PREFIX.match(s)
        key = m.group(1).lower() if m else "other"
        text = m.group(4) if m else s
        out[key].append(text)
        if m and m.group(3):
            breaking.append(text)
    return out, breaking


def render(out, breaking, fmt):
    lines = ["# Changelog draft", ""] if fmt == "markdown" else []
    if breaking:
        lines += (["## Breaking changes"] if fmt == "markdown" else ["BREAKING CHANGES"]) + [("- " if fmt == "markdown" else "* ") + b for b in breaking] + [""]
    for key, title in SECTIONS + [("other", "Other")]:
        if out.get(key):
            lines += [("## " + title) if fmt == "markdown" else title.upper()]
            lines += [("- " if fmt == "markdown" else "* ") + t for t in out[key]] + [""]
    return "\n".join(lines).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description="Draft a changelog from commit subjects.")
    ap.add_argument("--stdin", action="store_true", help="read one subject per line from standard input")
    ap.add_argument("--range", help="git range such as v1.0..HEAD")
    ap.add_argument("--format", choices=["markdown", "text"], default="markdown")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        subj = SAMPLE
    elif a.stdin:
        subj = [l.strip() for l in sys.stdin if l.strip()]
    elif a.range:
        if not shutil.which("git"):
            print("error: git not found; use --stdin", file=sys.stderr)
            return 2
        r = subprocess.run(["git", "log", "--pretty=format:%s", a.range], capture_output=True, text=True, timeout=30)
        if r.returncode:
            print("error:", r.stderr.strip(), file=sys.stderr)
            return 2
        subj = [l.strip() for l in r.stdout.splitlines() if l.strip()]
    else:
        ap.error("use --stdin, --range or --sample")
    if not subj:
        print("no commits found", file=sys.stderr)
        return 0
    print(render(*group(subj), a.format), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
