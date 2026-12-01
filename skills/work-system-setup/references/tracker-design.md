# Tracker design

Design the work tracker (any tool, or a folder of Markdown files) so the team can see state, load and flow without asking.
Use it when: a project starts, the workflow keeps producing arguments, or metrics cannot be pulled.

## Workflow states

Keep five to seven states. Each has an entry rule and an exit rule.

| State | Entry rule | Exit rule |
|---|---|---|
| Backlog | Item exists with a title and a reason | Meets definition of ready |
| Ready | Criteria testable, estimated, dependencies named | Pulled into a sprint |
| In progress | Owner assigned, sprint set | Work complete, change submitted |
| In review | Reviewer assigned automatically | Review approved or changes requested |
| In test | Review passed, build available | Criteria demonstrated, no open defects |
| Done | Meets definition of done (`/pm:definition`) | Terminal |

Blocked is a flag on an item, not a state: the item keeps its state and the board shows both. Set the flag with the missing input named, clear it when the input arrives, and log it in the impediment register.

## Issue types

| Type | Use | Template |
|---|---|---|
| Story | Value a user can see | `assets/user-story.md` |
| Bug | Behavior that violates a criterion | `assets/bug-report.md` |
| Spike | Timeboxed question | `assets/spike.md` |
| Task | Necessary work with no user-facing value | Short description and criteria |
| Epic | Group of stories sharing one outcome | Goal and success signal |

## Required fields

Area or platform, estimate (points), sprint, owner, type, priority. Make estimate and area required to leave Backlog, not to create the item.

## Board

Columns follow the states, with work-in-progress limits per column. Rows (swimlanes) by area or by goal. Flagged items stand out.

## Automation rules

- Assign a reviewer when an item enters In review (round robin within the area).
- Alert the owner when an item sits in a state longer than twice the median for that state (stale alert).
- Flag items with no owner after one day in a sprint.
- Move to Done only when the test state exits; never auto-close without evidence.
- Notify the project lead when an item stays flagged Blocked for more than one working day.

## Dashboards and metrics

| Dashboard | Shows | Reader |
|---|---|---|
| Sprint | Burndown, items by state, flagged items | Team, daily |
| Flow | Cycle time, throughput, aging items | Team, retro |
| Delivery | Velocity trend, commitment accuracy, carry-over | Project lead |
| Quality | Open defects by severity, escaped defects | Team and sponsor |

Metric definitions live in `/pm:analytics`; sprint metrics in `/pm:cadence`. Do not invent a second meaning for a metric.

## Plain-file version

One folder `tracker/` with a file per item (front matter: id, type, state, area, estimate, sprint, owner, flagged) plus the impediment and sprint registers. A state change edits the front matter and the date.

## How you can tell it worked

- Every state has a written entry and exit rule and no item sits in an undefined state.
- An item cannot enter a sprint without estimate and area.
- Each dashboard metric traces to a written definition.
