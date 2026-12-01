---
name: capacity-changes
description: "Use when planning a long period, when someone asks to add, remove or change scope, when two sources disagree, or when decisions are being postponed. Covers capacity and calendar (availability map, load versus capacity, single points of failure, pre-break closing week), the assumption lifecycle, scope change control, contradictions between sources and decision debt."
---

# Capacity, assumptions and change control

Three areas that often have no owner and cause surprises.

## Capacity and calendar

**Typical problem:** a plan that assumes people are available every day, ignoring vacations, holidays, breaks and people shared with other projects.

1. **Profile calendar** (`calendar` in `.pm/profile.json`): holidays, breaks and closing dates. Each week, mark the non-working days.
2. **Availability map:** days available per role per week. Ask each area for it at the start of planning a long period; if it is missing, register it as an overdue internal dependency (`/pm:dependencies`).
3. **Load against capacity:** committed work days divided by available days. Above 85% the plan is trimmed; above 100% it is not credible.
4. **Single points of failure:** any deliverable only one person can do is flagged as a risk in the "Capacity" category (`/pm:risks`).
5. **Before a long break:** a closing week with scope freeze, a handover from each area and verification of whatever runs unattended.

## Assumptions

An assumption is something the plan needs to be true and nobody has verified. Living document: template `assumption-register.md` in `/pm:records`.

| Field | Content |
|---|---|
| ID, assumption | An affirmative, falsifiable sentence |
| Category | Value, Usage, Viability, Feasibility, Contract, Data |
| If false | What breaks |
| Evidence today | What supports it, with its level (E0 to E3) |
| How to validate | The cheapest test |
| Owner and deadline | Role and date before it is needed |
| Status | Open, Validated, Refuted |

A refuted assumption creates a risk or a change. An unevidenced assumption that holds up a critical milestone is treated as a risk. Anything marked "to confirm" in project documents moves here so it is not lost.

## Scope change control

Every change to the agreed scope (add, remove, change a deliverable's criterion) is recorded before it is executed. Living document: template `change-register.md` in `/pm:records`.

1. **Record:** what changes, who asked, why and on what date.
2. **Assess:** effect on schedule, capacity, risks and dependencies; what leaves if something enters.
3. **Decide:** whoever holds authority (per the profile) approves, rejects or defers; the decision goes in the decision log.
4. **Propagate:** plan, milestones, criteria and reports (`/pm:records`).
5. **A change after a milestone freeze** is treated as a scope change and needs an explicit decision.

## Contradictions between sources

Two documents or two meetings that say different things are recorded as a contradiction until the user decides which prevails. List both sources with dates and do not resolve it silently. Meanwhile the report uses the most recent one, marked "to confirm".

## Pending decisions (decision debt)

A postponed decision moves its cost to the future. List each open decision with: who decides, deadline, what is blocked meanwhile and the recommendation. Review the list at every planning session (`/pm:cadence`).

## How you can tell it worked

- Each long period has an availability map before planning starts.
- Each assumption behind a critical milestone has a validation test and a date.
- No scope change is executed without a register entry.
- Every open contradiction and pending decision lists its sources, owner and deadline.
