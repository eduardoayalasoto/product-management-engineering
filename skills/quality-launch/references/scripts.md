# Scripts

Purpose: three standard-library Python 3.9+ helpers that make the mechanical parts of review and release repeatable. None uses the network, none edits a product file, and each runs with `python -I <script> --help`. Each is adapted from an MIT-licensed project; see NOTICE.md.

Use it when: you need the subject of a review round computed rather than described, a release run log created or checked, or a coverage map's cited tests verified to exist.

## review_subject.py

Writes everything a fresh reviewer must read, from version history, into one file inside the repository's git directory (never committed), and prints its path and line count.

```
python -I scripts/review_subject.py --cwd <repo> --subject <range> [--net] [--exclude GLOB ...] [--out FILE]
```

- `--subject` is `A..B`, `<sha>^!`, or a bare head reference (the whole history: every file the head holds plus every line its history removed, for a first release; the first commit is included).
- The file always ends with the uncommitted tree: tracked changes and each untracked file with its content up to a size cap, because an untracked file is how a change goes unreviewed.
- A range containing merges gets the cumulative diff, since a log with patches hides what a merge changed. `--net` replaces per-commit patches with the cumulative diff (for code written then removed inside the range). `--exclude` is repeatable and leaves out paths that are not the change.
- It refuses an empty range with a clean tree (nothing in the range is not nothing to review), warns when untracked files dominate, and sets the neutral reading options (no color, no replaced references, large-file threshold raised) so personal configuration cannot change what the reviewer reads.
- Give the file to the reviewer with the five-part brief (`references/independent-review.md`); delete it when the round ends.

## release_log.py

Creates and verifies the "Release run" log of `references/release-runbook.md`.

```
python -I scripts/release_log.py new --version 1.4.0 [--steps FILE] [--out FILE]
python -I scripts/release_log.py check LOG.md
```

- `new` prints a numbered checklist (`- [ ] 3. step | evidence:`). The default fifteen steps are generic; `--steps` takes one step per line to use your own.
- `check` exits 1 when a step is open, ticked without evidence, or marked `[~]` without a reason after `skipped:`. A release is not closed while it exits 1.

## coverage_check.py

A mechanical first pass of the coverage-map check in `references/coverage-map.md`; it writes nothing and runs no tests.

```
python -I scripts/coverage_check.py MAP.md [--root DIR] [--require-evidence-line]
```

- Collects backticked paths that look like test files and reports those missing under `--root` (default: the map's folder).
- Reports table rows marked "existing" that cite no test path, and, with the flag, a missing "Evidence as of" line near the top.
- It cannot tell whether a test asserts the rule; that reading remains the reviewer's job (`references/derive-tests.md`, check mode).

## How you can tell it worked

- Each script prints usage under `python -I <script> --help` and exits 0.
- A review round's subject file lists the untracked files of the working tree, and `release_log.py check` exits 0 only when every step has evidence or a recorded skip.
- `coverage_check.py` exits 1 when the map cites a test that does not exist.
