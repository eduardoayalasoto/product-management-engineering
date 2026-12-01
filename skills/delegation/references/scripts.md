# Checker scripts for agent instructions and Windows machines

Purpose: four small standard-library Python scripts that check what a delegated or long-running agent depends on: how big its instruction files are, whether anything it should read is unreachable, whether text files were silently damaged, and what a shell really passed to a program.

Use it when you maintain instruction files (`references/agent-instructions.md`), run agents on Windows (`references/windows-shell.md`), or want a cheap check in a test gate.

## Scripts

All four are in `scripts/`, need Python 3.9 or later, use only the standard library, make no network calls, and print usage with `python -I <script> --help`. Run them with `-I` (isolated mode) so a stray module in the working directory is never imported. Copy a script into the repository you are checking and run that copy in the gate.

| Script | What it does | Exit codes |
|---|---|---|
| `scripts/check_budgets.py` | Reads `budgets.json` at the repository root (a map from a path or glob to a word limit). Counts words per file, fails when a file is over its limit or a key matches no file, and lists every `(review YYYY-MM)` marker whose month has passed so the rule is re-earned or deleted | 0 all within budget; 1 over budget, unmatched key, or missing or unreadable `budgets.json` |
| `scripts/check_reachable.py` | Starts at the entry files every session loads (`AGENTS.md` by default; pass `--entry` for another name), follows markdown links, backticked paths and `@file.md` imports, and reports markdown files under the scope directories that no chain reaches. A directory reference reaches its `README.md`, `SKILL.md` or `INDEX.md`, or else its direct `.md` files | 0 everything reachable (or `--why` found a chain); 1 unreachable files (or `--why` found none); 2 usage error |
| `scripts/check_text.py` | Flags mojibake (UTF-8 decoded as a Windows code page and written back), a UTF-8 byte-order mark, CRLF line endings, bare carriage returns and invalid UTF-8. Skips binary files. Never repairs mojibake; `--fix-crlf` converts CRLF to LF and changes nothing else | 0 no problems; 1 at least one file has a problem |
| `scripts/probe_argv.py` | Prints one JSON object with the arguments the program received, its working directory and its pipe encodings, to measure what a shell did to a command | always 0 |

### Usage

```
python -I scripts/check_budgets.py --root . [--today YYYY-MM]
python -I scripts/check_reachable.py <repo> [--entry FILE] [--scope DIR] [--exclude GLOB] [--why FILE]
python -I scripts/check_text.py FILE_OR_DIR ... | --changed [REPO] | --fix-crlf FILE ... | --self-test
python -I scripts/probe_argv.py <the same arguments the real command gets>
```

- **check_budgets.** Example `budgets.json`: `{"AGENTS.md": 3000, "docs/payments.md": 1000}`. A file matched by several keys takes the first. Past review dates are reported but do not fail the run, so one run reads them all. Use it so instruction files cannot grow unnoticed; the budget on the always-loaded file is the one that matters (`references/agent-instructions-rules.md`).
- **check_reachable.** Defaults: entry `AGENTS.md` (repeat `--entry` for others); scope `docs/` and `knowledge/` where they exist. Use `--exclude` for data files such as raw captures, repeatable `--scope` for other folders, and `--why docs/TESTS.md` to print the chain that reaches a file. Each unreachable file needs a reference from the file an agent has open when the rule applies, or is proposed to the owner for retirement (`references/agent-instructions-router.md`).
- **check_text.py.** `--changed` checks the modified and untracked files of a repository (needs git). `--crlf-ok .bat,.cmd` lists the extensions where CRLF is accepted (default `.bat` and `.cmd`). `--self-test` runs built-in cases that show each detector firing and the clean cases staying quiet. When it reports mojibake, restore the file from the last good version and redo the edit; do not try to reverse the encoding.
- **probe_argv.py.** Put it where the real program would go, in the same shell with the same arguments, for example a leading-slash argument to see Git Bash's path conversion or a bare `-c.section.key=value` token to see whether PowerShell splits it (`references/windows-shell.md`).

## How you can tell it worked

- `python -I scripts/check_text.py --self-test` prints PASS for every case and `0 failure(s)`.
- A deliberately oversized file makes `check_budgets.py` exit 1 and name the file; a file nothing links to makes `check_reachable.py` exit 1 and name it.
- `probe_argv.py` run in the shell your agent uses prints the arguments exactly as you intended them to arrive.
