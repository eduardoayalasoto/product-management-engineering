# Strategy scripts

Purpose: a command-line check for a cascade of objectives and key results. Plain Python 3.9 or later, standard library only, no network, nothing written to disk.
Use it when: you hold a set of company, product and team objectives and want to see broken links, gaps, overload and badly written key results before the review meeting.

| Script | Does | Typical call | Exit codes |
|---|---|---|---|
| `scripts/okr_alignment.py` | Scores vertical, horizontal, coverage and balance alignment; lints objective and key result counts, owners, baselines, targets and task-like key results | `python -I scripts/okr_alignment.py cascade.json` | 0 pass, 2 below 60 or lint found, 3 unreadable |

Run `python -I scripts/okr_alignment.py --help`, or `--sample` to see a built-in cascade with one broken parent link.

## Input shape

A JSON file with `levels`: an ordered list from the top (for example company, product, team). Each level has `name` and `objectives`. Each objective has `id`, `title`, `owner`, `krs` (a list with `title`, `baseline`, `target`); every level below the first has `parent` (an id one level up); the lowest level also has `team`. Weights, targets and the meaning of each score are in `references/okr-cascade.md`.

## Limits

- Titles are compared as text; a duplicate goal worded differently is not detected.
- The task-like test looks at the first word of a key result only.
- The score checks structure, not whether the goals are the right ones. A perfect score on a wrong strategy is still wrong (`references/strategy-types.md`).

## How you can tell it worked

- The script runs with `--help` and `--sample` without errors.
- Findings from a real run were fixed in the cascade, or recorded with a reason, before the review.
