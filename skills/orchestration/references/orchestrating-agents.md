# Orchestrating the role agents

When the orchestrator does an item itself and when it delegates to a role agent, and how it reviews what comes back. Use it when assigning an item's Owner or receiving a handoff. Package format: `/pm:delegation`.

## Who does what

| Agent | Delegate when the item is about |
|---|---|
| `senior-pm` | Charter, plan, budget, stakeholder map, RACI, change control, escalation |
| `scrum-master` | Sprint planning, daily, review, retro, backlog health, impediments |
| `tracker-admin` | Workflow, fields, board, metric definitions of the work tracker |
| `docs-curator` | Documentation space, indexes, meeting-notes placement |
| `access-admin` | Access matrix, groups, onboarding and offboarding checklists |
| `template-librarian` | Template list, versions, locations |
| `pm-operator` | The routine: weekly, risk and dependency review, meeting scan |

The orchestrator does the item itself when it is a diagnosis, a queue change, an audit, or a small register edit.

## Delegating

1. The item has one skill, inputs, expected output and closing bullets; paste them into the request.
2. Set the item's Owner to the agent's role and status Running.
3. State the approval rule: draft only, nothing sent, previews first.
4. Ask for a handoff package (`/pm:delegation`) at the end.

Respect the WIP limit; do not give one agent two items that write the same file.

## Reviewing a handoff

| Check | Accept when |
|---|---|
| Fields | From, To, context, deliverables with location, decisions, open questions with owner and date, next action, evidence |
| Evidence | At least E1; E2 or better for gates |
| Criteria | Each closing bullet of the skill is met or named as unmet |
| Scope | Only allowed paths touched; nothing sent |
| Consistency | No contradiction with registers or other handoffs |

Accept: close the item (`references/closing-and-evidence.md`) and queue the next. Reject: keep Running, return the list of gaps. Never complete missing parts from memory.

## Chains

Common order: `senior-pm` (charter), then `access-admin`, `tracker-admin`, `docs-curator` and `template-librarian` in parallel, then `scrum-master`. Each step is a `Depends on`.

## Escalation

An agent blocked on another team records an impediment or a dependency row; the item becomes Blocked with that id. Anything needing a decision above the team goes to the user with the options and the cause first.

## How you can tell it worked

- Every delegated item has an Owner role and a handoff package with evidence.
- No handoff was accepted with a missing field or E0 evidence.
- Rejected handoffs list the exact gaps returned.
- Blocked delegated items cite an impediment or dependency id.
