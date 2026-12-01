# Daily stand-up and impediments

Run a short daily that keeps the team synchronized and surfaces blockers early, with a clear path to resolve them.
Use it when: running dailies in a sprint, or a blocker has sat unresolved. Register template: `/pm:work-system-setup` (impediment register).

## Format (15 minutes at most)

Per person, or per item from the board right to left (closest to done first):

1. Since the last daily: what moved.
2. Today: what moves and what it needs.
3. Blockers: anything stopping or slowing work, named with the missing input.

Rules: the board is the agenda; discussion beyond one minute moves to a follow-up with only the people needed; status is for the team, not for managers. Close with the question "Any task or blocker not mentioned yet?". Outcome: agreements, new blockers and actions recorded with owner and date.

## Impediment log

Every blocker gets a row in the impediment register the day it is raised: id, description, raised by, impact (points or item at risk), owner. The item on the board gets the blocked flag. The register is reviewed at every daily and closed rows stay as history.

## Escalation ladder with timers

| Rung | Who | Trigger | Timer |
|---|---|---|---|
| 1 | Item owner tries to resolve | Blocker raised | Same working day |
| 2 | Sprint facilitator removes it (asks the team, other teams, provider) | Not solved by the next daily | One working day |
| 3 | Project lead | Still open after rung 2, or it threatens the sprint goal | Same day as escalation; target resolution within one working day |
| 4 | Sponsor or steering | Needs a decision or resource outside the lead's authority | Per governance rhythm (`/pm:client-governance`) |

Skip rungs when impact is severe: a blocker that stops the whole team, or a committed milestone, goes straight to the project lead.

## How and when a blocker goes to the project lead

Send a short note, not a thread: what is blocked, since when, what is missing, who can provide it, what has been tried, impact if unresolved by when, and the exact ask ("please obtain X from Y by Z"). Update the register: Status Escalated, Escalated to, Escalated on. The lead acknowledges the same day and names an owner and a time.

## Closing the loop

1. The owner confirms the input arrived and the item can move.
2. The facilitator clears the blocked flag and tells the team at the next daily (or immediately if the team is waiting).
3. The register row gets Resolved on, Status Resolved and a one-line resolution, including what prevents it next time.
4. If the cause is repeatable (late credentials, slow approvals), raise it in the retro (`references/retro.md`) with an action; if it is a risk for later sprints, add it to the risk register (`/pm:risks`).
5. Blockers that stop mattering are marked Dropped with the reason, never deleted.

## Watch for

- Blockers reported twice with no row in the register.
- Items flagged more than a day without escalation.
- A daily that turns into status for one listener, or runs over time.

## How you can tell it worked

- Every blocker raised in a daily has a register row with an owner within the same day.
- No row stays Open past its timer without an Escalated entry.
- Resolved rows carry a resolution and the date, and repeated causes appear in a retro action.
