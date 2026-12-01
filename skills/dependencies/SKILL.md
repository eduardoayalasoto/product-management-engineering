---
name: dependencies
description: "Use when you need to track, review or escalate what another team must deliver for your work to move: access, permissions, data, decisions, approvals, environments. Maintains a living dependency register with fixed columns (committed date, original date, moves counter, status, escalation date, fallback plan, evidence), applies the rule that a dependency without a commitment is not a date, never overwrites the original date, flags recurring slips, applies escalation rules, and measures delivery by supplier team. Reads and changes the register through the pm-registry MCP server when available, otherwise edits the Markdown file."
---

# Dependencies: tracking and escalation

A dependency is something **another team must deliver** so yours can move forward (access, permission, data, decision, approval, environment). What depends on you but is outside your hands is your own blocker; handle it in the plan.

## Where the register lives

Living document: the file at `.pm/profile.json` → `paths.dependencies`. Template and exact columns: `assets/dependency-register.md`.

When the plugin's MCP server `pm-registry` is available, prefer `registry_list`, `registry_add`, `registry_update` and `pm_diagnose` to read and change the register. Otherwise edit the Markdown file directly. Never rename or reorder the columns; the server and scripts parse them.

## Required fields for every open row

| Field | Purpose |
|---|---|
| ID | Stable reference |
| What is needed | A concrete, verifiable description of what will be delivered |
| From (team) | Responsible team or role, never a loose individual |
| What it unblocks | The deliverable, milestone or chain that depends on it |
| Critical path | `Yes` or `No`; if `Yes`, a delay moves the final date |
| Requested on | Date of the original request (and through which channel) |
| Committed for | Date the supplying team accepted. Without acceptance it stays `—` ("no commitment") |
| Original date | The first date the other team committed to; never overwritten, and never the delivery date |
| Moves | How many times the committed date moved |
| Status | Not requested · Requested · Confirmed · At risk · Received · Overdue · Cancelled |
| Escalate on | Date from which you escalate |
| Plan if it doesn't arrive | What you do without the input |
| Evidence | Link or note showing the request, the commitment or the delivery |

## Rules

1. **A dependency without a commitment is not a date.** A request with no answer is logged as "Requested" and gets an escalation date.
2. **The original date is never lost.** Each change of the committed date adds one to "Moves". With 2 or more moves the dependency is flagged as recurring and its cause is reviewed.
3. **Every dependency risk has a row here** and is linked from the risk register (category "External dependency", `/pm:risks`).
4. **Confirm in writing** (email, ticket, meeting note). What was said on a call is logged with the call's date and confirmation is requested.
5. **Critical-path dependencies** are reviewed at every daily; the rest, every week.
6. **Closing:** "Received" only with evidence of delivery; record the actual date to measure the supplier's reliability.

`Not requested` is for an item identified as needed but not yet asked of the other team: Requested on stays `—`, and escalation counts from the moment it is requested.

## Escalation

| Situation | Action |
|---|---|
| Committed within 3 days and no sign of progress | Short reminder to the supplying team |
| Overdue and on the critical path | Escalate the same day (draft message with cause, effect, decision requested and deadline) |
| Overdue and not on the critical path | The area reorders its deliverables; mention it at the next daily |
| Two moves or more | Check with the supplier whether the date was realistic; consider the fallback plan |
| Committed date is 7 days from the milestone and still unconfirmed | Pass the decision to leadership or the steering committee |

Send escalations only with the user's approval.

## Dependency map

Every two weeks, or when the plan changes, draw the critical-path chain (who blocks whom). It shows where to spend coordination effort; keep it next to the plan.

## Measure the supplier

Per supplying team: dependencies requested, delivered on time, moved and overdue. Use it to anticipate (if a team always moves its date, the critical path includes that margin) and for the report, without singling out individuals. Review open dependencies in each planning and daily (`/pm:cadence`).

## How you can tell it worked

- Every open dependency has a commitment or an escalation date.
- No critical-path dependency is overdue without having been escalated.
- No original date has been overwritten; "Moves" matches the history.
- The report shows what is missing, from whom and for when.
