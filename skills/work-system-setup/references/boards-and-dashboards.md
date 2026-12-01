# Boards and dashboards

How to configure the views a team reads every day (boards) and the summary views leaders read (dashboards), and which filters feed them.

Use it when: the board does not match the workflow, standups wander, or a leader asks for a number no view shows.

## Boards

| Choice | Rule |
|---|---|
| Columns | One per workflow state, in order; map each to a state category |
| Limits | A work-in-progress limit per in-progress column; mark breaches visibly |
| Rows | Swimlanes by area or by goal; one extra lane for flagged items |
| Card | Id, title, owner, estimate, flag; nothing else |
| Source | One saved filter (`references/filter-examples.md`), owned by the facilitator |
| Quick filters | Mine, blocked, bugs, no owner |
| Backlog view | Ordered by rank; unscheduled items only; estimate visible |

The sprint board and the backlog view are different views of the same filter family; never keep a hand-edited copy.

## Dashboard build sequence

1. Name the reader and the question.
2. Pick the filter that answers it.
3. Add the widget: filter results, burndown, velocity, created versus resolved, status pie, aging items.
4. Arrange the most important widget top left; limit to six widgets.
5. Set refresh and sharing.
6. Hand to the reader and note who owns it.

## Dashboard catalog

| Dashboard | Widgets | Reader |
|---|---|---|
| Sprint | Burndown, items by state, flagged list | Team, daily |
| Flow | Cycle time, throughput, aging items, created versus resolved | Team, retro |
| Delivery | Velocity trend, commitment accuracy, carry-over | Project lead |
| Quality | Open defects by severity, escaped defects, bug trend | Team, sponsor |
| Executive | Milestones, risks, release readiness | Sponsor |

Metric definitions live in `/pm:analytics`; do not give a metric a second meaning here.

## Report starters

| Report | Source filter |
|---|---|
| Sprint report | `sprint = <sprint>` |
| Velocity | Done items in closed sprints, summed estimates |
| Bug trend | `type = bug AND created >= -30d` |
| Blocker analysis | `priority = highest AND state != done` |
| Capacity | Estimates per person in open sprints |

## Performance and upkeep

- Fewer widgets load faster and get read.
- Use saved filters; avoid ad hoc heavy text queries.
- Review dashboards at every milestone; remove any that nobody opened in the last quarter.
- Archive finished projects' boards rather than deleting them.

## Plain-file version

A `dashboard.md` generated from the item files (counts by state, aging list, flagged list, velocity table from the sprint register) and a board section in `tracker/README.md`. Regenerate it at the daily.

## How you can tell it worked

- Every board column maps to a state and every dashboard widget to a named filter.
- The facilitator runs the daily from the board without opening any other view.
- Each dashboard names a reader and has been opened by that reader in the last month.
