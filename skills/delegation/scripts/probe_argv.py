#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Print exactly what a program receives, after the shell has finished with your command.

When an argument might be split, re-quoted, path-converted or decoded differently
by Git Bash, PowerShell 5.1, PowerShell 7 or the classic command prompt, measure
it instead of reasoning about it. Put this script where the real program would
go, in the same shell, with the same arguments:

    python -I probe_argv.py -c.section.key=value
    python -I probe_argv.py /repos/owner/name      # Git Bash path conversion

It prints one JSON object: the arguments as received, the working directory and
the encodings Python chose for this process's pipes (what a hook or a tool
reading your output will get). Exit code: 0, always. Standard library only,
no network. Every argument is data; `--help` is the only option handled.
"""
import json
import os
import sys

if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
    print(__doc__.strip())
    sys.exit(0)

print(json.dumps({
    "argv": sys.argv[1:],
    "cwd": os.getcwd(),
    "stdin_encoding": getattr(sys.stdin, "encoding", None),
    "stdout_encoding": getattr(sys.stdout, "encoding", None),
    "stderr_encoding": getattr(sys.stderr, "encoding", None),
    "PYTHONUTF8": os.environ.get("PYTHONUTF8"),
    "MSYS_NO_PATHCONV": os.environ.get("MSYS_NO_PATHCONV"),
}, ensure_ascii=True))
