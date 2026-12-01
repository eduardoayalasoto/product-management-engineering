# The agile product owner's craft

Purpose: the working methods of a product owner who feeds a Scrum team: backlog ordering, epic breakdown, readiness gates, capacity-gated sprint planning inputs and the numbers that show backlog quality.
Use it when: you own or support a backlog, prepare a planning, break an epic down or need to say no to an unready item. Story wording and criteria: `references/user-story-patterns.md`. Strategy and prioritization frameworks beyond sprint level: `/pm:strategy` and `/pm:definition`.

## What distinguishes good practice

- Capacity comes from velocity and availability, not hope.
- Acceptance criteria scale with story size.
- Prioritization uses explicit, stable weights so trade-offs are visible.
- Epics are split with named techniques, never by gut.
- Every story passes a quality check before it is committed.

## Ordering the backlog

Weighted score for sprint-level ordering (adjust weights to context and write them down):

| Factor | Weight | Questions |
|---|---|---|
| Business value | 40% | Revenue or cost effect? Demand? Strategic fit? |
| User impact | 30% | How many users, how often used? |
| Risk and dependencies | 15% | Technical risk? Waiting on others? Learning value? |
| Effort | 15% | Size, complexity, uncertainty (smaller scores higher) |

Score each factor 1 to 5 and take the weighted sum. For larger items use cost of delay over duration (weighted shortest job first): cost of delay is the sum of user value, time criticality and risk reduction, each on 1, 2, 3, 5, 8, 13, 20; divide by job duration. Example: A has delay cost 13 and duration 5, giving 2.6; B has 8 and 2, giving 4.0, so B goes first. Reach, impact, confidence and effort scoring is the alternative at roadmap level (`/pm:strategy`).

Priority shorthand: critical (blocks users, security, data loss) goes immediately; high this sprint; medium within two or three sprints; low stays in the backlog.

## Epic breakdown

1. Define epic scope and success criteria.
2. List the personas affected and the capabilities each needs.
3. Group capabilities into stories; check each is 8 points or less.
4. Find dependencies between stories; sequence for incremental, standalone value.
5. Check the stories together cover the epic and each delivers value alone.

Splitting techniques:

| Technique | Use when | Example |
|---|---|---|
| By workflow step | Linear process | Checkout becomes add to cart, enter payment, confirm order |
| By persona | Several user types | Dashboard becomes admin view and member view |
| By data type | Several inputs | Import becomes file type one and file type two |
| By operation | Create, read, update, delete | Manage users becomes create, edit, delete |
| By platform | Several targets | Mobile support becomes one story per platform |
| Happy path first | Reduce risk | Feature becomes basic flow, error handling, edge cases |

Sample result: an epic of about 34 points becomes eight stories of 3 to 5 points plus one enabler, each with a persona. Draft with `scripts/story_generator.py`, then rewrite by hand (`references/scripts.md`).

## Readiness gate (definition of ready)

A story enters committed scope only if every box is true; otherwise it goes to refining, not the sprint:

- [ ] Clear actor, action and outcome, and it passes the INVEST check
- [ ] Acceptance criteria written and testable
- [ ] Estimated by the team, not by the planner alone
- [ ] Dependencies identified and resolved or scheduled (`/pm:dependencies`)
- [ ] Small enough to finish within the sprint
- [ ] Design or data inputs available where the work needs them

Exceptions are listed with a reason at the end of planning; none is the aim.

## Capacity-gated sprint plan

Phase 1, capacity arithmetic (show it): raw capacity is people times working days times a focus factor (default 0.7; ask if unknown). Subtract holidays and leave, on-call or support rotation, events (about 10 percent) and known interrupts, line by line. Cross-check against the average of the last three sprints' completed points; if computed capacity exceeds it by more than 15 percent, plan to the trailing velocity and say so. Output a row: raw, deductions, net, trailing velocity, planning number.

Phase 2, carry-over first: list every item not done at sprint close; re-estimate the remaining effort (never carry the old estimate); carry-over consumes capacity before new scope; above about 30 percent of capacity means systematic over-commitment, so commit smaller, not harder.

Phase 3, readiness gate per story (above).

Phase 4, output: sprint goal (one sentence), capacity table, carry-over listed first, committed scope within the planning number, stretch scope clearly separate, risks and dependencies with named owners, readiness exceptions with reasons.

Pre-planning, one or two days before: top items refined and estimated (about one and a half times capacity ready), dependencies identified, availability confirmed, goal drafted.

Planning document fields: sprint number and dates, goal, scrum master and product owner roles, capacity per person (available over total days, notes), historical and planned velocity, selected items (title, points, owner, priority must, should or nice), dependencies (blocking item, owner, status, due date), risks (impact, likelihood, mitigation), definition of done, event schedule. The register: `/pm:work-system-setup`.

## Working sessions

| Session | Steps | Output |
|---|---|---|
| Epic breakdown (2 to 4 h per epic) | Define epic, list personas, split, validate, order | 8 to 15 stories with criteria and a dependency map |
| Refinement (1 to 2 h weekly) | Triage, size, order, refine the top, archive stale items | About 20 items fully defined and ordered |
| Story workshop (1 to 2 h) | Personas, write together, add criteria, INVEST check, estimate as a team | A set of ready stories with estimates |

## Success measures

| Area | Measure | Target |
|---|---|---|
| Backlog quality | Sprint candidates meeting readiness | Above 80% |
| | Stories above 13 points | Under 5% |
| | Stories with testable criteria | 100% |
| Execution | Sprint goals met | Above 85% |
| | Velocity variation sprint to sprint | Under 20% |
| | Scope change after planning | Under 10% |
| | Committed items completed | Above 90% |
| Value | Every sprint delivers something a user can see | Yes |
| | Cycle time per story | Under 5 days |
| | Stakeholder feedback at review | Above 4 of 5 |

## Anti-patterns

Solution stories ("build the screen"); compound stories (create, edit and delete together); the owner handing down estimates; a backlog of 300 items nobody reads; priorities changed by whoever shouts; accepting items without checking criteria; skipping the review conversation.

## How you can tell it worked

- Every committed story passed the readiness gate, and exceptions have written reasons.
- The planning number is derived on paper from capacity and trailing velocity, with carry-over taken first.
- Ordering weights are written down and a stakeholder can see why item A is above B.
- The ready area holds about two sprints of items, each at most 8 points.
