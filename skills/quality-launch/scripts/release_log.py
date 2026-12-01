#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Create or verify a release run log: one ordered checklist with evidence at every step.

    python -I release_log.py new --version 1.4.0 [--steps FILE] [--out FILE]
    python -I release_log.py check LOG.md

`new` prints (or writes) a "Release run" section. The default steps are generic; pass
--steps with one step per line to use your own list. `check` reads a log and exits 1
when a step is neither done with evidence nor skipped with a reason, so a skipped step
is always written down. Standard library only; no network.
"""
import argparse
import re
import sys
from pathlib import Path

DEFAULT_STEPS = [
    "Working tree clean and pushed; read the status, never assumed",
    "Full applicable gate run on the exact version; exit code read from the log",
    "No suite flaking; any red run kept beside its green re-run",
    "Independent review of the whole unreleased range; last round clean",
    "Documents describe the product as it is (check mode, no mismatch left)",
    "Public copy re-read against what ships",
    "Changelog section and version written; the version is a patch unless the owner said otherwise",
    "Backlog swept; every entry whose trigger fired is acted on or re-set",
    "Owner preview done; every suite that did not run named",
    "Owner's explicit go received in the chat",
    "Back end released and verified before any client that needs it",
    "Client or package built from the tag; every artifact attached",
    "Version polled until served; listing described as live only then",
    "Installations in the field read, not the rollout summary",
    "Release history section written; log closed with versions and evidence paths",
]
LINE = re.compile(r"^- \[(?P<mark>[ xX~])\] (?P<n>\d+)\. (?P<text>.*)$")


def new(version, steps):
    out = [f"## Release run: {version}", "",
           "Tick a step only with evidence (a version id, an exit code, a report path). "
           "Mark a skipped step [~] and write the reason after `skipped:`.", ""]
    for i, s in enumerate(steps, 1):
        out.append(f"- [ ] {i}. {s} | evidence: ")
    out.append("")
    return "\n".join(out)


def check(path):
    bad = 0
    seen = 0
    for no, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        m = LINE.match(raw)
        if not m:
            continue
        seen += 1
        text = m.group("text")
        mark = m.group("mark")
        evidence = text.split("evidence:", 1)[1].strip() if "evidence:" in text else ""
        reason = text.split("skipped:", 1)[1].strip() if "skipped:" in text else ""
        if mark == " ":
            print(f"line {no}: step {m.group('n')} is open")
            bad += 1
        elif mark in "xX" and not evidence:
            print(f"line {no}: step {m.group('n')} is ticked without evidence")
            bad += 1
        elif mark == "~" and not reason:
            print(f"line {no}: step {m.group('n')} is skipped without a reason")
            bad += 1
    if not seen:
        print("no checklist steps found")
        return 1
    print(f"{seen} steps read, {bad} problems")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="print a new release run log")
    n.add_argument("--version", required=True)
    n.add_argument("--steps", help="file with one step per line")
    n.add_argument("--out", help="write here instead of stdout")
    c = sub.add_parser("check", help="verify a log")
    c.add_argument("log")
    a = ap.parse_args()
    if a.cmd == "new":
        if a.steps:
            steps = [l.strip() for l in Path(a.steps).read_text(encoding="utf-8").splitlines() if l.strip()]
        else:
            steps = DEFAULT_STEPS
        text = new(a.version, steps)
        if a.out:
            Path(a.out).write_text(text, encoding="utf-8")
        else:
            sys.stdout.write(text)
        return 0
    return check(a.log)


if __name__ == "__main__":
    sys.exit(main())
