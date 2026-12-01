---
name: records
description: "Use when keeping the product's single source of truth and living registers up to date: the master document (SSOT) with its session log, the registers of decisions, assumptions and scope changes, evidence levels E0-E3 for every reported fact, document versioning (MAJOR.MINOR), the checklist for propagating a change across all derived pieces, and the project changelog. Provides templates for the SSOT, decision log, assumption register and change register."
---

# SSOT, registers, versions and propagation

## Master document (SSOT)

One file at the product root, read first to learn where everything stands without opening each folder. It contains the current status, the deliverables inventory (what exists, at which stage, in what state) and the **session log**. Template: `assets/ssot.md`.

Two rules:

1. **The session log is never edited or deleted.** If something changes, add a new entry.
2. **The deliverables inventory lives inside the SSOT**, not in another file; kept apart, it drifts.

## Living registers (one per topic)

| Register | Contains | Format |
|---|---|---|
| Risks | Risks with score, signal and mitigation | `/pm:risks` |
| Dependencies | What other teams must deliver | `/pm:dependencies` |
| Assumptions | What is taken as true without evidence | `assets/assumption-register.md` |
| Decisions | What was decided, by whom, why, and what was discarded | `assets/decision-log.md` |
| Scope changes | What changed, who asked, effect on schedule and capacity | `assets/change-register.md` |
| Hours log | Hours per activity, if the client bills them | the profile's |

The risk and dependency registers belong to `/pm:risks` and `/pm:dependencies`. The profile's `paths.*` keys say where each register lives. If the profile already points to a document for a topic, use it and add the missing columns; do not create a duplicate.

`log_append` appends a dated section and is meant for narrative logs (session log, decision narrative); table-shaped logs are edited as rows.

A **management or product decision** goes in the decision log. A **technical implementation decision** (framework, library, pattern) goes in its own technical register if the profile has one; do not duplicate across the two.

## Evidence levels

Every finding, status or figure this plugin reports carries one:

| Level | Meaning | Can be reported as |
|---|---|---|
| E0 | Said from memory or inherited from another report | A question, not a fact |
| E1 | Is in a project document, uncorroborated | "According to the plan..." |
| E2 | Corroborated by a second source or the meeting note | Fact, with its source |
| E3 | Verified directly (file, system, executed test) | Verified fact |

A report that contradicts another is treated as a **contradiction** and shown with both sources (`/pm:capacity-changes`).

## Document versions

- **MAJOR.MINOR** scheme. The version goes up **when the user accepts**, not on every edit.
- One current file per document; earlier versions move to the archive folder (a graveyard folder or the one the profile names) with a date.
- Before writing a shared document, check the author and date of the last edit; never overwrite what someone else saved.

## Change propagation

When the plan, a milestone, a register or a decision changes, update **every** piece that repeats it. Checklist:

1. The source document of the change.
2. Derived sheets, diagrams and views (plan spreadsheet, Gantt, critical path, architecture diagrams or equivalent, the scripts that generate them): regenerate them, do not hand-edit.
3. Folder and SSOT indexes.
4. Affected registers (risks, dependencies, decisions).
5. Reports pending to send.
6. Search all pieces for stale text.

Profiles list their concrete derived pieces in `profile.md`.

## Project changelog

A milestone-level `CHANGELOG`: what changed and where. It does not replace the session log or the decision register; it is the quick map.

## How you can tell it worked

- Anyone can read the SSOT and reach the real status without asking.
- No two documents say different things about the same topic without a recorded contradiction.
- Each reported fact shows its evidence level.
- After a plan change, a search for the old value finds nothing.
