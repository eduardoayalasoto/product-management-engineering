# Index, inbox, archive and audit

How the structure stays true over time. Use it when: you set up `INDEX.md`, run the weekly clean, close an initiative or audit a folder.

## INDEX.md

One table at the product root (`assets/index.md`) listing every category and ID folder. Keep the column headers exactly: `ID | Folder | Owner | Status | Last review`. Statuses: `active`, `paused`, `closing`, `archived`. The audit reads the first column, so an ID missing from the index is an error and an indexed ID with no folder is a warning.

Owners are roles or names the user gives; never invent one: write `[pending: assign]`.

## Weekly

1. Empty `00-inbox`: each item gets an ID folder, or is listed for deletion.
2. Check `INDEX.md` rows whose last review is older than the review cycle (default 90 days) and ask the owner to confirm or archive.

## Archiving

An initiative is a candidate when its goal is met or cancelled, or when it has had no change for 90 days (the audit lists it). Steps:

1. Confirm closure with the owner; capture the closing evidence (`/pm:records`).
2. Propose the move `10-projects/1N-<name>` to `90-archive/1N-<name>` and the index rows set to `archived`.
3. After approval, move. IDs are never reused, so old references stay valid.
4. Archived content is read only; to reopen, start a new initiative and link the old one.

## Audit

Run it at each milestone and before a report: `python -I scripts/folder_standard.py audit <root>`.

- Errors: names outside the convention, duplicated IDs, depth over four, IDs missing from the index, an absent `INDEX.md`.
- Warnings: loose files at the root, subfolders inside an ID, an old inbox, stale initiatives.

Findings become queue items when the orchestrator runs (`/pm:orchestration`).

## How you can tell it worked

- `audit` exits with 0 and each of its warnings has an owner or a date to resolve.
- Every archived initiative has a closing record and index rows marked `archived`.
- The inbox has no item older than a week.
