# Structure: what goes where

How to decide where something lives. Use it when: you create a product folder, add an initiative, or someone asks "where does this go?".

## Why this shape

| Idea | Source | What it gives you |
|---|---|---|
| Organize by actionability and life cycle: Projects, Areas, Resources, Archive | PARA method | A project moves to the archive when it closes; nothing is lost and nothing clutters |
| Numbered areas, categories and IDs, at most ten per level, a master index | Johnny.Decimal | Any folder can be cited by a short, stable ID |
| The structure says what the work is, not what tools were used | Screaming architecture | A newcomer reads the folder names and understands the product |

## The four places

| Place | Test | Examples |
|---|---|---|
| `10-projects` | Has an outcome and an end date | A launch, a migration, a discovery round, an integration |
| `20-areas` | Ongoing standard to keep, no end date | Governance (registers, RACI), budget, operations and support, stakeholders |
| `30-resources` | Reference you reuse, not work in progress | Templates, market research, glossary, voice guide |
| `90-archive` | Closed, read only | Finished initiatives, retired areas |

`00-inbox` is a waiting room, not a place to live. Anything unsorted after seven days is filed or deleted (proposal first).

A "project" with no end date is an area. A goal like "get better at X" is not a project.

## Inside an initiative

Each initiative `1N-<name>` holds eight ID folders with fixed numbers, so the same ID means the same thing in every initiative.

| ID | Folder | Holds | Skill |
|---|---|---|---|
| `1N.01` | discovery | Interviews, problem framing, assumptions | `/pm:discovery` |
| `1N.02` | definition | Scope, success criteria, stories, milestones | `/pm:definition` |
| `1N.03` | planning | Plan, sprint and weekly planning | `/pm:cadence` |
| `1N.04` | risks-and-dependencies | Risk and dependency registers | `/pm:risks`, `/pm:dependencies` |
| `1N.05` | meetings | Dated meeting notes | `/pm:records` |
| `1N.06` | decisions | Decision log, change register | `/pm:records` |
| `1N.07` | quality-and-launch | QA, approvals, launch checklist | `/pm:quality-launch` |
| `1N.08` | reports | Weekly and executive reports | `/pm:writing` |

Add more IDs from `.09` upward with `next-id`. Remove an unused folder only if it never held content.

Areas hold ongoing material: `21-governance` (registers shared by all initiatives and the RACI; `.pm/` stays at the product root), `22-budget`, `23-operations-and-support`, `24-stakeholders`.

## Limits that keep it readable

- At most 9 initiatives and 9 categories per area (IDs `11` to `19`). When full, archive or split the product.
- At most 99 IDs per category.
- Depth: product / place / category / ID / file. Four levels below the product.

## Adding an initiative

1. `next-id --area 10` gives the number. 2. Create the eight ID folders. 3. Add every row to `INDEX.md`. 4. Record the owner.

## Mapping from the scaffold

`scripts/scaffold.py` creates the older flat layout (`registers/`, `meetings/`, `ceremonies/`). Keep it for small products, or adopt this standard by moving: `registers/` to `21-governance` or the initiative's `04`, `meetings/` to `05`, `ceremonies/` to `03`, `archive/` to `90-`. Moves are proposed, listed and approved first, and the profile `paths` are updated at the same time.

## How you can tell it worked

- Every folder in the product answers "is this work with an end date, a standing responsibility, reference or closed?" with exactly one place.
- The same ID suffix (`.04`, `.06`) means the same kind of content in every initiative.
- No folder is named after a file type or a person.
