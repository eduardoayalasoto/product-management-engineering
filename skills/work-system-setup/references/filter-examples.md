# Filter examples

A catalog of ready filters in the plugin's neutral syntax, grouped by question. Replace `ABC` with the project or area and group names with your own.

Use it when: you need a filter for a daily, a dashboard, a report or an automation condition. Syntax and performance rules are in `references/filter-expressions.md`.

## Sprint

| Question | Filter |
|---|---|
| Current sprint | `sprint in open_sprints() ORDER BY rank` |
| One sprint | `sprint = "Sprint 23" ORDER BY priority DESC` |
| Unscheduled stories | `project = ABC AND type = story AND sprint is empty AND state != done ORDER BY priority DESC` |
| Spill-over | `sprint in closed_sprints() AND state != done ORDER BY created DESC` |
| Completed in a sprint | `sprint = "Sprint 23" AND state = done` (sum estimates for velocity) |
| Added after sprint start | `sprint in open_sprints() AND sprint changed after start_of_week()` |

## People and teams

| Question | Filter |
|---|---|
| My open work | `owner = current_user() AND state != done ORDER BY priority DESC, created ASC` |
| Unassigned | `project = ABC AND owner is empty AND state != done ORDER BY priority DESC` |
| Team load | `owner in members_of("team") AND state in ("In progress","In review") ORDER BY owner, priority DESC` |
| I reported, still open | `reporter = current_user() AND state != done ORDER BY created DESC` |
| I commented on | `comment ~ current_user() AND state != done` |
| My high priority | `owner = current_user() AND priority in (highest, high) AND state != done` |

## Dates

| Question | Filter |
|---|---|
| Created today | `created >= start_of_day()` |
| Updated last 7 days | `updated >= -7d ORDER BY updated DESC` |
| Created this month | `created >= start_of_month() AND created <= end_of_month()` |
| Untouched 30 days | `state != done AND updated <= -30d ORDER BY updated ASC` |
| Resolved yesterday | `resolved >= start_of_day(-1d) AND resolved < start_of_day()` |
| Due this week | `due >= start_of_week() AND due <= end_of_week() AND state != done` |
| Overdue | `due < now() AND state != done ORDER BY due ASC` |

## State and flow

| Question | Filter |
|---|---|
| Blocked | `project = ABC AND label = blocked AND state != done` |
| In review, oldest first | `project = ABC AND state in ("Code review","QA","Pending approval") ORDER BY updated ASC` |
| Ready and unscheduled | `project = ABC AND state = ready AND sprint is empty ORDER BY priority DESC` |
| Done last 7 days | `project = ABC AND state = done AND resolved >= -7d ORDER BY resolved DESC` |
| Changed state today | `state changed after start_of_day() ORDER BY updated DESC` |
| Long in progress | `state = "In progress" AND state changed before -14d ORDER BY updated ASC` |
| Finished this week | `state changed to done during (start_of_week(), now())` |
| Reopened | `state was done AND state != done ORDER BY updated DESC` |
| Passed through a state | `state was "In progress" AND state = done AND state changed after start_of_week()` |

## Type and priority

| Question | Filter |
|---|---|
| High-priority bugs | `type = bug AND priority in (highest, high) AND state != done ORDER BY priority DESC, created ASC` |
| Blockers | `priority = highest AND state != done ORDER BY created ASC` |
| Groups (epics) | `type = epic ORDER BY state, priority DESC` |
| Stories without criteria | `type = story AND "Acceptance criteria" is empty AND state = backlog` |
| Technical debt | `label = tech-debt AND state != done ORDER BY priority DESC` |
| Unestimated stories | `type = story AND (estimate is empty OR estimate = 0) AND state != done` |
| Orphan sub-items | `type = sub-task AND parent is empty` |
| High priority, no owner | `priority in (highest, high) AND owner is empty AND state != done` |

## Combined views

| View | Filter |
|---|---|
| Team sprint work | `sprint in open_sprints() AND owner in members_of("team") AND state != done ORDER BY owner, priority DESC` |
| Bugs this month, unscheduled | `type = bug AND created >= start_of_month() AND sprint is empty AND state != done ORDER BY priority DESC, created DESC` |
| Needs attention | `project = ABC AND priority in (highest, high) AND state in ("In progress","In review") AND updated <= -3d` |
| Stale | `project = ABC AND state not in (done, cancelled) AND (owner is empty OR updated <= -30d) ORDER BY created ASC` |
| Group progress | `parent = ABC-123 ORDER BY state, rank` |

## Area and release

| Question | Filter |
|---|---|
| In an area | `project = ABC AND area = "frontend" AND state != done` |
| No area | `project = ABC AND area is empty AND state != done` |
| Target release | `target_release = "v2.0" ORDER BY state, priority DESC` |
| Already released | `target_release in released_versions() ORDER BY target_release DESC` |
| Linked to X | `item in linked_items("ABC-123") ORDER BY type` |
| Regression | `type = bug AND affected_release in released_versions()` |

## Labels and text

| Question | Filter |
|---|---|
| By label | `label = urgent AND state != done` |
| Two labels | `label in (frontend, bug) AND state != done` |
| Title search | `title ~ "authentication" ORDER BY created DESC` |
| Title or description | `text ~ "integration" ORDER BY created DESC` |
| Empty description | `description is empty AND type = story` |

## Reporting

| Metric | Filter, then compute |
|---|---|
| Velocity | `sprint = "Sprint 23" AND state = done` then sum estimates |
| Bug rate | `type = bug AND created >= start_of_month()` then count |
| Cycle time | `resolved >= start_of_month() AND resolved <= end_of_month()` then days from first in-progress to done |
| Delivered this quarter | `type = story AND resolved >= start_of_quarter()` |
| Capacity | `owner in members_of("team") AND sprint in open_sprints()` then sum estimates |
| Assignee changed | `owner changed by current_user() after -7d` |

## Saved filters worth keeping

| Name | Filter |
|---|---|
| Daily | `owner = current_user() AND sprint in open_sprints() AND state != done ORDER BY priority DESC` |
| Team board | `project = ABC AND sprint in open_sprints() ORDER BY rank` |
| Bugs | `project = ABC AND type = bug AND state != done ORDER BY priority DESC, created ASC` |
| Debt backlog | `project = ABC AND label = tech-debt AND state = backlog ORDER BY priority DESC` |
| Triage | `project = ABC AND state = "To triage" AND created >= -7d ORDER BY created ASC` |

`scripts/filter_builder.py` turns plain phrases such as "overdue high priority bugs" into these expressions (`references/scripts.md`).

## How you can tell it worked

- Each saved filter has a name, an owner and one question it answers.
- Running the daily and team-board filters at standup shows exactly what the team agrees is current.
- The builder script reproduces at least three filters from this file from their phrases.
