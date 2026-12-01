# Definition scripts

Purpose: command-line helpers for ranking a backlog, mapping an existing codebase and drafting a changelog. Plain Python 3.9 or later, standard library only, no network, nothing written to disk.
Use it when: you want a repeatable first pass to read against the evidence; the output supports a decision and never makes it.

Run each with `python -I <script> --help`; every script has a built-in sample.

| Script | Does | Typical call | Exit codes |
|---|---|---|---|
| `scripts/rice_scoring.py` | RICE ranking with fixed scales, value-versus-effort class, one-step sensitivity, period plan with a capacity buffer | `python -I scripts/rice_scoring.py items.csv --capacity 12 --buffer 0.2` | 0, 2 bad input |
| `scripts/code_inventory.py` | Pattern-based map of a code folder: screens, routes, handlers, outgoing calls, enumerations, models, signs of faked data, unfinished markers | `python -I scripts/code_inventory.py ./project --json` | 0 |
| `scripts/changelog_from_commits.py` | Groups commit subjects by conventional prefix; breaking changes first | `git log --pretty=format:%s v1.0..HEAD \| python -I scripts/changelog_from_commits.py --stdin` | 0, 2 git unavailable |

## Input and output notes

- **RICE CSV:** columns `name,reach,impact,confidence,effort`. Impact accepts massive, high, medium, low, minimal or a number; confidence accepts high, medium, low or a number (0-1 or 0-100); effort accepts xs, s, m, l, xl or person-months. Output formats are text, JSON and CSV. A "fragile" item moves two or more places when one input moves one step.
- **Code map:** it reads text files by regular expression. It will miss unusual patterns and report some false matches; every row is a prompt to open the file. It never runs the code.
- **Changelog:** only the read-only git log you request is run, and only with `--range`. The result is a draft in commit language, not release notes.

Method: `references/rice-and-capacity.md`, `references/prd-from-code.md`, `references/roadmap-communication.md`.

## How you can tell it worked

- Each script runs with `python -I <script> --help` and on its `--sample`.
- A ranking you share lists the scales and the fragile items next to the scores.
- Every row of a code map used in a document was confirmed against the source file.
