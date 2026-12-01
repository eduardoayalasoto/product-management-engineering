# Scenario walkthrough: a feature launch in six phases

A phase-by-phase map of an 8-week feature launch (six roles, handoffs between them) onto this plugin: command, agent, MCP tools, registers, output and gate. Use it when you want to run a whole project end to end, or to see what the plugin checks by itself and what depends on the model following the skills.

## The scenario in brief

A feature launch with a fixed budget, 8 weeks, 2-week sprints, a small team and one success criterion (an adoption rate three months after launch). Roles map to agents: senior PM to `senior-pm`, scrum master to `scrum-master`, tracker expert to `tracker-admin`, documentation expert to `docs-curator`, access admin to `access-admin`, template creator to `template-librarian`. Every transition uses a handoff package (`/pm:delegation`, the handoff package reference of `/pm:delegation` in that skill). Everything works on Markdown files; tools are optional adapters.

## Phase 1: initiation

| Item | Detail |
|---|---|
| Command | `/pm:profile-setup`, then `/pm:start` |
| Agent | `senior-pm` |
| Skills | `/pm:definition`, `/pm:strategy`, `/pm:stakeholders`, `/pm:budget` |
| MCP tools | `pm_diagnose`, `registry_add`, `log_append` |
| Registers | `budget` (total, timeline), `risks`, `assumptions` |
| Output | Charter, stakeholder map, RACI, handoff to `scrum-master` |
| Gate | Success criterion has a measure and a date; budget has a total and a timeline; handoff has all seven fields |

## Phase 2: system setup

| Item | Detail |
|---|---|
| Command | `/pm:work-system-setup`, `/pm:access-control` |
| Agents | `access-admin`, then `tracker-admin`, `docs-curator`, `template-librarian` |
| MCP tools | `registry_list`, `registry_add` (credential requests as `dependencies`), `log_append` |
| Registers | `dependencies`, `changes` |
| Output | Access matrix and onboarding checklists; workflow, fields, board, automation, metric definitions; documentation index; template set |
| Gate | Four "ready" handoffs accepted; each cites what was opened or listed |

## Phase 3: sprint 1

| Item | Detail |
|---|---|
| Command | `/pm:cadence` (planning, then daily) |
| Agent | `scrum-master`; `senior-pm` for escalation |
| Skills | `/pm:capacity-changes`, `/pm:dependencies`, `/pm:risks` |
| MCP tools | `registry_add` and `registry_update` for `sprints` and `impediments`, `progress_read`, `log_append` |
| Registers | `sprints`, `impediments`, `dependencies` |
| Output | Sprint goal, stories with estimates, daily lines, escalation handoff and resolution note |

**Capacity check.** Stories total 21 points against a capacity of 20. The plan must state the excess, show the options (move a story, cut scope, accept the risk) and record the owner's choice. It is never trimmed silently.

**Day-3 blocker escalation.** A blocker (a credential the team cannot obtain) is logged as an `impediments` row with owner and age on day 3, handed to `senior-pm` with the ask, deadline and fallback, and closed with a dated resolution line when released. The `dependencies` row for the credential closes with it.

Gate: sprint row has goal, planned points, capacity; every blocker has owner and age; any escalation has a resolution entry.

## Phase 4: review and retrospective

| Item | Detail |
|---|---|
| Command | `/pm:cadence` (review, retro) |
| Agents | `scrum-master`, `docs-curator`, `template-librarian` for the retro template |
| MCP tools | `registry_update` (`sprints`: completed points), `progress_read`, `meetings_log`, `log_append` |
| Registers | `sprints`, `risks`, `changes` |
| Output | Demo feedback page, velocity (completed over planned, for example 20 of 21), retro page, action items with owner and date, packages for other roles |
| Gate | Velocity computed from closed sprint points; every action item has an owner and a date |

## Phase 5: mid-project report

| Item | Detail |
|---|---|
| Command | `/pm:stakeholders` (report), `/pm:analytics` |
| Agents | `tracker-admin` (extraction), `senior-pm` (report) |
| MCP tools | `weekly_data`, `progress_read`, `registry_list`, `matrix_read` |
| Registers | `budget`, `sprints`, `risks` |
| Output | Executive report draft, never sent |

**Budget check.** The report states spent, total and elapsed time against the timeline together (for example half spent at week 4 of 8). Spent without total or without elapsed time is incomplete. A spend rate ahead of the timeline is flagged with its cause first.

Gate: each figure cites a register row or file; status matches the evidence.

## Phase 6: closure and benefits

| Item | Detail |
|---|---|
| Command | `/pm:measure-operate`, `/pm:records` |
| Agents | `senior-pm`, then `docs-curator`, `template-librarian`, `access-admin` |
| MCP tools | `registry_update` (close rows), `log_append`, `weekly_data` |
| Registers | all, closed or carried over with owner |
| Output | Outcome vs plan, lessons learned, archive list, template changes, access revocation list, benefits-tracking setup |

**3-month benefits check.** The success criterion from the charter is re-measured three months after launch with the same measure, source and threshold. Result is recorded as met, not met or `[pending: measurement]`, and compared with the charter, not with a new target.

Gate: no register row left without owner and plan; benefits check has a date, measure and source.

## What is checked automatically

The automated test `tests/test_scenario.py` checks only what code can verify:

- The agents exist with the required frontmatter and size limits.
- The registers named here (`budget`, `sprints`, `impediments`, `risks`, `dependencies`, `assumptions`, `changes`) can be listed and appended to through the registry tools.
- Capacity arithmetic (21 against 20) and velocity from closed sprint points, where the test implements them.
- Reference files exist, carry the required sections, and are linked from their skill.

Everything else relies on the model following the skills: stating the over-capacity plainly, escalating on day 3 with ask and deadline, showing spent vs total vs timeline together, refusing to send, previewing before writing, and proposing the 3-month check. Review these by reading the output against the gates above.

## How you can tell it worked

- Each of the six phases ended with an accepted handoff or a recorded gate, not a verbal "done".
- The capacity excess, the day-3 escalation, the budget triple and the 3-month check each appear in a file or register row.
- Every claim in the executive report cites a source, and nothing was sent.
- You can name which checks passed in `tests/test_scenario.py` and which you reviewed by hand.
