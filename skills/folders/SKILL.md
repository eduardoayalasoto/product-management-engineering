---
name: folders
description: "Use when a product or project folder must be created, is messy, or someone cannot find a document: sets one standard for folder structure and file names that anyone can read at a glance. PARA lifecycle at the top (inbox, projects, areas, resources, archive), decimal IDs below (11.04), folder names that say what the work is (screaming structure), one naming convention, an INDEX.md with owner and review date per folder, and rules to archive. Includes a script that previews the tree, audits an existing folder and proposes what to archive; it never moves, renames or deletes on its own."
---

# Folders: one structure and one naming standard

Everyone should open a product folder and know what is being done, what is active and where to put things. This skill gives the collaboration-friendly answer: **PARA** for the life cycle, **decimal IDs** so any folder can be cited ("see 12.04"), and **names that scream the purpose** (`risks-and-dependencies`, not `docs2`).

## The standard in one screen

```
<product>/
  00-inbox/                      unsorted; emptied every week
  10-projects/                   work with an end date
    11-<initiative>/
      11.01-discovery   11.02-definition   11.03-planning   11.04-risks-and-dependencies
      11.05-meetings    11.06-decisions    11.07-quality-and-launch   11.08-reports
  20-areas/                      ongoing responsibilities, no end date
    21-governance   22-budget   23-operations-and-support   24-stakeholders
  30-resources/                  reference: templates, research, glossary
  90-archive/                    closed work, read only, IDs never reused
  INDEX.md                       every category and ID: owner, status, last review
  .pm/                           profile (profile.json, profile.md)
```

In Spanish the folder names are `inbox`, `proyectos`, `areas`, `recursos`, `archivo` and the ID folders `descubrimiento`, `definicion`, `planeacion`, and so on; the IDs are identical.

## Flow

1. **Preview**: `python -I scripts/folder_standard.py plan --product "<name>" --initiative "<name>" --lang <en|es>` prints the tree. Show it to the user.
2. **Create** only after approval: the same command with `--dest <folder> --apply --confirm`. It refuses a non-empty target.
3. **Adopt an existing folder**: run `audit`, show the findings, propose a move list (old path, new path, reason) and wait for approval before touching anything. Do not move files yourself unless the user approves that list.
4. **Keep it healthy**: weekly empty the inbox; at each milestone run `audit`; archive what closed (`references/index-and-lifecycle.md`).

## Rules

- Folders are for **purpose and life cycle**, never for file type (`pdfs/`, `misc/`).
- Depth is at most 4 levels below the product; content lives in ID folders, which hold files, not folders. Use labels in the INDEX instead of nesting.
- A project belongs in `10-` only while it has an end date. No end date means an area.
- IDs are permanent: never renumber, never reuse an archived ID.
- Every category and ID is in `INDEX.md` with an owner. A folder with no owner goes to the project lead.
- Moves, renames and deletions are proposals first. Nothing is sent or published.
- Names follow `references/naming.md`; when the profile (`.pm/profile.md`) states a different rule, the profile wins.

## References

| File | Use it when |
|---|---|
| `references/structure.md` | Choosing what goes where; PARA decisions; adding an initiative or an area; how it maps to the registers and ceremonies of this plugin |
| `references/naming.md` | Naming a folder or file, dates, versions, document types |
| `references/index-and-lifecycle.md` | Keeping `INDEX.md`, the weekly inbox, archiving, the audit |
| `references/scripts.md` | Running `plan`, `audit` and `next-id` |
| `assets/index.md` | The `INDEX.md` template |

## Related skills

`/pm:work-system-setup` (documentation space inside a tool), `/pm:records` (SSOT and registers), `/pm:profile-setup` (paths in the profile), `/pm:orchestration` (queues the audit).

## How you can tell it worked

- A new person finds the current plan, the latest decision and the latest report in under two minutes without asking.
- `audit` reports zero errors; warnings are either fixed or listed with an owner.
- Every category and ID has an owner and a review date in `INDEX.md`.
- The inbox is empty at the end of the week.
