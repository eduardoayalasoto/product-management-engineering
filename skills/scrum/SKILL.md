---
name: scrum
description: "Use when a team works in sprints and needs Scrum done well: the theory, values and three accountabilities (product owner, scrum master, developers); every event (sprint, planning, daily scrum, review, retrospective, refinement) with timebox, inputs, outputs, facilitation and anti-patterns; the artifacts and commitments (product goal, sprint goal, definition of done); estimation and flow metrics; velocity forecasts with confidence bands; sprint health scoring; retro formats; team development, safety and conflict; impediments, coaching, scaling; and the product owner's craft of backlog, stories and readiness. Includes four offline Python scripts."
---

# Scrum

Scrum is a small framework: one team, one product goal, short fixed cycles, three artifacts each tied to a commitment, and five events that make progress inspectable so the team can adapt. This skill holds the whole of it, from theory to the numbers, and maps it onto this plugin's weekly rhythm and registers so nothing is run twice.

Generic ceremony text, registers and the traffic light stay in `/pm:cadence`; this skill adds the Scrum rules, depth and scripts, and `references/scrum-vs-this-plugin.md` shows where each piece lands.

## Start here: what do you need?

| Situation | Go to |
|---|---|
| Explain or set up Scrum, settle who decides what | `references/theory-values-roles.md` |
| Plan, run the daily, refine the backlog | `references/events-planning-daily-refinement.md` |
| Run a review or a retro | `references/events-review-retrospective.md`, `references/retro-formats.md` |
| Write a goal, a backlog, define done | `references/artifacts-and-commitments.md` |
| Size work, or measure flow instead of points | `references/estimation-and-flow.md` |
| "When will it be done?" | `references/velocity-forecasting.md` |
| Is the team healthy? Where to intervene? | `references/sprint-health-and-metrics.md` |
| Team behaves badly or is stuck | `references/team-dynamics.md`, `references/team-safety-and-conflict.md` |
| Blocker, coaching stance, many teams | `references/impediments-coaching-scaling.md` |
| Own a backlog, write stories | `references/product-owner-craft.md`, `references/user-story-patterns.md` |
| Fit Scrum into the cadence and registers | `references/scrum-vs-this-plugin.md` |
| Run a script | `references/scripts.md` |

## Theory in four lines

Empiricism: decide from what is observed. Three pillars: transparency, inspection, adaptation. Five values: commitment, focus, openness, respect, courage. Scrum is a whole: dropping a part (no retro, no definition of done, no sprint goal) hides the problem it was there to expose.

## Accountabilities

| Role | Accountable for |
|---|---|
| Product owner | Value of the product: product goal, backlog order and clarity, acceptance. One person |
| Scrum master | The team's effectiveness and Scrum being understood: coaching, facilitation, removing impediments, helping the organization |
| Developers | A usable increment every sprint: sprint plan, definition of done, daily adaptation. Everyone who builds, whatever discipline |

Together a cross-functional, self-managing team, typically ten or fewer.

## Events at a glance

Timebox maximums for a one-month sprint; scale down for shorter ones.

| Event | Timebox | Purpose | Output |
|---|---|---|---|
| Sprint | 1 month or less | Container for all work and events | A usable increment |
| Sprint planning | 8 hours | Why, what, how for the sprint | Sprint goal, sprint backlog, capacity table |
| Daily scrum | 15 minutes | Progress toward the goal; plan the next day | Updated plan, logged blockers |
| Sprint review | 4 hours | Inspect the outcome with stakeholders | Updated backlog and forecast |
| Retrospective | 3 hours | Improve quality and effectiveness | One to three actions with owner and date |
| Refinement | About 10% of capacity | Add detail, size, order | About two sprints of ready items |

## Artifacts and commitments

| Artifact | Commitment | Rule of thumb |
|---|---|---|
| Product backlog | Product goal | Ordered by value, risk, dependency and learning; prune what does not serve the goal |
| Sprint backlog | Sprint goal | One sentence, an outcome demonstrable at the review, stable during the sprint |
| Increment | Definition of done | Applied to every item; only tightens; unfinished work is not counted or shown |

## Numbers and rules to remember

| Topic | Rule |
|---|---|
| Capacity | Average completed (not committed) of the last three sprints, times availability |
| Commitment | About 80 to 85 percent of capacity; stretch 10 to 15 percent; buffer 5 to 10 percent |
| Item size | At most 8 points or one sprint; split above |
| Carry-over | Re-estimate what remains; above about 30 percent of capacity signals over-commitment |
| Retro actions | One to three; fewer if under 60 percent were done last time |
| Velocity | Planning aid for one team; never a target, never compared across teams |
| Forecast | A range with confidence levels, from at least six sprints |
| Blockers | Logged the same day; escalate on a timer; resolve in under three days |
| Health targets | Overall above 80, safety above 4.0 of 5, scope change under 15 percent, commitment above 85 percent |

## Workflows

**Open a sprint.** Review the last one (`references/events-review-retrospective.md`), compute capacity and the planning number, check readiness of the top items, write the goal, record the plan in the sprint register (`/pm:work-system-setup`) and run the planning in `/pm:cadence`. Draft stories for a new epic with `scripts/story_generator.py`.

**Run the sprint.** Daily scrum on the goal; blockers into the impediment register with an owner; scope changes through the product owner; refine mid-sprint.

**Close a sprint.** Review demonstrates only done items; update the sprint register; run `scripts/sprint_health_scorer.py` and `scripts/velocity_analyzer.py` on the registers; open the retro with the lowest-scoring dimension and last retro's actions; run `scripts/retro_analyzer.py` to see follow-through; write one to three actions into the next plan. The full route is in `/pm:start` (sprint health workflow).

**Answer "when will it be done?"** State the backlog size, the three-sprint average, the 70 and 85 percent bands, and the probability of the target date; do not quote a single number (`references/velocity-forecasting.md`).

## Voice and boundaries

Facilitate and advise; the team, product owner and sponsor decide. Use roles, not names, in registers and reports. Reports and forecasts are drafts until the person accountable confirms them; weekly executive voice is in `/pm:stakeholders`. When a team does not fit sprints (continuous flow, one-off fixed-scope projects), say so and point to `references/estimation-and-flow.md` or `/pm:project-management` instead of forcing Scrum. Risks that outlive a sprint go to `/pm:risks`, dependencies on other teams to `/pm:dependencies`, team size changes to `/pm:capacity-changes`.

## References

| File | Use it when |
|---|---|
| `references/theory-values-roles.md` | Teaching Scrum, resolving role questions, checking practice against theory |
| `references/events-planning-daily-refinement.md` | Planning, the daily scrum and refinement: timebox, inputs, outputs, agenda, anti-patterns |
| `references/events-review-retrospective.md` | Review and retro facilitation, red flags and responses |
| `references/retro-formats.md` | Choosing and running one of eight retro formats |
| `references/artifacts-and-commitments.md` | Product goal, sprint goal, increment, definition of done, burndown patterns |
| `references/estimation-and-flow.md` | Story points, planning poker, flow metrics, capacity factors, count-based forecasts |
| `references/velocity-forecasting.md` | Monte Carlo forecasts, confidence bands, risk bands, calibration |
| `references/sprint-health-and-metrics.md` | Six-dimension health score, targets and the sprint report |
| `references/team-dynamics.md` | Team stages, scrum master style and interventions per stage |
| `references/team-safety-and-conflict.md` | Psychological safety scale, nine-dimension health check, conflict and crises |
| `references/impediments-coaching-scaling.md` | Impediment handling, coaching stances, anti-patterns, scaling notes |
| `references/product-owner-craft.md` | Ordering, epic breakdown, readiness gate, capacity-gated sprint plan |
| `references/user-story-patterns.md` | Story templates, acceptance criteria, INVEST, antipatterns |
| `references/scrum-vs-this-plugin.md` | Mapping events and artifacts to `/pm:cadence` and the registers |
| `references/scripts.md` | Running the four scripts, input format, limits |
| `scripts/velocity_analyzer.py` | Trend, volatility and a forecast from sprint history |
| `scripts/sprint_health_scorer.py` | Weighted health score and intervention order |
| `scripts/retro_analyzer.py` | Action follow-through, themes, maturity |
| `scripts/story_generator.py` | Draft stories from an epic and load a sprint to capacity |

## How you can tell it worked

- Each event in the sprint happened inside its timebox and produced the output named above, and the sprint has a one-sentence goal and a written definition of done.
- Capacity, commitment and any forecast shown to others are derived from the last three sprints with the arithmetic or the confidence bands attached.
- Blockers sit in the impediment register with owners, and each retro ends with one to three actions that appear in the next plan.
- Scripts were run on data taken from the registers, and any gap in the data was named instead of filled.
