# Closing and evidence

How an item is closed against the skill's own criteria and what counts as proof. Use it when a skill's output is ready and you must decide: closed, partly closed, or still running.

## The rule

Each skill ends with `## How you can tell it worked`. Those bullets are its closing criteria. Read them (`skill_criteria` returns them; otherwise open the SKILL.md). The item closes only when every bullet is met and each is backed by evidence.

## Evidence levels

From `/pm:records`:

| Level | Meaning | Allowed to close? |
|---|---|---|
| E0 | From memory or inherited from another report | No |
| E1 | In a project document, uncorroborated | Yes for a draft deliverable, if the bullet is only "it exists and is complete" |
| E2 | Second source or the meeting note agrees | Yes |
| E3 | Verified directly: file opened, rows listed, check executed | Yes; preferred |

Gates (quality, launch) and anything reported outside the team need E2 or better.

## What counts as evidence per skill type

| Type | Examples | Typical evidence |
|---|---|---|
| Document skills (`/pm:definition`, `/pm:strategy`, `/pm:project-management`) | Charter, plan, brief | File path read back; each required section present |
| Register skills (`/pm:risks`, `/pm:dependencies`, `/pm:records`) | Rows | `registry_list` output; no row without owner, date, plan |
| Ceremony skills (`/pm:cadence`, `/pm:scrum`) | Planning, review | The ceremony file and the updated register rows it names |
| Setup skills (`/pm:work-system-setup`, `/pm:access-control`) | Board, matrix | What was opened or listed; open requests as dependencies |
| Check skills (`/pm:quality-launch`) | Checklist, readiness | Each item checked with its source; failures listed |
| Reporting skills (`/pm:stakeholders`, `/pm:writing`) | Report draft | The draft file; figures traced to sources; not sent |

## Closing steps

1. List the skill's bullets in the item's note.
2. For each, write what proves it (path, row, check) and its level.
3. If all are met: fill Closing evidence and Closed on, set Closed (preview first).
4. Run the audit entry for that item (`references/compliance-audit.md`).

## Partial close

If some bullets are unmet: keep the item Running, write the unmet bullets and what is needed. If the missing part can wait, close the item and queue a follow-up item for the rest, with `Depends on` set when order matters. If the unmet bullets all need someone else, close the item with the criteria that are met and open ONE follow-up item per skill that groups all unmet criteria (not one per criterion), Blocked with the named blocker. Never close and say "mostly done".

If an upstream item is Blocked, a dependent item may be re-pointed to the items that really gate it; record the change in the dependent item's Inputs.

## Reopen

Reopen when later evidence contradicts the close, a decision changes the output, or the audit finds no evidence. Set Running, keep the old evidence with its date, and record why.

## Recording the close

In the queue row: Closing evidence as `<path or row> | E<level> | <what was checked>`, Closed on, Owner. If the close changes a plan, milestone or register, propagate it (`/pm:records`) and log it (`log_append`) after approval.

## How you can tell it worked

- Every Closed row names a path or row and an evidence level of E1 or higher, E2 or higher for gates.
- Each of the skill's closing bullets is accounted for in the row's note.
- No item was closed on a statement alone.
- Reopened rows keep their earlier evidence visible.
