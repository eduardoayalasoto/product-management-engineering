# Handoff package between roles

The fixed content of what one role passes to the next, with examples along a project's chain and the rules for accepting one. Use it when a role finishes a stage and another starts, or when a handoff arrives and you must decide whether to take it.

## What a package must contain

| Field | Content |
|---|---|
| From / To | Role names, never people; the date |
| Context | Goal of the project and the decision this stage feeds, in a few lines |
| Deliverables | Each with its location (file path or register row) and status |
| Decisions taken | What was decided, by whom (role), where it is recorded |
| Open questions | Each with an owner and a date, or `[pending: confirm with <role>]` |
| Next action | One concrete step for the receiver, with a due date |
| Evidence | What proves the deliverables exist and work: file checked, register row count, a test or a check that was run; what was not checked, said plainly |

A package without evidence is a claim, not a handoff.

## Examples along the chain

**Charter, from `senior-pm` to `scrum-master`**
- Context: feature launch, 8 weeks, fixed budget, 2-week sprints.
- Deliverables: charter file; stakeholder map; RACI; `budget` row with total and timeline; first rows in `risks` and `assumptions`.
- Decisions: success criterion with measure and date (for example an adoption rate three months after launch); team and cadence.
- Open: capacity per person for sprint 1.
- Next action: plan sprint 1 after setup is ready.
- Evidence: charter read back; `registry_list` shows the rows.

**Charter, from `senior-pm` to `access-admin`**
- Deliverables: team and stakeholder list with roles. Next action: access matrix and onboarding checklists. Evidence: RACI file path.

**System setup, from `access-admin`, `tracker-admin`, `docs-curator`, `template-librarian` onward**
- `access-admin`: matrix location, groups, sign-in method, open credential requests (with dependency rows).
- `tracker-admin`: workflow, fields, board, metric definitions, location of the plain-file tracker or the spec for the tool owner.
- `docs-curator`: index of the documentation space, where meeting notes and sprint pages go.
- `template-librarian`: template list with versions and locations.
- Evidence for each: what was opened or listed. Next action for all: tell `scrum-master` "ready".

**Sprint planning, from `scrum-master` to `senior-pm` and `tracker-admin`**
- Deliverables: sprint row in `sprints`, planning page, stories with estimates.
- Decisions: total against capacity (for example 21 against 20) and the choice the owner made.
- Next action for `tracker-admin`: load the sprint into the tracker. Evidence: totals recomputed from the story list.

**Stand-ups, from `scrum-master` to `senior-pm` (escalation)**
- Context: a blocker open past the agreed age, outside the team's reach (for example a credential the team cannot obtain).
- Deliverables: `impediments` row with owner and age, the ask, the deadline, the fallback.
- Next action: contact the stakeholder who can release it. Return package: resolution note and date, so the row can close.

**Review and retro, from `scrum-master` to `senior-pm`, `docs-curator`, `tracker-admin`**
- Deliverables: velocity (completed points of closed sprints), feedback page, retro page, action items each with owner and date.
- Actions for other roles go as separate packages, one per receiver.

**Executive report, from `tracker-admin` and `scrum-master` to `senior-pm`**
- Deliverables: extracted metrics with source and date; velocity trend; `budget` spent vs total; elapsed time vs timeline; open risks.
- Evidence: each figure cites a register row or file.

**Closure, from `senior-pm` to `docs-curator`, `template-librarian`, `access-admin`**
- Deliverables: outcome vs plan, lessons learned, benefits-tracking setup.
- Next actions: archive and index (docs), template changes from lessons (librarian), revoke access and transfer ownership (access).

## Acceptance rules

1. Open the deliverables at the stated locations before accepting; a missing one rejects the package.
2. Rerun or recompute one load-bearing check yourself (a total, a row count, a link).
3. Separate corrections you can make from decisions only the owner can make; send the latter on as decisions.
4. Answer within the cadence: accept, accept with changes, or reject with the reason.
5. A rejected package returns to the sender with the missing items listed, not fixed silently.

## How to record it

Append one entry per handoff with `log_append` (or to the project log file): date, from, to, deliverables, status (`accepted`, `accepted with changes`, `rejected`), evidence checked by the receiver. Put a dated status line on top of the package file when taken over. Do not edit the sender's text; add a section.

## How you can tell it worked

- Each package in the log has all seven fields filled or marked pending with a role.
- Each accepted package cites evidence the receiver inspected, not the sender's report.
- No deliverable listed in a package is missing at its location.
- Actions for other roles left the retro as separate packages with an owner and a date.
