#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Write a review subject: everything a fresh reviewer must read, computed from git.

    python -I review_subject.py --cwd <repo> --subject <range> [--net] [--exclude GLOB ...] [--out FILE]

<range> is A..B, <sha>^!, or a bare ref such as HEAD (every file the ref holds plus
every line its history removed, for a first release). The file also lists the
uncommitted tree: tracked changes and each untracked file with its content, because an
untracked file is how a change goes unreviewed. The file goes inside the git directory,
which is never committed. Standard library only; no network; read-only on the tree.
"""
import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

INLINE_LIMIT = 200_000
WARN_LINES = 20_000


def git(cwd, *args, raw=False):
    # Neutral settings so user config cannot change what the reviewer reads.
    pre = ["--no-replace-objects", "-c", "core.bigFileThreshold=512m", "-c", "color.ui=never"]
    p = subprocess.run(["git", *pre, *args], cwd=str(cwd), capture_output=True, stdin=subprocess.DEVNULL)
    out = p.stdout.decode("utf-8", "replace")
    if not raw:
        out = out.replace("\r\n", "\n")
    if p.returncode != 0:
        sys.exit(f"[review_subject] git {' '.join(args)} failed: {p.stderr.decode('utf-8', 'replace').strip()}")
    return out


def ends(rng):
    """(start, end) for the diff of a range; start '' means the empty tree."""
    if rng and ".." not in rng and not any(c in rng for c in "^~ "):
        return "", rng
    if rng.endswith("^!"):
        return rng[:-2] + "^1", rng[:-2]
    if ".." in rng and "..." not in rng:
        a, b = rng.split("..", 1)
        return a or "HEAD", b or "HEAD"
    return None


def build(cwd, rng, net, exclude):
    spec = ["--", *(f":(top,glob,exclude){g}" for g in exclude)] if exclude else []
    e = ends(rng)
    whole = bool(e) and not e[0]
    if net and (whole or not e):
        sys.exit("[review_subject] --net needs an A..B or <sha>^! subject")
    empty = git(cwd, "hash-object", "-t", "tree", "--stdin").strip() if whole else ""
    parts = [f"# Review subject: {rng}\n"]
    if whole:
        parts += [git(cwd, "log", "--format=%h %ad %an  %s", "--date=short", rng),
                  "\n# Every file the ref holds\n",
                  git(cwd, "diff", "--no-ext-diff", "--stat", "-p", empty, rng, *spec),
                  "\n# Lines its history removed (each once per file)\n"]
        seen, path, shown = set(), "", ""
        for line in git(cwd, "log", "-p", "-m", "-U0", "--reverse", "--no-renames", "--format=commit %h",
                        rng, *spec, raw=True).split("\n"):
            if line.startswith("diff --git "):
                path = line
            elif line.startswith("-") and not line.startswith("---") and (path, line) not in seen:
                seen.add((path, line))
                if shown != path:
                    parts.append(path + "\n")
                    shown = path
                parts.append(line + "\n")
    elif net:
        parts += [git(cwd, "log", "--oneline", rng, *spec), f"\n# Cumulative diff {e[0]}..{e[1]}\n",
                  git(cwd, "diff", "--no-ext-diff", "--stat", "-p", e[0], e[1], *spec)]
    else:
        parts.append(git(cwd, "log", "--root", "--stat", "-p", rng, *spec))
        merges = git(cwd, "rev-list", "--merges", rng).split()
        if merges and e:
            parts += ["\n# Cumulative diff (the range holds merge commits, whose edits `log -p` hides)\n",
                      git(cwd, "diff", "--no-ext-diff", "--stat", "-p", e[0], e[1], *spec)]
    status = git(cwd, "status", "--porcelain", "-uall", *spec)
    parts += ["\n# Working tree (uncommitted)\n", status or "(clean)\n",
              git(cwd, "diff", "--no-ext-diff", "--no-textconv", "HEAD", *spec)]
    inlined = 0
    for entry in git(cwd, "status", "--porcelain", "-z", "-uall", *spec, raw=True).split("\0"):
        if not entry.startswith("?? "):
            continue
        rel = entry[3:]
        f = Path(cwd) / rel
        try:
            if not f.is_file() or f.stat().st_size > INLINE_LIMIT:
                parts.append(f"\n# Untracked: {rel} (not inlined; open it by path)\n")
                continue
            data = f.read_bytes()
        except OSError as err:
            parts.append(f"\n# Untracked: {rel} (unreadable: {err})\n")
            continue
        if b"\0" in data[:8192]:
            parts.append(f"\n# Untracked file: {rel} (binary; open it by path)\n")
        else:
            body = data.decode("utf-8", "replace")
            inlined += body.count("\n") + 1
            parts.append(f"\n# Untracked file: {rel}\n{body}")
    text = "".join(parts)
    if inlined > WARN_LINES:
        sys.stderr.write(f"[review_subject] warning: untracked files add {inlined} lines; if they are not "
                         "part of the change, ignore or remove only what this session generated.\n")
    if "(clean)" in text and not git(cwd, "log", "-1", "--format=%h", rng, *spec).strip():
        sys.exit(f"[review_subject] {rng} has no commits and the tree is clean: nothing in that range "
                 "does not mean nothing to review.")
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--cwd", required=True, help="repository to read")
    ap.add_argument("--subject", required=True, help="A..B, <sha>^! or a bare ref")
    ap.add_argument("--net", action="store_true", help="cumulative diff instead of per-commit patches")
    ap.add_argument("--exclude", action="append", default=[], metavar="GLOB", help="repo-root glob to leave out")
    ap.add_argument("--out", help="write here instead of inside the git directory")
    a = ap.parse_args()
    cwd = Path(a.cwd)
    gd = git(cwd, "rev-parse", "--absolute-git-dir").strip()
    text = build(cwd, a.subject, a.net, tuple(a.exclude))
    out = Path(a.out) if a.out else Path(gd) / f"review-subject-{int(time.time())}.diff"
    out.write_text(text, encoding="utf-8")
    print(f"{out}  ({text.count(chr(10)) + 1} lines)")


if __name__ == "__main__":
    main()
